#!/usr/bin/env python3
"""Report broken and promotional external links in the articles.

Three steps, each one can be rerun on its own:

``extract``
    Renders every article in ``content/`` with Python-Markdown (as Pelican does) and
    collects ``<a href>``, ``<img src>`` and ``<iframe src>``. URLs in code are not links
    (see "Links" in AGENTS.md) and are skipped. Writes ``links.json``: one entry per
    unique URL with every place it is used (article, link text, sentence, heading, role).
``check``
    Requests every unique URL once (HEAD, GET as fallback), a few requests per host at a
    time. YouTube and Vimeo answer 200 for deleted videos, so they are checked through
    their oEmbed endpoints. Results are cached in ``check.json``; a rerun only requests
    URLs that are missing there (``--recheck`` requests all of them again). Stack Exchange
    blocks the checker, so its questions and answers are looked up through its API.
``wayback`` (optional, slow)
    Looks up the Wayback Machine snapshot of each broken URL that is closest to the date of
    the first article using it; only snapshots with status 200 count. archive.org allows
    only a few requests per minute, so this takes hours; ``--only REGEX`` limits it.
``report``
    Writes ``LINK_REPORT.md`` (broken links and promotional links per article, blocked
    hosts) and ``links.csv`` (all links with status and role).

Usage::

    uv run --with httpx python scripts/check_external_links.py extract
    uv run --with httpx python scripts/check_external_links.py check
    uv run --with httpx python scripts/check_external_links.py wayback   # optional
    uv run --with httpx python scripts/check_external_links.py report

``--data DIR`` sets the directory of the JSON/CSV files (default ``.link-check/``).
"""

import argparse
import html as html_lib
import asyncio
import csv
import json
import re
import sys
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import parse_qs, quote, urlsplit

import markdown
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

# --------------------------------------------------------------------------- roles

INTERNAL_HOSTS = {"martin-thoma.com"}
OWN_HOSTS = {"martin-thoma.de", "write-math.com", "martinthoma.medium.com"}
SOURCE_HEADING_RE = re.compile(
    r"^(foot ?notes?|sources?|references?|einzelnachweise|quellen|quellenangaben|literatur"
    r"|bibliography|citations?|credits|nachweise|anmerkungen)\b",
    re.I,
)
FURTHER_HEADING_RE = re.compile(
    r"^(see also|siehe auch|read more|reading list|recommended|empfehlungen?|tools"
    r"|((further|additional|other|related|more|weiterführende)\b.*)"
    r"|(.*\b(resources|links|weblinks|materialien)\b.*))$",
    re.I,
)
SOURCE_CONTEXT_RE = re.compile(r"^\(?(source|sources|quelle|quellen|via|data|daten|image source|bildquelle)\s*:", re.I)
# link texts that mark a citation: "source", "Quelle", "[1]"
SOURCE_TEXT_RE = re.compile(r"^\[?(source|sources|quelle|quellen|src|ref|\d{1,2})\]?$", re.I)
# articles about a product, game or tool: their links promote it
PROMO_TAGS = {
    "Games", "Flashgames", "JavaScript Game", "Board Game", "Review", "Web Services",
    "Productivity", "Tools", "Apps", "Shopping",
}
# domains whose pages explain or document something; a link there is a reference
REFERENCE_DOMAINS = {
    "wikipedia.org", "wikimedia.org", "wiktionary.org", "wikibooks.org", "wikiquote.org",
    "wikidata.org", "arxiv.org", "doi.org", "stackoverflow.com", "stackexchange.com",
    "askubuntu.com", "superuser.com", "serverfault.com", "mathoverflow.net",
    "docs.python.org", "python.org", "peps.python.org", "developer.mozilla.org",
    "docs.oracle.com", "php.net", "git-scm.com", "w3.org", "ietf.org", "rfc-editor.org",
    "unicode.org", "kit.edu", "uni-karlsruhe.de", "tagesschau.de", "spiegel.de",
    "zeit.de", "faz.net", "sueddeutsche.de", "heise.de", "golem.de", "destatis.de",
    "umweltbundesamt.de", "bundestag.de", "gesetze-im-internet.de", "gesetze-bayern.de",
    "statista.com", "bund.de", "europa.eu", "nature.com", "sciencedirect.com",
    "springer.com", "acm.org", "ieee.org", "nips.cc", "neurips.cc", "openreview.net",
    "semanticscholar.org", "researchgate.net", "jstor.org", "ncbi.nlm.nih.gov",
    "nytimes.com", "theguardian.com", "bbc.co.uk", "bbc.com", "reuters.com",
    "wolframalpha.com", "mathworld.wolfram.com", "oeis.org", "ubuntuusers.de",
    "readthedocs.io", "readthedocs.org", "scikit-learn.org", "numpy.org", "scipy.org",
    "pandas.pydata.org", "tensorflow.org", "pytorch.org", "docs.pytest.org", "owasp.org",
    "cve.mitre.org", "nvd.nist.gov", "nist.gov", "toronto.edu", "stanford.edu", "mit.edu",
    "berkeley.edu", "cmu.edu", "ox.ac.uk", "cam.ac.uk", "shortscience.org",
    "paperswithcode.com", "abgeordnetenwatch.de", "bundesregierung.de", "bmwk.de",
    "bundesnetzagentur.de", "adac.de", "verbraucherzentrale.de", "test.de", "xkcd.com",
    "texample.net", "tex.stackexchange.com", "ctan.org", "intel.com", "amd.com",
    "notebookcheck.com", "docs.aws.amazon.com", "learn.microsoft.com", "docs.microsoft.com",
    "man7.org", "linux.die.net", "kernel.org", "gnu.org", "rust-lang.org", "go.dev",
    "cppreference.com", "en.cppreference.com", "mathe-online.at", "duden.de", "dwds.de",
    "bpb.de", "dw.com", "n-tv.de", "welt.de", "handelsblatt.com", "tagesspiegel.de",
}
# shops, app stores, game portals, affiliate shorteners: promotional by nature
PROMO_DOMAINS = {
    "amazon.de", "amazon.com", "amazon.co.uk", "amzn.to", "amzn.eu", "ebay.de", "ebay.com",
    "play.google.com", "apps.apple.com", "itunes.apple.com", "chrome.google.com",
    "chromewebstore.google.com", "addons.mozilla.org", "microsoft.com/store",
    "xbox.com", "store.steampowered.com", "steampowered.com", "gog.com", "itch.io",
    "kongregate.com", "newgrounds.com", "armorgames.com", "miniclip.com", "addictinggames.com",
    "y8.com", "crazygames.com", "poki.com", "notdoppler.com", "jayisgames.com",
    "ikea.com", "bergfreunde.de", "globus-baumarkt.de", "klimaworld.com", "obi.de",
    "hornbach.de", "bauhaus.info", "toom.de", "otto.de", "mediamarkt.de", "saturn.de",
    "alternate.de", "mindfactory.de", "conrad.de", "reichelt.de", "idealo.de",
    "geizhals.de", "check24.de", "aliexpress.com", "etsy.com", "zalando.de",
    "bausep.de", "voelkner.de", "galaxus.de", "cyberport.de", "notebooksbilliger.de",
    "humblebundle.com", "udemy.com", "coursera.org", "skillshare.com", "producthunt.com",
}
AFFILIATE_PARAMS = {"tag", "ascsubtag", "linkCode", "affid", "aff_id", "affiliate", "ref_id"}


def get_domain_key(host: str, domains: set[str]) -> str | None:
    """Return the entry of ``domains`` that ``host`` belongs to (subdomains included)."""
    parts = host.split(".")
    for i in range(len(parts) - 1):
        if ".".join(parts[i:]) in domains:
            return ".".join(parts[i:])
    return None


def get_host(url: str) -> str:
    host = (urlsplit(url).hostname or "").lower()
    return host[4:] if host.startswith("www.") else host


def check_is_root_url(url: str) -> bool:
    parts = urlsplit(url)
    root_paths = ("", "/", "/index.htm", "/index.html", "/index.php", "/de/", "/en/")
    return parts.path in root_paths and not parts.query and not parts.fragment


# --------------------------------------------------------------------------- extract


@dataclass
class Use:
    article: str
    title: str
    draft: bool
    kind: str  # a, img, iframe
    text: str
    context: str
    heading: str
    in_footnote: bool
    role: str = ""
    reason: str = ""


FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def parse_article(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    meta = {}
    m = FRONT_RE.match(text)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith(" "):
                key, value = line.split(":", 1)
                meta[key.strip().lower()] = value.strip().strip("\"'")
        text = text[m.end():]
    return meta, text


def create_markdown() -> markdown.Markdown:
    return markdown.Markdown(
        extensions=["extra", "footnotes"],
        extension_configs={"footnotes": {"UNIQUE_IDS": True}},
        output_format="html",
    )


BLOCK_TAGS = {"p", "li", "td", "th", "dd", "dt", "figcaption", "blockquote", "caption", "summary"}


def get_context(tag: Tag) -> str:
    block = tag
    while block.parent is not None and block.name not in BLOCK_TAGS:
        block = block.parent
    if block.name not in BLOCK_TAGS:
        block = tag.parent or tag
    text = " ".join(block.get_text(" ").split())
    text = text.replace(" ↩", "")
    link_text = " ".join(tag.get_text(" ").split())
    if len(text) > 300 and link_text and link_text in text:
        i = text.index(link_text)
        start = max(0, i - 140)
        text = ("…" if start else "") + text[start:i + len(link_text) + 140] + "…"
    return text[:300]


def get_heading(tag: Tag) -> str:
    for prev in tag.find_all_previous(["h1", "h2", "h3", "h4"]):
        return " ".join(prev.get_text(" ").split())
    return ""


CODE_FENCE_RE = re.compile(r"^(```|~~~).*?^\1[^\n]*$", re.S | re.M)


def extract_links(data_dir: Path) -> None:
    urls: dict[str, list[dict]] = defaultdict(list)
    files = sorted(CONTENT.glob("*.md"))
    for path in files:
        meta, body = parse_article(path)
        draft = meta.get("status", "").lower() == "draft"
        tags = {t.strip() for t in meta.get("tags", "").split(",") if t.strip()}
        # the render_math plugin protects $…$; here only keep math away from Markdown
        body = CODE_FENCE_RE.sub("", body)
        html = create_markdown().convert(body)
        soup = BeautifulSoup(html, "html.parser")
        for code in soup.find_all(["code", "pre", "script", "style"]):
            code.decompose()
        for tag in soup.find_all(["a", "img", "iframe", "source", "video", "embed"]):
            attr = "href" if tag.name == "a" else "src"
            url = (tag.get(attr) or "").strip()
            if url.startswith("//"):
                url = "https:" + url
            if not re.match(r"https?://", url, re.I):
                continue
            host = get_host(url)
            if not host or host in INTERNAL_HOSTS or host == "localhost" or re.match(r"^(127\.|10\.|192\.168\.)", host):
                continue
            in_footnote = tag.find_parent("div", class_="footnote") is not None
            text = " ".join(tag.get_text(" ").split()) if tag.name == "a" else (tag.get("alt") or "")
            if tag.name == "a" and not text and tag.find("img"):
                text = "[image] " + (tag.find("img").get("alt") or "")
            use = Use(
                article=path.name,
                title=meta.get("title", path.stem),
                draft=draft,
                kind="a" if tag.name == "a" else "embed",
                text=text[:150],
                context=get_context(tag),
                heading=get_heading(tag),
                in_footnote=in_footnote,
            )
            use.role, use.reason = classify_use(url, use, tags)
            urls[url].append(asdict(use))
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "links.json").write_text(json.dumps(urls, indent=1, ensure_ascii=False))
    n_uses = sum(len(v) for v in urls.values())
    print(f"{len(files)} articles, {n_uses} links, {len(urls)} unique URLs")


def classify_use(url: str, use: Use, tags: set[str]) -> tuple[str, str]:
    """Return (role, reason). Roles: source, reference, promo, own, embed, other."""
    host = get_host(url)
    query = parse_qs(urlsplit(url).query)
    if host in OWN_HOSTS or host.endswith(".martin-thoma.de") or "/@martinthoma" in url:
        return "own", "own site"
    if use.kind == "embed":
        return "embed", "embedded media"
    if AFFILIATE_PARAMS & set(query) or host in {"amzn.to", "amzn.eu"}:
        return "promo", "affiliate link"
    if promo := get_domain_key(host, PROMO_DOMAINS):
        return "promo", f"shop / store / game portal ({promo})"
    if use.in_footnote:
        return "source", "footnote"
    if SOURCE_HEADING_RE.search(use.heading):
        return "source", f"under '{use.heading}'"
    if SOURCE_CONTEXT_RE.match(use.context):
        return "source", "sentence starts with 'Source:'"
    if SOURCE_TEXT_RE.match(use.text):
        return "source", f"link text '{use.text}'"
    reference = get_domain_key(host, REFERENCE_DOMAINS)
    if reference:
        return "reference", f"reference site ({reference})"
    if promo_tags := sorted(PROMO_TAGS & tags):
        return "promo", f"article tagged {', '.join(promo_tags)}"
    if check_is_root_url(url):
        return "promo", "link to a homepage"
    if FURTHER_HEADING_RE.search(use.heading):
        return "promo", f"recommendation under '{use.heading}'"
    if host in {"github.com", "gitlab.com", "pypi.org", "pypi.python.org", "npmjs.com", "bitbucket.org", "sourceforge.net"}:
        return "project", "software project page"
    return "other", "inline link"


# --------------------------------------------------------------------------- check

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/124.0 Safari/537.36"
)
HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en,de;q=0.8",
}
YOUTUBE_ID_RE = re.compile(
    r"(?:youtube(?:-nocookie)?\.com/(?:watch\?(?:.*&)?v=|embed/|v/|shorts/)|youtu\.be/)([\w-]{11})"
)
VIMEO_ID_RE = re.compile(r"vimeo\.com/(?:video/)?(\d+)")


def get_check_url(url: str) -> tuple[str, str]:
    """Return (url to request, mode)."""
    if m := YOUTUBE_ID_RE.search(url):
        video = f"https://www.youtube.com/watch?v={m.group(1)}"
        return f"https://www.youtube.com/oembed?format=json&url={quote(video, safe='')}", "oembed"
    if (m := VIMEO_ID_RE.search(url)) and "vimeo.com" in url:
        video = f"https://vimeo.com/{m.group(1)}"
        return f"https://vimeo.com/api/oembed.json?url={quote(video, safe='')}", "oembed"
    return url, "page"


async def request_url(client, url: str, mode: str) -> tuple[int, str, int, str]:
    """GET ``url``; return (status, final url, number of redirects, start of the body)."""
    async with client.stream("GET", url) as r:
        body = b""
        if mode == "oembed" or "html" in r.headers.get("content-type", ""):
            async for chunk in r.aiter_bytes():
                body += chunk
                if len(body) > 30000:
                    break
        return r.status_code, str(r.url), len(r.history), body.decode("utf-8", "replace")


async def fetch_url(client, url: str) -> dict:
    target, mode = get_check_url(url)
    result: dict = {"checked": time.strftime("%Y-%m-%d"), "mode": mode}
    last_error = ""
    for attempt in range(3):
        try:
            status, final, redirects, body = await request_url(client, target, mode)
            result.update(status=status, final_url=final if mode == "page" else url, redirects=redirects)
            if (status == 429 or status >= 500) and attempt < 2:
                await asyncio.sleep(10 * (attempt + 1))
                continue
            if mode == "page" and status == 200:
                result["title"] = get_page_title(body)
            return result
        except Exception as e:  # noqa: BLE001
            last_error = f"{type(e).__name__}: {e}"[:200]
            if attempt == 0:
                await asyncio.sleep(3)
            else:
                break
    result["status"] = 0
    result["error"] = last_error or "unknown error"
    return result


TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)


def get_page_title(html: str) -> str:
    m = TITLE_RE.search(html)
    return " ".join(m.group(1).split())[:150] if m else ""


async def check_urls(urls: list[str], cache: dict, cache_path: Path) -> None:
    import httpx

    host_locks: dict[str, asyncio.Semaphore] = defaultdict(lambda: asyncio.Semaphore(3))
    for host in ("en.wikipedia.org", "de.wikipedia.org", "commons.wikimedia.org", "youtube.com", "github.com"):
        host_locks[host] = asyncio.Semaphore(2)
    overall = asyncio.Semaphore(60)
    done = 0
    limits = httpx.Limits(max_connections=80, max_keepalive_connections=40)
    async with httpx.AsyncClient(
        headers=HEADERS, follow_redirects=True, timeout=httpx.Timeout(15.0), limits=limits, verify=True
    ) as client:

        async def run(url: str) -> None:
            nonlocal done
            host = get_host(get_check_url(url)[0])
            async with host_locks[host], overall:
                cache[url] = await fetch_url(client, url)
            done += 1
            if done % 250 == 0:
                cache_path.write_text(json.dumps(cache, indent=1, ensure_ascii=False))
                print(f"{done}/{len(urls)}", flush=True)

        await asyncio.gather(*(run(u) for u in urls))
    cache_path.write_text(json.dumps(cache, indent=1, ensure_ascii=False))


async def add_wayback(dates: dict[str, str], cache: dict, cache_path: Path) -> None:
    """Store a Wayback snapshot of each URL (``dates`` maps it to the wanted day, YYYYMMDD).

    Without a date the API returns the newest capture, which for a dead page is often an
    error or parking page. An empty string means that there is no snapshot with status 200;
    a URL whose lookup failed gets no entry and is looked up again by the next run.
    """
    import httpx

    todo = [u for u in dates if "wayback" not in cache[u]]
    print(f"looking up {len(todo)} broken URLs in the Wayback Machine", flush=True)
    slots = asyncio.Semaphore(4)
    done = 0
    async with httpx.AsyncClient(headers={"User-Agent": USER_AGENT}, timeout=30) as client:

        async def lookup(url: str) -> None:
            nonlocal done
            # the API finds nothing for a URL with a fragment
            page, hash_sign, fragment = url.partition("#")
            async with slots:
                for wait in (0, 5, 30):
                    await asyncio.sleep(wait)
                    try:
                        r = await client.get("https://archive.org/wayback/available",
                                             params={"url": page, "timestamp": dates[url]})
                        if r.status_code == 429:
                            await asyncio.sleep(60)
                        data = r.json() if r.status_code == 200 else None
                    except Exception:  # noqa: BLE001
                        continue
                    if data is None or "error" in data:
                        continue
                    snap = data.get("archived_snapshots", {}).get("closest", {})
                    usable = snap.get("available") and snap.get("status") == "200"
                    found = re.sub(r"^http:", "https:", snap["url"]) + hash_sign + fragment if usable else ""
                    cache[url]["wayback"] = found
                    break
                await asyncio.sleep(1)
            done += 1
            if done % 25 == 0:
                cache_path.write_text(json.dumps(cache, indent=1, ensure_ascii=False))
                print(f"wayback {done}/{len(todo)}", flush=True)

        await asyncio.gather(*(lookup(u) for u in todo))
    cache_path.write_text(json.dumps(cache, indent=1, ensure_ascii=False))


def run_wayback(data_dir: Path, only: str | None, skip: str | None = None) -> None:
    links = json.loads((data_dir / "links.json").read_text())
    cache_path = data_dir / "check.json"
    cache = json.loads(cache_path.read_text())
    broken = [u for u in links if u in cache and get_verdict(u, cache[u])[0] == "broken"]
    if only:
        broken = [u for u in broken if re.search(only, u)]
    if skip:
        broken = [u for u in broken if not re.search(skip, u)]
    # article file names start with the publication date
    dates = {u: min(use["article"][:10] for use in links[u]).replace("-", "") for u in broken}
    asyncio.run(add_wayback(dates, cache, cache_path))


SE_SITES = {
    "stackoverflow.com": "stackoverflow", "askubuntu.com": "askubuntu", "superuser.com": "superuser",
    "serverfault.com": "serverfault", "mathoverflow.net": "mathoverflow", "stackapps.com": "stackapps",
}
SE_ID_RE = re.compile(r"/(questions|q|a)/(\d+)(?:/[^/#?]*(?:/(\d+))?)?")


def get_se_target(url: str) -> tuple[str, str, int] | None:
    """Return (api site, 'questions'/'answers', id) for a Stack Exchange question or answer URL."""
    host = get_host(url)
    site = SE_SITES.get(host)
    if not site and host.endswith(".stackexchange.com"):
        site = host.removesuffix(".stackexchange.com")
    m = SE_ID_RE.search(urlsplit(url).path)
    if not site or not m:
        return None
    kind, first, answer = m.groups()
    if answer and kind == "questions":  # /q/ID/USER and /a/ID/USER end with the user id
        return site, "answers", int(answer)
    return site, "answers" if kind == "a" else "questions", int(first)


async def check_stack_exchange(urls: list[str], cache: dict) -> None:
    """Stack Exchange blocks plain requests; ask its API which posts still exist."""
    import httpx

    wanted: dict[tuple[str, str], set[int]] = defaultdict(set)
    targets = {}
    for url in urls:
        if t := get_se_target(url):
            targets[url] = t
            wanted[(t[0], t[1])].add(t[2])
    print(f"checking {len(targets)} Stack Exchange URLs through the API")
    existing: dict[tuple[str, str], set[int]] = {}
    async with httpx.AsyncClient(timeout=30) as client:
        for (site, kind), ids in wanted.items():
            found: set[int] = set()
            ids_list = sorted(ids)
            ok = True
            for i in range(0, len(ids_list), 100):
                chunk = ";".join(map(str, ids_list[i:i + 100]))
                r = await client.get(f"https://api.stackexchange.com/2.3/{kind}/{chunk}",
                                     params={"site": site, "pagesize": 100, "filter": "!nNPvSNVZJS"})
                try:
                    data = r.json()
                except ValueError:  # rate limit pages are not JSON
                    data = {}
                if "items" not in data:
                    print(f"  {site}: {data.get('error_message', r.status_code)}")
                    ok = False
                    break
                found |= {item.get("question_id") if kind == "questions" else item.get("answer_id")
                          for item in data["items"]}
                await asyncio.sleep(data.get("backoff", 0) + 0.2)
            if ok:
                existing[(site, kind)] = found
    for url, (site, kind, post_id) in targets.items():
        if (site, kind) not in existing:
            continue
        alive = post_id in existing[(site, kind)]
        cache[url] = {"checked": time.strftime("%Y-%m-%d"), "mode": "se-api",
                      "status": 200 if alive else 404, "final_url": url}


def run_check(data_dir: Path, recheck: bool, only: str | None) -> None:
    links = json.loads((data_dir / "links.json").read_text())
    cache_path = data_dir / "check.json"
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    todo = [u for u in links if recheck or u not in cache]
    if only:
        todo = [u for u in todo if re.search(only, u)]
    print(f"checking {len(todo)} of {len(links)} URLs")
    asyncio.run(check_urls(todo, cache, cache_path))
    blocked = [u for u in links if u in cache and (get_verdict(u, cache[u])[0] == "blocked"
                                                    or cache[u].get("mode") == "se-api")]
    asyncio.run(check_stack_exchange(blocked, cache))
    cache_path.write_text(json.dumps(cache, indent=1, ensure_ascii=False))


# --------------------------------------------------------------------------- verdict

BLOCKED_STATUS = {401, 403, 405, 406, 409, 412, 429, 451, 999, 202}
# hosts that answer HTTP 400 to scripts although the page exists
BOT_400_DOMAINS = {"facebook.com", "fb.com", "whatsapp.com", "wit.ai"}
SOFT_404_TITLE_RE = re.compile(
    r"(page not found|404|not found|seite nicht gefunden|nicht gefunden|does not exist"
    r"|domain (is )?for sale|domain parking|parked domain|buy this domain|domain kaufen|seite existiert nicht)",
    re.I,
)


# a page that now sells gambling or loans: the domain was sold or taken over
SPAM_RE = re.compile(
    r"casino|\bslots?\b|slot gacor|\btoto\b|maxibet|\bbet\d|betting|gacor|judi|xoilac|bóng đá"
    r"|cash loan|payday|reels24|slotel|etoro\.com",
    re.I,
)


PARKED_RE = re.compile(
    r"hugedomains|sedo\.com|\bdan\.com|afternic|bodis|parkingcrew|domain name for sale"
    r"|\bfor sale \| spaceship|buy this domain|domain (is )?for sale|domain kaufen",
    re.I,
)


def get_verdict(url: str, res: dict) -> tuple[str, str]:
    """Return (verdict, detail). Verdicts: ok, broken, blocked, moved."""
    status = res.get("status", 0)
    if status == 0:
        err = res.get("error", "")
        if "SSL" in err or "certificate" in err.lower():
            return "broken", "TLS/certificate error"
        if re.search(r"Name or service not known|nodename|getaddrinfo|No address", err):
            return "broken", "domain does not exist (DNS)"
        if "ConnectError" in err:
            return "broken", "connection refused"
        if "Timeout" in err:
            return "blocked", "timeout"
        return "blocked", err[:80]
    if res.get("mode") == "oembed":
        if status == 200:
            return "ok", ""
        # YouTube: 401 = the owner disabled embedding (the video still plays on the site),
        # 403 = private or removed
        if status == 401:
            if "/embed/" in url:
                return "broken", "embedding disabled by the owner"
            return "ok", ""
        if status == 403:
            return "broken", "video private or removed"
        if status in (404, 400):
            return "broken", "video deleted"
        return "blocked", f"HTTP {status}"
    if res.get("mode") == "se-api":
        return ("ok", "") if status == 200 else ("broken", "deleted (not in the Stack Exchange API)")
    if status in (404, 410):
        return "broken", f"HTTP {status}"
    bot_400 = status == 400 and get_domain_key(get_host(url), BOT_400_DOMAINS)
    if status in BLOCKED_STATUS or status >= 500 or bot_400:
        return "blocked", f"HTTP {status}"
    if status >= 400:
        return "broken", f"HTTP {status}"
    title = html_lib.unescape(res.get("title", ""))
    final = res.get("final_url", url)
    spam = SPAM_RE.search(title + " " + get_host(final))
    if spam and not SPAM_RE.search(url):
        return "broken", f"hijacked: domain now serves spam ({title[:70] or get_host(final)})"
    if PARKED_RE.search(title + " " + final) and not PARKED_RE.search(url):
        return "broken", f"domain for sale ({title[:60]})"
    if SOFT_404_TITLE_RE.search(title) and not SOFT_404_TITLE_RE.search(url):
        return "broken", f"soft 404 (title: {title[:60]})"
    if res.get("redirects"):
        src, dst = get_host(url), get_host(final)
        if not check_is_root_url(url) and check_is_root_url(final):
            same_site = src == dst or src.split(".")[-2:] == dst.split(".")[-2:]
            depth = len([p for p in urlsplit(url).path.split("/") if p])
            if not same_site and depth <= 1:
                return "moved", f"site moved to {final}"
            if same_site:
                return "broken", f"redirects to homepage {final}"
            return "broken", f"redirects to other site {final}"
        if src.split(".")[-2:] != dst.split(".")[-2:]:
            return "moved", f"now at {final}"
    return "ok", ""


# --------------------------------------------------------------------------- report


def escape_md(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def write_report(data_dir: Path, out: Path) -> None:
    links = json.loads((data_dir / "links.json").read_text())
    cache = json.loads((data_dir / "check.json").read_text()) if (data_dir / "check.json").exists() else {}

    rows = []
    for url, uses in links.items():
        res = cache.get(url, {})
        verdict, detail = get_verdict(url, res) if res else ("unchecked", "")
        for u in uses:
            rows.append({"url": url, "verdict": verdict, "detail": detail, "wayback": res.get("wayback", ""),
                         "status": res.get("status", ""), "final_url": res.get("final_url", ""), **u})

    with (data_dir / "links.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["article", "draft", "url", "verdict", "detail", "status", "final_url", "wayback",
                  "role", "reason", "kind", "text", "heading", "context"]
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: (r["article"], r["url"])))

    by_article: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_article[r["article"]].append(r)
    titles = {r["article"]: r["title"] for r in rows}
    drafts = {r["article"] for r in rows if r["draft"]}

    verdicts = Counter(get_verdict(u, cache[u])[0] if u in cache else "unchecked" for u in links)
    roles = Counter(r["role"] for r in rows)
    broken_rows = [r for r in rows if r["verdict"] == "broken"]
    promo_rows = [r for r in rows if r["role"] == "promo"]
    lines = [
        "# External link report",
        "",
        f"Generated {time.strftime('%Y-%m-%d')} by `scripts/check_external_links.py` from `content/`"
        " (`_drafts/` not included). Full data: `.link-check/links.csv`.",
        "",
        f"* {len(rows)} external links, {len(links)} unique URLs in {len(by_article)} articles.",
        f"* Unique URLs: {verdicts['ok']} ok, **{verdicts['broken']} broken**, {verdicts['moved']} moved"
        f" to another domain, {verdicts['blocked']} not verifiable (bot protection, timeouts).",
        "* Links by role: " + ", ".join(f"{k} {v}" for k, v in roles.most_common()) + ".",
        "",
        "Roles: *source* = footnote or sources section, *reference* = Wikipedia, docs, news, papers,"
        " *promo* = shop, app store, game, tool, homepage or recommendation (not a source for a claim),"
        " *project* = GitHub/PyPI project, *embed* = embedded image/video, *own* = own sites, *other* ="
        " inline link to some page. Draft articles are marked (draft).",
        "",
        "Limits: the roles are a heuristic (domain lists, headings, article tags). Only *promo* links"
        " are listed below; *other* and *project* links can contain more recommendations (filter"
        " `links.csv` by `role`). The not-verifiable URLs can hide more broken links."
        " URLs in code, in front matter (`medium_url`) and in `cite=` attributes are not checked.",
        "",
        "## Broken links",
        "",
        "Wayback: a verified snapshot link if `check_external_links.py wayback` found one;"
        " otherwise a [lookup] link that opens the Internet Archive's list of snapshots.",
        "",
        "### Dead sites",
        "",
        "Hosts that no longer exist or serve a wrong certificate, with at least 3 broken URLs. They are listed"
        " once here and only counted in the per-article lists below.",
        "",
        "| Host | Broken URLs | Articles |",
        "|---|---|---|",
    ]
    def get_dead_host(r: dict) -> str | None:
        """The host of a link whose server is gone (DNS or certificate failure)."""
        if "DNS" in r["detail"] or "TLS" in r["detail"]:
            return (urlsplit(r["url"]).hostname or "").lower()
        return None

    dead_urls: dict[str, set[str]] = defaultdict(set)
    for r in broken_rows:
        if host := get_dead_host(r):
            dead_urls[host].add(r["url"])
    dead_hosts = {h for h, u in dead_urls.items() if len(u) >= 3}
    for host in sorted(dead_hosts, key=lambda h: -len(dead_urls[h])):
        arts = sorted({r["article"] for r in broken_rows if get_dead_host(r) == host})
        reason = next(r["detail"] for r in broken_rows if get_dead_host(r) == host)
        lines.append(f"| {host} ({reason}) | {len(dead_urls[host])} | {', '.join(arts)} |")
    hijacked = sorted({(r["url"], r["detail"]) for r in broken_rows if r["detail"].startswith("hijacked")})
    lines += ["", "### Hijacked domains", "",
              "These links still load, but the domain now belongs to a casino, betting or loan site."
              " Replace or remove them first.", ""]
    for url, detail in hijacked:
        arts = ", ".join(sorted({r["article"] for r in broken_rows if r["url"] == url}))
        lines.append(f"* <{url}> — {detail.removeprefix('hijacked: ')} — {arts}")
    if not hijacked:
        lines.append("None found.")
    lines += ["", "### Broken links per article", ""]
    for article in sorted({r["article"] for r in broken_rows}):
        items = [r for r in by_article[article] if r["verdict"] == "broken"]
        dead = Counter(get_dead_host(r) for r in items if get_dead_host(r) in dead_hosts)
        items = [r for r in items if get_dead_host(r) not in dead_hosts]
        lines.append(f"#### {titles[article]} ({article}){' (draft)' if article in drafts else ''}")
        lines.append("")
        seen = set()
        for r in sorted(items, key=lambda r: r["url"]):
            if (r["url"], r["text"]) in seen:
                continue
            seen.add((r["url"], r["text"]))
            label = f"„{escape_md(r['text'])}“ " if r["text"] else ""
            if r["wayback"]:
                wb = f"[Wayback]({r['wayback']})"
            else:
                wb = f"[lookup](https://web.archive.org/web/*/{r['url']})"
            lines.append(f"* {label}<{r['url']}> — {r['detail']} — {wb} [{r['role']}]")
        if dead:
            lines.append("* Dead sites: " + ", ".join(f"{h} ({n} links)" for h, n in dead.most_common()))
        lines.append("")

    lines += [
        "## Promotional links (not a source for a claim)",
        "",
        "Shops, affiliate links, app stores, games, tools, homepages and recommendation lists."
        " The reason says why a link is listed; the context is the sentence around it.",
        "",
    ]
    promo_hosts = Counter(get_host(r["url"]) for r in promo_rows)
    lines.append("Most frequent hosts: " + ", ".join(f"{h} ({n})" for h, n in promo_hosts.most_common(25)) + ".")
    lines.append("")
    for article in sorted({r["article"] for r in promo_rows}):
        items = [r for r in by_article[article] if r["role"] == "promo"]
        lines.append(f"### {titles[article]} ({article}){' (draft)' if article in drafts else ''}")
        lines.append("")
        lines.append("| Link | URL | Status | Page title now | Reason | Context |")
        lines.append("|---|---|---|---|---|---|")
        seen = set()
        for r in sorted(items, key=lambda r: r["url"]):
            if (r["url"], r["text"]) in seen:
                continue
            seen.add((r["url"], r["text"]))
            status = {"ok": "ok", "broken": "**broken**", "moved": "moved", "blocked": "?"}.get(r["verdict"], r["verdict"])
            lines.append(
                f"| {escape_md(r['text'])} | <{r['url']}> | {status} |"
                f" {escape_md(html_lib.unescape(cache.get(r['url'], {}).get('title', ''))[:60])} | {escape_md(r['reason'])} |"
                f" {escape_md(r['context'][:200])} |"
            )
        lines.append("")

    moved = [(u, cache[u]) for u in links if u in cache and get_verdict(u, cache[u])[0] == "moved"]
    lines += ["## Moved to another domain", "",
              "These still work, but redirect to another domain. Check that the target is still the same content.", ""]
    for u, res in sorted(moved):
        arts = ", ".join(sorted({x["article"] for x in links[u]}))
        lines.append(f"* <{u}> → <{res.get('final_url')}> ({arts})")
    lines.append("")

    blocked = Counter(get_host(u) for u in links if u in cache and get_verdict(u, cache[u])[0] == "blocked")
    lines += ["## Not verifiable", "",
              "Hosts that blocked the checker (HTTP 401/403/429/5xx, timeouts). Open these by hand"
              " or filter `links.csv` by `verdict=blocked`.", "",
              "| Host | URLs |", "|---|---|"]
    for host, n in blocked.most_common():
        lines.append(f"| {host} | {n} |")
    lines.append("")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out} and {data_dir / 'links.csv'}")
    print(verdicts, roles)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("step", choices=["extract", "check", "wayback", "report"])
    p.add_argument("--data", type=Path, default=ROOT / ".link-check")
    p.add_argument("--out", type=Path, default=ROOT / "LINK_REPORT.md")
    p.add_argument("--recheck", action="store_true", help="request cached URLs again")
    p.add_argument("--only", help="only check URLs matching this regex")
    p.add_argument("--skip", help="wayback: leave out URLs matching this regex")
    args = p.parse_args()
    if args.step == "extract":
        extract_links(args.data)
    elif args.step == "check":
        run_check(args.data, args.recheck, args.only)
    elif args.step == "wayback":
        run_wayback(args.data, args.only, args.skip)
    else:
        write_report(args.data, args.out)


if __name__ == "__main__":
    sys.exit(main())

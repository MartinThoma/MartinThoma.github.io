"""
Give every article without an image an AI title image.

The scenes, alt texts and captions are in scripts/title_images_data.py (one entry
per article, written by hand from the article). For each entry this script

1. skips the article if it already has an image (so it can be re-run),
2. generates images/<year>/<month>/<slug>.jpg with scripts/title_image.py
   unless the file already exists,
3. inserts the figure at the top of the article (after an opening
   <div class="info"> box, like the earlier title images).

    python scripts/title_images_batch.py --dry-run          # show what would happen
    python scripts/title_images_batch.py --limit 5          # first five only
    python scripts/title_images_batch.py --only prolog      # entries whose file name contains "prolog"
    python scripts/title_images_batch.py --gemini           # Nano Banana Pro instead of GPT Image

Articles tagged "Video" are not in the data: their embedded video is the picture.
"""

import argparse
import re
import sys
import time
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import title_image  # noqa: E402
from title_images_data import ENTRIES  # noqa: E402

PIXEL = re.compile(r'width="1"\s+height="1"|vgwort|paypal', re.I)


def has_image(body: str) -> bool:
    imgs = re.findall(r"<img[^>]*>|!\[[^\]]*\]\([^)]*\)", body)
    return any(not PIXEL.search(i) for i in imgs)


def target_path(stem: str, front: str) -> Path:
    slug = re.search(r"^slug:\s*(\S+)", front, re.M).group(1)
    year, month = stem[:4], stem[5:7]
    out = Path("images") / year / month / f"{slug}.jpg"
    # An existing file is reused (an earlier, interrupted run made it) unless
    # another article already shows it.
    if out.exists() and any(
        f"../{out}" in p.read_text(encoding="utf-8") for p in Path("content").glob("*.md")
    ):
        out = out.with_name(f"{slug}-title.jpg")
    return out


def figure(path: Path, alt: str, caption: str) -> str:
    return (
        '<figure class="ai-generated">\n'
        f'    <a href="../{path}"><img src="../{path}" alt="{alt}" width="1376" height="768"></a>\n'
        f"    <figcaption>{caption}</figcaption>\n"
        "</figure>\n"
    )


def insert(text: str, block: str) -> str:
    front, sep, body = text.partition("\n---\n")
    body = body.lstrip("\n")
    m = re.match(r'<div class="info">.*?</div>\n', body, re.S)
    if m:
        return front + sep + body[: m.end()] + "\n" + block + "\n" + body[m.end():].lstrip("\n")
    return front + sep + block + "\n" + body


def generate(scene: str, use_gemini: bool):
    gen = title_image.generate_gemini if use_gemini else title_image.generate_openai
    for attempt in range(4):
        try:
            return gen(scene)
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:300]
            if e.code in (402,) or "insufficient_quota" in detail or "credit" in detail:
                sys.exit(f"Stopped: no credits left ({e.code}). {detail}")
            if attempt == 3:
                raise
            wait = 20 * (attempt + 1)
            print(f"  HTTP {e.code}, retrying in {wait}s: {detail[:120]}")
            time.sleep(wait)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--only")
    parser.add_argument("--gemini", action="store_true")
    args = parser.parse_args()

    done = 0
    for stem, scene, alt, caption in ENTRIES:
        if args.only and args.only not in stem:
            continue
        md = Path("content") / f"{stem}.md"
        text = md.read_text(encoding="utf-8")
        front, _, body = text.partition("\n---\n")
        if has_image(body):
            continue
        out = target_path(stem, front)
        print(f"{stem} -> {out}")
        if args.dry_run:
            continue
        if not out.exists():
            title_image.save(generate(scene, args.gemini), out)
        md.write_text(insert(text, figure(out, alt, caption)), encoding="utf-8")
        done += 1
        if args.limit and done >= args.limit:
            break
    print(f"{done} articles updated")


if __name__ == "__main__":
    main()

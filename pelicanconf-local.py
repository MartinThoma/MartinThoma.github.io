#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals

AUTHOR = "Martin Thoma"
SITENAME = "Martin Thoma"
SITESUBTITLE = "A blog about Code, Politics, and my life"
SITE_DESCRIPTION = "Martin Thoma's blog about code, machine learning, the web, cyberculture and German politics."
# Root-relative links ("/theme/css/…"), so the local build also works when it is opened
# from another device in the network (make serve prints the address).
SITEURL = ""
# canonical, og:url, og:image and the feeds must be absolute
SITEURL_ABSOLUTE = "http://127.0.0.1:8000"
FEED_DOMAIN = SITEURL_ABSOLUTE

PATH = "content"

TIMEZONE = "Europe/Paris"

DEFAULT_LANG = "en"

# Feed generation is usually not desired when developing
FEED_ALL_RSS = "feeds/index.xml"
CATEGORY_FEED_RSS = "feeds/{slug}.rss.xml"
FEED_USE_SUMMARY = False

FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
READERS = {"html": None, "htm": None}

# Blogroll
LINKS = (("Pelican", "https://blog.getpelican.com/"),)

# Social widget: (kind of channel, URL)
SOCIAL = (
    ("Microblogging", "https://bsky.app/profile/martin-thoma.bsky.social"),
    ("Email", "mailto:info@martin-thoma.de"),
    ("Code", "https://github.com/MartinThoma"),
    ("Q&A", "https://stackoverflow.com/users/562769/martin-thoma"),
)

DEFAULT_PAGINATION = 10

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True

THEME = "./pelican-thoma"
PYGMENTS_STYLE = "tango"  # Syntax highlighting theme
CUSTOM_CSS = "static/custom.css"


ARTICLE_URL = "{slug}/"
ARTICLE_SAVE_AS = "{slug}/index.html"
ARTICLE_LANG_URL = "{slug}/"
ARTICLE_LANG_SAVE_AS = "{slug}/index.html"
AUTHOR_URL = "author/{slug}/"
# The author page is content/author/martin-thoma/index.md. A generated author
# listing would be written to author/martin-thoma.html and shadow it on
# servers that prefer "<path>.html" over "<path>/index.html" (pelican --listen).
AUTHOR_SAVE_AS = ""
PAGE_URL = "pages/{slug}/"
PAGE_SAVE_AS = "pages/{slug}/index.html"
PAGE_LANG_URL = "pages/{slug}/"
PAGE_LANG_SAVE_AS = "pages/{slug}/index.html"
# Pages (privacy policy and imprint) are linked from the footer, not the header.
DISPLAY_PAGES_ON_MENU = False
CATEGORY_URL = "category/{slug}/"
CATEGORY_SAVE_AS = "category/{slug}/index.html"
TAG_URL = "tag/{slug}/"
TAG_SAVE_AS = "tag/{slug}/index.html"

TAGS_URL = "tags/"
TAGS_SAVE_AS = "tags/index.html"
CATEGORIES_URL = "categories/"
CATEGORIES_SAVE_AS = "categories/index.html"
ARCHIVES_URL = "archives/"
ARCHIVES_SAVE_AS = "archives/index.html"
# one page per year; archives/ is the overview of the years
YEAR_ARCHIVE_URL = "archives/{date:%Y}/"
YEAR_ARCHIVE_SAVE_AS = "archives/{date:%Y}/index.html"
SEARCH_URL = "search/"
SEARCH_SAVE_AS = "search/index.html"

PLUGIN_PATHS = [
    "./plugins",
    "./pelican-sitemap",
]
PLUGINS = [
    "pelican.plugins.render_math",
    "render_math_fixes",
    "footnotes_in_html",
    "clean_summary",
    "social_image",
    "search_index",
    "series_list",
    "toc",
    "sitemap",
    "pelican_alias",
]

MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.extra": {},
        "markdown.extensions.toc": {},
        # [1] with brackets; numbered in the order of the first citation
        "markdown.extensions.footnotes": {"SUPERSCRIPT_TEXT": "[{}]", "USE_DEFINITION_ORDER": False},
    },
    "output_format": "html5",
}
# process_summary appends a <script> to summaries with math. The templates strip
# the tags, so its source code showed up in previews. base.html loads MathJax anyway.
MATH_JAX = {"auto_insert": False, "process_summary": False}

SITEMAP = {
    "exclude": ["tag/", "category/", "tags/", "archives/", "categories/", "search/"],
    "format": "xml",
}

TOC = {"TOC_HEADERS": "^h[2-3]", "TOC_RUN": "true", "TOC_INCLUDE_TITLE": False}

DIRECT_TEMPLATES = ("index", "tags", "categories", "archives", "search", "404")

ARTICLE_EXCLUDES = ["html5", "js", "python", "pdf"]
PAGE_EXCLUDES = ["html5", "js", "python", "pdf"]

STATIC_PATHS = [
    "images",
    "extra/CNAME",
    "extra/custom.css",
    "extra/print.css",
    "extra/favicon.ico",
    "extra/opensearch.xml",
    "extra/robots.txt",
    "extra/google2946203151914bdb.html",
    "extra/imprint.html",
    "pdf",
    "anki",
    "audio",
    "html5",
    "js",
    "python",
]
EXTRA_PATH_METADATA = {
    "extra/CNAME": {"path": "CNAME"},
    "extra/custom.css": {"path": "static/custom.css"},
    "extra/print.css": {"path": "static/print.css"},
    "extra/favicon.ico": {"path": "favicon.ico"},
    "extra/opensearch.xml": {"path": "opensearch.xml"},
    "extra/robots.txt": {"path": "robots.txt"},
    # Google Search Console checks this file to keep the site verified
    "extra/google2946203151914bdb.html": {"path": "google2946203151914bdb.html"},
    # The old imprint article lived at /imprint/; it redirects to the Impressum page
    "extra/imprint.html": {"path": "imprint/index.html"},
}
OUTPUT_PATH = "/var/www/blog/"
# SUMMARY_MAX_LENGTH = 0

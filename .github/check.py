"""Checks the post sources and the built site: python .github/check.py (after a build into _site)."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
# Any other key is vault-only frontmatter to strip.
KEYS = {
    "layout", "title", "date", "lang", "permalink",
    "wip",        # English: listed under Work in progress. Chinese: unlisted until removed.
    "index",      # false: on no listing
    "hide_toc",   # no table of contents
    "hide_date",  # no date above the title
    "source",     # the vault note the post is generated from (the blog-post skill's publish.py)
}
errors = []
sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}, text
    pairs = (line.split(":", 1) for line in match[1].splitlines() if ":" in line)
    return {k.strip(): v.strip() for k, v in pairs}, text[match.end():]


posts = {}
for path in [*ROOT.glob("*.md"), *ROOT.glob("zh/*.md")]:
    name = path.relative_to(ROOT).as_posix()
    if name in ("CLAUDE.md", "AGENTS.md", "README.md"):
        continue
    meta, body = frontmatter(path.read_text(encoding="utf-8"))
    posts[name] = meta
    if meta.get("layout") != "post" or not meta.get("title") or not meta.get("date"):
        errors.append(f"{name}: needs frontmatter with layout: post, title, date")
    if set(meta) - KEYS:
        errors.append(f"{name}: unknown frontmatter {sorted(set(meta) - KEYS)}")
    prose = re.sub(r"^```(?!dataview).*?^```|`[^`\n]+`", "", body, flags=re.S | re.M)
    if "[[" in prose:
        errors.append(f"{name}: wiki syntax; write [text]({{{{ 'slug' | relative_url }}}}) or ![alt](image/file.png)")
    if "```dataview" in prose:
        errors.append(f"{name}: dataview block does not render here")
    # After a list or quote, kramdown nests such a heading inside it.
    for heading in re.findall(r"^(?:[ \t]*(?:>|[-*+] |\d+\. )|[ \t]+(?=\S)).*\n(#{1,6} .*)", prose, re.M):
        errors.append(f"{name}: needs a blank line before '{heading.strip()}'")

for name, meta in posts.items():
    if not name.startswith("zh/"):
        continue
    # Published Chinese URLs are /zh/<filename>, extensionless; breaking that breaks inbound links.
    if meta.get("lang") != "zh" or meta.get("permalink") != "/" + name[:-3]:
        errors.append(f"{name}: needs lang: zh and permalink: /{name[:-3]}")
    english = posts.get(name[3:])
    if english and english.get("date") != meta.get("date"):
        errors.append(f"{name}: date differs from {name[3:]}")

# By stem: Pages renders a Markdown file without frontmatter to .html.
for stem in ("CLAUDE", "AGENTS", "README", "Gemfile"):
    # startswith, not glob: Windows globs ignore case and would catch claude-code-*.
    for found in (p for p in SITE.iterdir() if p.name.startswith(stem)):
        errors.append(f"_site/{found.name} is published")

for page in SITE.rglob("*.html"):
    for src in re.findall(r'<img[^>]*\ssrc="(?!https?:|data:|//)([^"]+)"', page.read_text(encoding="utf-8")):
        path = unquote(src.split("?")[0])
        target = SITE / path.removeprefix("/blog/") if path.startswith("/") else page.parent / path
        if not target.is_file():
            errors.append(f"_site/{page.relative_to(SITE).as_posix()}: missing image {path}")


def listing(page, zh, wip):
    """The post links in the page's WIP or published section, against what frontmatter says."""
    html = (SITE / page).read_text(encoding="utf-8")
    sections = re.findall(r'<section class="article-section">.*?</section>', html, re.S)
    section = "".join(s for s in sections if ("pulse-dot" in s) == wip)
    got = re.findall(r'<li class="article-item">\s*<a href="/blog/([^"]+)"', section)
    want = {
        name[:-3]: meta.get("date", "")
        for name, meta in posts.items()
        if name.startswith("zh/") == zh
        and meta.get("index") != "false"
        and (meta.get("wip") == "true") == wip
    }
    label = f"_site/{page} {'work in progress' if wip else 'published'}"
    if sorted(got) != sorted(want):
        errors.append(f"{label}: listing differs from frontmatter: {sorted(set(got) ^ set(want))}")
    elif [want[s] for s in got] != sorted(want.values(), reverse=True):
        errors.append(f"{label}: not newest first")
    if not wip:
        counts = re.findall(r'class="count">(\d+)', html) + re.findall(r'class="ll-stat__value">(\d+)', html)[:1]
        if counts != [str(len(want))] * 2:
            errors.append(f"{label}: post counts {counts}, frontmatter says {len(want)}")


listing("index.html", zh=False, wip=False)
listing("index.html", zh=False, wip=True)
listing("zh/index.html", zh=True, wip=False)
for error in errors:
    print(f"[ERROR] {error}")
if not errors:
    print(f"[OK] {len(posts)} posts and both listings")
sys.exit(bool(errors))

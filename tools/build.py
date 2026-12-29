#!/usr/bin/env python3
"""Builds the site: wraps every page body in src/ in the shared header and footer.

    python3 tools/build.py          # writes the .html files at the repo root
    python3 tools/build.py --check  # also checks that every local link resolves

A page in src/ starts with a comment of `key: value` lines, then its body:

    <!--
    title: Ghost Knights — Support
    description: Rules, controls and common questions.
    theme: ghost              (spore | ghost | lucid | empty for the studio look)
    nav: support              (games | devlog | press | about | support: the item marked current)
    image: ghost-knights/media/og.png
    head: <link ...>          (more for the page's <head>, on one line)
    -->
    <main>...</main>

In a body, {{root}} is the relative path back to the site root ("", "../"), so the
site works at the custom domain, at user.github.io/repo/ and from a local server.
Standard library only.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
# The custom domain from CNAME; without one, the GitHub Pages address.
CNAME = ROOT / "CNAME"
BASE = f"https://{CNAME.read_text().strip()}/" if CNAME.exists() else "https://zaghaghi.github.io/xaghoul-game-studio/"

MARK = (
    '<svg viewBox="0 0 64 64" aria-hidden="true">'
    '<path d="M12 58V30a20 20 0 0 1 40 0v28l-6.67-5.5-6.66 5.5-6.67-5.5-6.67 5.5-6.66-5.5z" fill="#fbf8f1"/>'
    '<circle cx="25" cy="31" r="5.5" fill="#161514"/>'
    '<path d="M34.5 26.5l9 9m0-9l-9 9" stroke="#c2b280" stroke-width="4.5" stroke-linecap="round"/>'
    "</svg>"
)

NAV = [
    ("games", "Games", "index.html#games"),
    ("devlog", "Devlog", "devlog/"),
    ("press", "Press", "press/"),
    ("about", "About", "index.html#about"),
    ("support", "Support", "support/"),
]


def header(root: str, current: str) -> str:
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{root}{href}"{cur if key == current else ""}>{label}</a>' for key, label, href in NAV
    )
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
  <a class="brand" href="{root}" aria-label="Xaghoul, home">{MARK}<span><b>xaghoul</b><small>game studio</small></span></a>
  <nav class="nav" aria-label="Main">{links}</nav>
</div></header>"""


def footer(root: str) -> str:
    return f"""<footer class="site-footer"><div class="wrap">
  <div class="footer-grid">
    <div>
      <a class="brand" href="{root}" aria-label="Xaghoul, home">{MARK}<span><b>xaghoul</b><small>game studio</small></span></a>
      <p style="margin-top:1rem;max-width:34ch">Small games, made by one person. No ads, no accounts, no tracking.</p>
    </div>
    <div><h4>Games</h4><ul>
      <li><a href="{root}spore-and-skog/">Spore &amp; Skog</a></li>
      <li><a href="{root}ghost-knights/">Ghost Knights</a></li>
      <li><a href="{root}lucid-protocol/">Lucid Protocol</a> (soon)</li>
    </ul></div>
    <div><h4>Support</h4><ul>
      <li><a href="{root}spore-and-skog/support.html">Spore &amp; Skog help</a></li>
      <li><a href="{root}ghost-knights/support.html">Ghost Knights help</a></li>
      <li><a href="{root}lucid-protocol/support.html">Lucid Protocol help</a></li>
      <li><a href="{root}support/">Report a problem</a></li>
    </ul></div>
    <div><h4>Studio</h4><ul>
      <li><a href="{root}index.html#about">About</a></li>
      <li><a href="{root}devlog/">Devlog</a></li>
      <li><a href="{root}press/">Press kit</a></li>
      <li><a href="{root}privacy.html">Privacy</a></li>
    </ul></div>
  </div>
  <div class="footer-base"><span>© <span data-year>2026</span> Hamed Zaghaghi · Xaghoul</span><span>Games made with Rust and Bevy.</span></div>
  <p class="legal">Apple, the Apple logo, iPhone, iPad and Mac are trademarks of Apple Inc., registered in the U.S. and other countries and regions. App Store is a service mark of Apple Inc. Google Play is a trademark of Google LLC.</p>
</div></footer>"""


def page(meta: dict, body: str, rel: Path) -> str:
    depth = len(rel.parent.parts)
    # The 404 page is served at any depth, so it links from the domain's root.
    root = BASE if rel.name == "404.html" else "../" * depth
    url_path = rel.as_posix().removesuffix("index.html")
    title = meta.get("title", "Xaghoul")
    desc = meta.get("description", "")
    theme = meta.get("theme", "").strip()
    image = meta.get("image", "assets/img/og.png")
    icon = meta.get("icon", "assets/img/favicon.svg")
    body = body.replace("{{root}}", root)
    cls = f' class="t-{theme}"' if theme else ""
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{url_path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Xaghoul">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}{url_path}">
<meta property="og:image" content="{BASE}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{'#1c1c1c' if theme == 'ghost' else '#161514'}">
<link rel="icon" href="{root}{icon}" type="image/{'svg+xml' if icon.endswith('.svg') else 'png'}">
<link rel="apple-touch-icon" href="{root}{meta.get('touch-icon', 'assets/img/touch-icon.png')}">
<link rel="stylesheet" href="{root}assets/css/site.css">
{meta.get('head', '')}
</head>
<body{cls}>
{header(root, meta.get('nav', ''))}
{body.strip()}
{footer(root)}
<script src="{root}assets/js/site.js" defer></script>
</body>
</html>
"""


def parse(text: str):
    m = re.match(r"\s*<!--(.*?)-->", text, re.S)
    meta = {}
    if m:
        for line in m.group(1).strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        text = text[m.end():]
    return meta, text


def check(paths):
    bad = 0
    for out in paths:
        for href in re.findall(r'(?:href|src|data-full|poster)="([^"#?]+)', out.read_text()):
            if re.match(r"(https?:|mailto:|data:)", href) and not href.startswith(BASE):
                continue
            if href.startswith(BASE):
                href = "/" + href[len(BASE):]
            target = (ROOT / href.lstrip("/")) if href.startswith("/") else (out.parent / href).resolve()
            if href.endswith("/") or target.is_dir():
                target = target / "index.html"
            if not target.exists():
                print(f"  broken: {out.relative_to(ROOT)} -> {href}")
                bad += 1
    return bad


def main():
    written = []
    for src in sorted(SRC.rglob("*.html")):
        rel = src.relative_to(SRC)
        meta, body = parse(src.read_text())
        out = ROOT / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(meta, body, rel))
        written.append(out)
    # sitemap of every page but the 404
    urls = [o.relative_to(ROOT).as_posix().removesuffix("index.html") for o in written if o.name != "404.html"]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{BASE}{u}</loc></url>\n" for u in urls)
        + "</urlset>\n"
    )
    print(f"built {len(written)} pages for {BASE}")
    if "--check" in sys.argv:
        bad = check(written)
        print("links ok" if not bad else f"{bad} broken links")
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

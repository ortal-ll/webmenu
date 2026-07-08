#!/usr/bin/env python3
"""Generate localized menu HTML pages from menu_data.py."""

import os
import html
from menu_data import META, SECTIONS

LANGS = ["ru", "kk", "en", "zh"]
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "menu")


def esc(text):
    return html.escape(text) if text else ""


def render_item(item, lang):
    name = esc(item["name"][lang])
    price = esc(item["price"])
    vol = item.get("volume")
    vol_html = ""
    if vol and vol.get(lang):
        vol_html = f' <span class="volume">{esc(vol[lang])}</span>'

    desc_html = ""
    desc = item.get("desc")
    if desc and desc.get(lang):
        desc_html = f'<div class="description">{esc(desc[lang])}</div>'

    return f"""      <div class="menu-item">
        <div class="item-info">
          <div class="item-name">{name}{vol_html}</div>
          {desc_html}
        </div>
        <div class="price">{price}</div>
      </div>"""


def render_items(items, lang, compact=False):
    cls = ' class="menu-item compact-item"' if compact else ' class="menu-item"'
    parts = []
    for item in items:
        name = esc(item["name"][lang])
        price = esc(item["price"])
        vol = item.get("volume")
        vol_html = ""
        if vol and vol.get(lang):
            vol_html = f' <span class="volume">{esc(vol[lang])}</span>'

        desc_html = ""
        desc = item.get("desc")
        if desc and desc.get(lang):
            desc_html = f'<div class="description">{esc(desc[lang])}</div>'

        parts.append(f"""      <div{cls}>
        <div class="item-info">
          <div class="item-name">{name}{vol_html}</div>
          {desc_html}
        </div>
        <div class="price">{price}</div>
      </div>""")
    return "\n".join(parts)


def render_subsection(sub, lang):
    title = esc(sub["title"][lang])
    items = render_items(sub["items"], lang)
    return f"""      <div class="subsection-title">{title}</div>
{items}"""


def render_section(section, lang):
    title = esc(section["title"][lang])
    body = ""

    if section.get("layout") == "double-col":
        items = section["items"]
        split_at = section.get("col_split")
        if split_at is None:
            split_at = (len(items) + 1) // 2
        left = render_items(items[:split_at], lang, compact=True)
        right = render_items(items[split_at:], lang, compact=True)
        body = f"""      <div class="double-col">
        <div>
{left}
        </div>
        <div>
{right}
        </div>
      </div>"""
    elif section.get("subsections"):
        parts = []
        for sub in section["subsections"]:
            parts.append(render_subsection(sub, lang))
        body = "\n".join(parts)
    else:
        body = render_items(section["items"], lang)

    return f"""    <div class="section">
      <div class="section-title"><span>{title}</span></div>
{body}
    </div>"""


def build_page(lang):
    meta = META[lang]
    sections_html = "\n\n".join(render_section(s, lang) for s in SECTIONS)
    notes_html = "\n".join(f"      <div>{esc(n)}</div>" for n in meta["notes"])

    return f"""<!DOCTYPE html>
<html lang="{meta['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, user-scalable=yes, viewport-fit=cover">
  <meta name="theme-color" content="#fdfdf9">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="default">
  <title>{esc(meta['title'])}</title>
  <link rel="stylesheet" href="../css/common.css">
</head>
<body class="menu-page">
  <div id="loadingScreen" class="loading-screen">
    <div class="loader-logo">Fergana</div>
    <div class="loader-line"></div>
    <div class="loader-spinner">
      <div class="dot"></div>
      <div class="dot"></div>
      <div class="dot"></div>
    </div>
  </div>

  <article id="menuContainer" class="menu-container">
    <a href="../index.html" class="back-link" onclick="FerganaNav.markFastHome()">{esc(meta['back'])}</a>

    <header class="menu-header">
      <h1 class="restaurant-name">Fergana</h1>
      <div class="subtitle">{esc(meta['subtitle'])}</div>
      <div class="divider"></div>
    </header>

{sections_html}

    <div class="note">
{notes_html}
    </div>
    <div class="footer-signature">Fergana · Kazzhol</div>
  </article>

  <script src="../js/loader.js"></script>
  <script src="../js/touch.js"></script>
  <script>
    FerganaLoader.init({{ nextScreenId: 'menuContainer', mode: 'menu' }});
  </script>
</body>
</html>
"""


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for lang in LANGS:
        path = os.path.join(OUT_DIR, f"{lang}.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(build_page(lang))
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()

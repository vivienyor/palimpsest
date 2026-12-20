import os
import re
from datetime import datetime

CONTENT_DIR = "content"
SECTIONS = {
    "geopolitics": {
        "title": "Geopolitics",
        "desc": "Structural geopolitical analysis, regional transformations, and global power architecture."
    },
    "macroeconomics": {
        "title": "Macroeconomics",
        "desc": "Global economic architecture, jurisdictions, financial compliance, and supply chains."
    },
    "technorealism": {
        "title": "Technorealism",
        "desc": "Transactional technorealism, Technological Westphalia, Cyber-Baroque, and sovereign digital infrastructure."
    }
}

FILENAME_PATTERN = re.compile(r"^(en|ru|fr|es)_(\d{2}-\d{2}-\d{4})_(.+)\.md$", re.IGNORECASE)

def extract_title(filepath, fallback):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    match = re.search(r"^---\s*.*?^title:\s*[\"']?(.*?)[\"']?\s*$.*?^---", text, re.MULTILINE | re.DOTALL)
    if match:
        return match.group(1).strip()
    return fallback

def render_filter_block(articles, show_section_badge=False, empty_msg="No publications yet."):
    counts = {"en": 0, "ru": 0, "fr": 0, "es": 0}
    for a in articles:
        if a["lang"] in counts:
            counts[a["lang"]] += 1

    if not articles:
        feed_html = f'<p><em>{empty_msg}</em></p>'
    else:
        items = []
        for art in articles:
            lang_upper = art["lang"].upper()
            badge = (
                f'<span style="font-size: 0.8em; opacity: 0.8; font-family: monospace;">[{art["section"].upper()}]</span> &nbsp;|&nbsp; '
                if show_section_badge else ""
            )
            items.append(
                f'    <li class="pub-item lang-{art["lang"]}" style="margin-bottom: 10px; list-style: none;">'
                f'<span style="font-family: monospace; opacity: 0.75;">{art["date_str"]}</span> &nbsp;|&nbsp; '
                f'<strong style="font-size: 0.85em; padding: 2px 6px; border: 1px solid currentColor; border-radius: 4px;">{lang_upper}</strong> &nbsp;|&nbsp; '
                f'{badge}'
                f'<a href="{art["url"]}" class="internal">{art["title"]}</a>'
                f'</li>'
            )
        feed_html = '  <ul id="pub-list" style="padding-left: 0; margin-top: 15px;">\n' + "\n".join(items) + '\n  </ul>'

    return f"""<div class="vsci-filter-box">
  <input type="radio" name="vsci-lang" id="flt-all" checked>
  <label for="flt-all">All ({len(articles)})</label>

  <input type="radio" name="vsci-lang" id="flt-en">
  <label for="flt-en">EN ({counts['en']})</label>

  <input type="radio" name="vsci-lang" id="flt-ru">
  <label for="flt-ru">RU ({counts['ru']})</label>

  <input type="radio" name="vsci-lang" id="flt-fr">
  <label for="flt-fr">FR ({counts['fr']})</label>

  <input type="radio" name="vsci-lang" id="flt-es">
  <label for="flt-es">ES ({counts['es']})</label>

{feed_html}
</div>"""

def build_all():
    all_articles = []

    for sec_slug, sec_info in SECTIONS.items():
        sec_dir = os.path.join(CONTENT_DIR, sec_slug)
        os.makedirs(sec_dir, exist_ok=True)
        sec_articles = []

        for filename in os.listdir(sec_dir):
            match = FILENAME_PATTERN.match(filename)
            if not match:
                continue

            lang = match.group(1).lower()
            date_str = match.group(2)
            slug = match.group(3)
            filepath = os.path.join(sec_dir, filename)

            try:
                date_obj = datetime.strptime(date_str, "%d-%m-%Y")
            except ValueError:
                continue

            title = extract_title(filepath, slug.replace("-", " "))
            note_name = filename[:-3]

            sec_articles.append({
                "date_obj": date_obj,
                "date_str": date_str,
                "lang": lang,
                "section": sec_slug,
                "title": title,
                "url": f"./{note_name}"
            })

            all_articles.append({
                "date_obj": date_obj,
                "date_str": date_str,
                "lang": lang,
                "section": sec_slug,
                "title": title,
                "url": f"./{sec_slug}/{note_name}"
            })

        sec_articles.sort(key=lambda x: x["date_obj"], reverse=True)
        sec_filter_html = render_filter_block(
            sec_articles,
            show_section_badge=False,
            empty_msg=f"No publications in {sec_info['title']} yet."
        )

        sec_content = f"""---
title: {sec_info['title']}
---

**Navigation:** [Home](../index) | [Geopolitics](../geopolitics/index) | [Macroeconomics](../macroeconomics/index) | [Technorealism](../technorealism/index) | [About](../about)

---

{sec_info['desc']}

{sec_filter_html}
"""
        with open(os.path.join(sec_dir, "index.md"), "w", encoding="utf-8") as f:
            f.write(sec_content)

    all_articles.sort(key=lambda x: x["date_obj"], reverse=True)
    main_filter_html = render_filter_block(
        all_articles,
        show_section_badge=True,
        empty_msg="No publications yet. Add files to geopolitics/, macroeconomics/, or technorealism/."
    )

    main_content = f"""---
title: PALIMPSEST
---

**Navigation:** [Geopolitics](geopolitics/index) | [Macroeconomics](macroeconomics/index) | [Technorealism](technorealism/index) | [About](about)

---

**Vivien Yor** — independent strategic expert, systems analyst, and author. Structural geopolitical analysis, global macroeconomics, and transactional technorealism.

### Published Analyses & Chronological Stream
*Chronological analytical notes, essays & strategic reviews — **PALIMPSEST***

{main_filter_html}
"""
    with open(os.path.join(CONTENT_DIR, "index.md"), "w", encoding="utf-8") as f:
        f.write(main_content)

    print(f"Updated PALIMPSEST feeds with {len(all_articles)} total articles.")

if __name__ == "__main__":
    build_all()

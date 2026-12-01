"""Build answered copies of the slide decks.

Most exercise slides are images, so instead of writing on them an answer-key page is inserted
right after each exercise page, styled like the Canva slides.

Data (answer_keys.json):  { "<deck file>": [ {"after": <1-based page>, "title": "...", "rows": [[text, note], ...]} ] }
  text: "*answer*" is shown red and bold, "\n" breaks the line. note: short grey hint, "" for none.
  Several entries with the same "after" become consecutive pages, in the order listed.

Usage (from the course folder):  python quiz-app/scripts/answer_keys.py [data.json]
Writes "<deck> - Answers.pdf" next to each original deck; then run compress_slides.py for the web copies.
"""
import html
import json
import pathlib
import re
import sys

import fitz  # PyMuPDF

root = pathlib.Path(__file__).resolve().parents[2]
src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).with_name("answer_keys.json")
data = json.loads(src.read_text(encoding="utf-8"))
fitz.TOOLS.mupdf_display_errors(False)


def css(s):  # sizes are tuned for 1440-pt-wide Canva slides, scaled for other widths
    return f"""
* {{ font-family: sans-serif; }}
h1 {{ font-size: {40 * s}px; text-align: center; margin: 0; }}
p {{ font-size: {30 * s}px; margin: 0 0 {14 * s}px 0; }}
b {{ color: #d0312d; }}
span {{ color: #777; font-size: {22 * s}px; }}
"""


def row(text, note):
    t = re.sub(r"[*](.+?)[*]", r"<b>\1</b>", html.escape(text).replace("\n", "<br>"))
    return f"<p>{t}" + (f" <span>({html.escape(note)})</span>" if note else "") + "</p>"


for name, keys in data.items():
    doc = fitz.open(root / name)
    # Back to front so page numbers stay valid; equal "after"s reversed so they end up in listed order.
    for k in reversed(sorted(keys, key=lambda k: k["after"])):
        w, h = doc[k["after"] - 1].rect.width, doc[k["after"] - 1].rect.height
        s = w / 1440
        page = doc.new_page(k["after"], width=w, height=h)
        page.draw_rect(page.rect, color=None, fill=(0.84, 0.91, 0.96))
        page.draw_rect(fitz.Rect(80 * s, 40 * s, w - 80 * s, 128 * s), color=(0, 0, 0), fill=(0.98, 0.78, 0.25), width=s)
        page.draw_rect(fitz.Rect(80 * s, 150 * s, w - 80 * s, h - 30 * s), color=None, fill=(1, 1, 1))
        page.insert_htmlbox(fitz.Rect(80 * s, 58 * s, w - 80 * s, 128 * s), f"<h1>{html.escape(k['title'])}</h1>", css=css(s))
        body = "".join(row(*r) for r in k["rows"])
        spare, _ = page.insert_htmlbox(fitz.Rect(110 * s, 175 * s, w - 110 * s, h - 40 * s), body, css=css(s), scale_low=0.7)
        assert spare >= 0, f"{name}: '{k['title']}' after page {k['after']} does not fit, split it into two entries"
    out = root / name.replace(".pdf", " - Answers.pdf")
    doc.save(out, garbage=3, deflate=True)
    print(f"{len(doc):3} pages  {out.name}")

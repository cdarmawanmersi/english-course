"""Build the answered copy of the Meeting 17 review slides.

The exercise slides are images, so instead of writing on them an answer-key page is inserted
after each exercise page. Answers match the m17 questions in src/lib/questions.js.

Usage (from the course folder):  python quiz-app/scripts/m17_answers.py
Then run compress_slides.py to make the web copy.
"""
import pathlib
import re

import fitz  # PyMuPDF

root = pathlib.Path(__file__).resolve().parents[2]
SRC = root / "Meeting 17_Let’s Review!.pdf"
OUT = root / "Meeting 17_Let’s Review! - Answers.pdf"

# (title, start number, [(sentence with *answer*, why)]); inserted after the given 0-based page
KEYS = {
    2: ("Answer Key · Tenses", 1, [
        ("Mom *went* to the airport yesterday.", "yesterday → Simple Past"),
        ("They *are writing* letters at the moment.", "at the moment → Present Continuous"),
        ("She *finished* her homework last night.", "last night → Simple Past"),
        ("We *will go* to Bali next month.", "next month → will + V1"),
        ("The kids *are playing* outside right now.", "right now → Present Continuous"),
        ("He *has visited* Paris many times.", "many times → Present Perfect"),
        ("I *eat* breakfast at 7 a.m. every day.", "every day → Simple Present"),
        ("The meeting *started* at 9 a.m. yesterday.", "yesterday → Simple Past"),
        ("They *will join* the workshop tomorrow.", "tomorrow → will + V1"),
        ("She *is cooking* dinner now.", "now → Present Continuous"),
    ]),
    3: ("Answer Key · Tenses", 11, [
        ("My brother *washed* his car last weekend.", "last weekend → Simple Past"),
        ("We *have finished* our project.", "have + V3"),
        ("She *will buy* a new phone next week.", "next week → will + V1"),
        ("They *are studying* for the test right now.", "right now → Present Continuous"),
        ("I *have seen* that movie already.", "already → Present Perfect"),
        ("He *took* the bus to work yesterday.", "yesterday → Simple Past"),
        ("The students *practice* English every day.", "every day → Simple Present"),
        ("She *has worked* here since 2018.", "since → Present Perfect"),
        ("We *will meet* them later.", "later → will + V1"),
        ("He *is fixing* the computer at the moment.", "at the moment → Present Continuous"),
    ]),
    6: ("Answer Key · Adjectives -ed / -ing", 1, [
        ("The movie was so *boring* that I almost fell asleep.", "penyebab → -ing"),
        ("I was really *excited* about my upcoming trip.", "perasaan → -ed"),
        ("The students felt *confused* after listening to the teacher's explanation.", "perasaan → -ed"),
        ("The news about the accident was *shocking*.", "penyebab → -ing"),
        ("My little brother is *frightened* of dogs.", "perasaan → -ed"),
        ("We were *amazed* by the beautiful scenery.", "perasaan → -ed"),
        ("The long meeting was *exhausting* for everyone.", "penyebab → -ing"),
        ("She felt *embarrassed* when she forgot her friend's name.", "perasaan → -ed"),
        ("The football match was very *exciting*, especially in the final minutes.", "penyebab → -ing"),
        ("I was *disappointed* with the service at the restaurant.", "perasaan → -ed"),
    ]),
    7: ("Answer Key · Relative Pronouns", 1, [
        ("The teacher *who* teaches English is very friendly.", "orang · that juga benar"),
        ("The woman *whose* car was stolen reported it to the police.", "milik"),
        ("The restaurant *which* we visited last weekend was excellent.", "benda · that juga benar"),
        ("The boy *who* won the competition is my cousin.", "orang · that juga benar"),
        ("The laptop *which* belongs to my sister is very expensive.", "benda · that juga benar"),
        ("The doctor *who* lives next door is very kind.", "orang · that juga benar"),
        ("The student *whose* assignment received the highest score is very hardworking.", "milik"),
        ("The movie *which* we watched last night was really interesting.", "benda · that juga benar"),
        ("The man *who* works at the bank is my uncle.", "orang · that juga benar"),
        ("The house *whose* roof was damaged by the storm needs repairs.", "milik"),
    ]),
}

CSS = """
* { font-family: sans-serif; }
h1 { font-size: 40px; text-align: center; margin: 0 0 22px 0; }
p { font-size: 30px; margin: 0 0 14px 0; }
b { color: #d0312d; }
span { color: #777; font-size: 22px; }
"""

doc = fitz.open(SRC)
for page_no in sorted(KEYS, reverse=True):  # back to front so earlier indexes stay valid
    title, start, rows = KEYS[page_no]
    w, h = doc[page_no].rect.width, doc[page_no].rect.height
    page = doc.new_page(page_no + 1, width=w, height=h)
    page.draw_rect(page.rect, color=None, fill=(0.84, 0.91, 0.96))  # slide background blue
    page.draw_rect(fitz.Rect(80, 40, w - 80, 128), color=(0, 0, 0), fill=(0.98, 0.78, 0.25), width=1)
    page.draw_rect(fitz.Rect(80, 150, w - 80, h - 30), color=None, fill=(1, 1, 1))
    page.insert_htmlbox(fitz.Rect(80, 58, w - 80, 128), f"<h1>{title}</h1>", css=CSS)
    items = "".join(
        f"<p>{n}. {re.sub(r'[*](.+?)[*]', r'<b>\1</b>', s)} <span>({why})</span></p>"
        for n, (s, why) in enumerate(rows, start)
    )
    spare = page.insert_htmlbox(fitz.Rect(110, 175, w - 110, h - 40), items, css=CSS)
    assert spare[0] >= 0, f"answer key for page {page_no + 1} does not fit"

doc.save(OUT, garbage=3, deflate=True)
print(f"{OUT.name}: {len(doc)} pages")

"""Make light, web-sized copies of the slide PDFs for the in-app preview.

Shrinks and re-encodes every embedded image (Canva hides many inside patterns and forms,
so each image object is rewritten directly). Text and vector shapes are untouched,
so slides stay sharp and searchable. Originals are never modified.

Usage (from the course folder):  python quiz-app/scripts/compress_slides.py [MAX_PX] [QUALITY]
Reads the PDFs listed in quiz-app/src/lib/questions.js, writes them to slides/ and updates
the sizes shown on the "Lihat slide lengkap" buttons. Defaults keep image-heavy decks under 1 MB;
vector-heavy ones (the trivia quiz, ~1.6 MB) can't shrink further this way.
"""
import pathlib
import re
import sys

import fitz  # PyMuPDF

MAX_PX = int(sys.argv[1]) if len(sys.argv) > 1 else 560  # longest image side after shrinking
QUALITY = int(sys.argv[2]) if len(sys.argv) > 2 else 40  # JPEG quality
fitz.TOOLS.mupdf_display_errors(False)  # Canva files trigger harmless "missing Pattern" warnings


def shrink(doc, xref, is_mask):
    obj = doc.xref_object(xref)
    if "/ImageMask true" in obj or "/BitsPerComponent 8" not in obj or len(doc.xref_stream_raw(xref)) < 20_000:
        return  # stencil masks and small images aren't worth touching
    pix = fitz.Pixmap(doc, xref)
    if pix.alpha:
        pix = fitz.Pixmap(pix, 0)
    if pix.colorspace and pix.colorspace.n not in (1, 3):
        pix = fitz.Pixmap(fitz.csRGB, pix)
    f = MAX_PX / max(pix.width, pix.height)
    if f < 1:
        pix = fitz.Pixmap(pix, max(1, round(pix.width * f)), max(1, round(pix.height * f)), None)
    gray = pix.n == 1
    if is_mask:  # soft masks (transparency) stay lossless so edges don't fringe
        doc.update_stream(xref, pix.samples, compress=True)
    else:
        doc.update_stream(xref, pix.tobytes("jpeg", jpg_quality=QUALITY), compress=False)
        doc.xref_set_key(xref, "Filter", "/DCTDecode")
    doc.xref_set_key(xref, "Width", str(pix.width))
    doc.xref_set_key(xref, "Height", str(pix.height))
    doc.xref_set_key(xref, "ColorSpace", "/DeviceGray" if gray else "/DeviceRGB")
    for key in ("DecodeParms", "Decode", "Intent"):
        doc.xref_set_key(xref, key, "null")


root = pathlib.Path(__file__).resolve().parents[2]
src = root / "quiz-app/src/lib/questions.js"
code = src.read_text(encoding="utf-8")
names = re.findall(r'file: "([^"]+\.pdf)"', code)
out = root / "slides"
out.mkdir(exist_ok=True)

for name in names:
    doc = fitz.open(root / name)
    images = [x for x in range(1, doc.xref_length()) if doc.xref_get_key(x, "Subtype")[1] == "/Image"]
    masks = {int(m.group(1)) for x in images if (m := re.search(r"/SMask (\d+) 0 R", doc.xref_object(x)))}
    for x in images:
        shrink(doc, x, x in masks)
    doc.subset_fonts()
    doc.save(out / name, garbage=4, deflate=True, clean=True)
    before, after = (root / name).stat().st_size, (out / name).stat().st_size
    print(f"{after / 1e3:6.0f} KB  (was {before / 1e3:6.0f} KB)  {name}")
    code = re.sub(rf'(file: "{re.escape(name)}", bytes: )\d+', rf"\g<1>{after}", code)

src.write_text(code, encoding="utf-8")

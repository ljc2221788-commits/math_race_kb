# -*- coding: utf-8 -*-
"""
Step 1: extract text from PDFs into raw_text/, render scan pages into raw_images/.

Rules (per user spec):
- Extract text with pymupdf into raw_text/<pdf stem>.txt, page-separated.
- If a PDF's total extracted text < 100 chars, treat it as a pure scan:
  render every page at 150 DPI to raw_images/<pdf stem>/p###.png
- Also, per page: if a page's extracted text < 20 chars -> render that page
  (covers mixed scanned/text docs, "less than 100 chars" per page usage).
- Additionally flag pages whose text looks like garbled formulas (low CJK/ASCII
  ratio or heavy replacement chars) and render those too.
"""
import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(r"D:\math_race_kb")
PDF_DIR = ROOT / "mineru_out"
OUT = Path(r"D:\math_race_kb\work_01_exams")
TEXT_DIR = OUT / "raw_text"
IMG_DIR = OUT / "raw_images"
TEXT_DIR.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)

DPI = 150

CJK = re.compile(r"[\u4e00-\u9fff]")
MEANINGFUL = re.compile(r"[\u4e00-\u9fffA-Za-z0-9+\-=<>≤≥∫∑√π∞∂～…·.,，。；：（）()\[\]{}]")
BAD = re.compile(r"[\ufffd\u25a1\u25a0]")


def garbled(text: str) -> bool:
    """Heuristic: page text dominated by unusable bytes."""
    stripped = re.sub(r"\s", "", text)
    if not stripped:
        return True
    meaningful = len(MEANINGFUL.findall(stripped))
    bad = len(BAD.findall(stripped))
    if bad >= 5:
        return True
    return meaningful / len(stripped) < 0.6


def main():
    pdfs = sorted(PDF_DIR.glob("*.pdf"))
    report = []
    for pdf in pdfs:
        stem = pdf.stem
        doc = pymupdf.open(pdf)
        pages_text = []
        render_pages = []
        for i, page in enumerate(doc):
            t = page.get_text("text") or ""
            pages_text.append(t)
            if len(t.strip()) < 20 or garbled(t):
                render_pages.append(i + 1)
        total = sum(len(t.strip()) for t in pages_text)

        out_txt = TEXT_DIR / f"{stem}.txt"
        with out_txt.open("w", encoding="utf-8") as f:
            f.write(f"# SOURCE: {pdf.name}\n")
            f.write(f"# PAGES: {len(doc)}  TOTAL_TEXT_CHARS: {total}\n")
            for i, t in enumerate(pages_text):
                f.write(f"\n===== PAGE {i+1} =====\n")
                f.write(t)

        imgdir = IMG_DIR / stem
        if total < 100:
            # pure scan: render everything
            render_pages = list(range(1, len(doc) + 1))
        if render_pages:
            imgdir.mkdir(parents=True, exist_ok=True)
            for pno in render_pages:
                png = imgdir / f"p{pno:03d}.png"
                if png.exists():
                    continue
                page = doc[pno - 1]
                pix = page.get_pixmap(dpi=DPI)
                pix.save(png)
        doc.close()
        report.append((pdf.name, len(pages_text), total, len(render_pages)))

    print(f"{'PDF':<80} {'pages':>5} {'chars':>8} {'rendered':>8}")
    for name, npages, total, nrender in report:
        print(f"{name[:78]:<80} {npages:>5} {total:>8} {nrender:>8}")
    print(f"\nTotal PDFs: {len(report)}")
    print(f"Pure/partial-scan PDFs: {sum(1 for r in report if r[3] == r[1] and r[1] > 0)}")


if __name__ == "__main__":
    sys.exit(main())

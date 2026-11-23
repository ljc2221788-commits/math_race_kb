# -*- coding: utf-8 -*-
"""Render every page of every PDF at 150 DPI into raw_images/<stem>/p###.png (idempotent)."""
from pathlib import Path
import pymupdf

PDF_DIR = Path(r"D:\math_race_kb\mineru_out")
IMG_DIR = Path(r"D:\math_race_kb\work_01_exams\raw_images")
IMG_DIR.mkdir(parents=True, exist_ok=True)

for pdf in sorted(PDF_DIR.glob("*.pdf")):
    d = IMG_DIR / pdf.stem
    d.mkdir(exist_ok=True)
    doc = pymupdf.open(pdf)
    made = 0
    for i, page in enumerate(doc):
        png = d / f"p{i+1:03d}.png"
        if png.exists() and png.stat().st_size > 5000:
            continue
        page.get_pixmap(dpi=150).save(png)
        made += 1
    doc.close()
    print(f"{pdf.stem}: {len(list(d.glob('*.png')))} pages ({made} new)")

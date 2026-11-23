"""Inspect docx structure to understand headings and content layout."""
import zipfile
import lxml.etree as ET
import os

BASE = r"D:\math_race_kb\mineru_out"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"

files = [
    "MinerU_docx_大学生数学竞赛教程_2121088629358043136.docx",
    "MinerU_docx_大学生数学竞赛教程_2121088796211650560.docx",
    "MinerU_docx_大学生数学竞赛教程_2121092379422334976.docx",
]

for fname in files:
    path = os.path.join(BASE, fname)
    z = zipfile.ZipFile(path)
    xml = z.read("word/document.xml")
    tree = ET.fromstring(xml)
    ns = {"w": W}
    paras = tree.findall(".//w:p", ns)
    print(f"\n{'='*60}")
    print(f"File: {fname}")
    print(f"Total paragraphs: {len(paras)}")
    
    # Show first 100 non-empty paragraphs with style info
    shown = 0
    for i, p in enumerate(paras):
        texts = p.findall(".//w:t", ns)
        text = "".join(t.text or "" for t in texts).strip()
        if not text:
            continue
        pPr = p.find("w:pPr", ns)
        style = ""
        if pPr is not None:
            pStyle = pPr.find("w:pStyle", ns)
            if pStyle is not None:
                style = pStyle.get(f"{{{W}}}val", "")
        if style or shown < 50:
            print(f"  [{i}] style={style!r}: {text[:80]}")
        shown += 1
        if shown >= 50:
            break

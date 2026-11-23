# -*- coding: utf-8 -*-
"""
Stage 1: Convert MinerU .docx -> Markdown (pandoc preferred, python-docx XML fallback),
merge by book title, split into slices <= 12,000 chars, store in chunks/puheping/ and chunks/zhidao/.
"""
import os
import re
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(r"D:\math_race_kb\work_02_pu_zhidao")
SRC = Path(r"D:\math_race_kb\mineru_out")
PANDOC = r"D:\pandoc-3.9.0.2\pandoc.exe"
MAX_CHARS = 12000

# book -> list of (volume_label, docx_path)
BOOKS = {
    "puheping": [
        ("vol1", SRC / "MinerU_docx_蒲和平_-_大学生数学竞赛教程-电子工业出版社_(2014)_2121089812634116096.docx"),
        ("vol2", SRC / "MinerU_docx_蒲和平_-_大学生数学竞赛教程-电子工业出版社_(2014)_2121089865876611072.docx"),
        ("vol3", SRC / "MinerU_docx_蒲和平_-_大学生数学竞赛教程-电子工业出版社_(2014)_2121092329489145856.docx"),
    ],
    "zhidao": [
        ("vol1", SRC / "MinerU_docx_大学数学竞赛指导_2121088115518054400.docx"),
        ("vol2", SRC / "MinerU_docx_大学数学竞赛指导_2121088462546382848.docx"),
    ],
}

BOOK_TITLE = {
    "puheping": "《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)",
    "zhidao": "《大学数学竞赛指导》",
}

CHUNK_DIR = {"puheping": ROOT / "chunks" / "puheping", "zhidao": ROOT / "chunks" / "zhidao"}
MEDIA_DIR = ROOT / "media"


def pandoc_convert(docx: Path, out_md: Path, media_dir: Path) -> bool:
    """Use pandoc to convert docx -> markdown, extracting media. Returns True on success."""
    try:
        media_dir.mkdir(parents=True, exist_ok=True)
        cmd = [
            PANDOC, str(docx),
            "-t", "markdown",
            "--extract-media", str(media_dir),
            "--wrap=none",
            "-o", str(out_md),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if res.returncode != 0:
            print(f"[pandoc FAIL] {docx.name}: {res.stderr.strip()[:300]}", file=sys.stderr)
            return False
        return True
    except Exception as e:
        print(f"[pandoc EXC] {docx.name}: {e}", file=sys.stderr)
        return False


def docx_xml_fallback(docx: Path, out_md: Path, media_dir: Path) -> bool:
    """Fallback: unzip .docx, read word/document.xml, extract paragraphs + images."""
    try:
        media_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(docx) as z:
            # collect media files
            media_names = [n for n in z.namelist() if n.startswith("word/media/")]
            for n in media_names:
                data = z.read(n)
                (media_dir / Path(n).name).write_bytes(data)
            xml = z.read("word/document.xml")
        root = ET.fromstring(xml)
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        lines = []
        for p in root.findall(".//w:p", ns):
            texts = [t.text or "" for t in p.findall(".//w:t", ns)]
            line = "".join(texts)
            if line.strip():
                lines.append(line)
        out_md.write_text("\n".join(lines), encoding="utf-8")
        return True
    except Exception as e:
        print(f"[xml FAIL] {docx.name}: {e}", file=sys.stderr)
        return False


def convert_docx(docx: Path, out_md: Path, media_dir: Path) -> str:
    if pandoc_convert(docx, out_md, media_dir):
        return "pandoc"
    if docx_xml_fallback(docx, out_md, media_dir):
        return "xml"
    raise RuntimeError(f"Cannot convert {docx}")


def split_by_chapter(md_text: str):
    """
    Split markdown into chapters by ATX header '# '. Returns list of (chapter_title, content).
    Content includes the header line itself.
    """
    # Normalize line endings
    md_text = md_text.replace("\r\n", "\n").replace("\r", "\n")
    lines = md_text.split("\n")
    chapters = []
    cur_title = None
    cur_lines = []
    for ln in lines:
        if re.match(r"^#\s+", ln):
            if cur_title is not None:
                chapters.append((cur_title, "\n".join(cur_lines)))
            cur_title = ln.strip()
            cur_lines = [ln]
        else:
            cur_lines.append(ln)
    if cur_title is not None:
        chapters.append((cur_title, "\n".join(cur_lines)))
    # If no chapters found, treat whole doc as one
    if not chapters:
        chapters = [("(全文)", md_text)]
    return chapters


def split_chunks(text, max_chars=MAX_CHARS):
    """Split a chapter text into chunks <= max_chars, cutting at paragraph boundaries."""
    paras = text.split("\n\n")
    chunks = []
    cur = ""
    for p in paras:
        p = p.strip()
        if not p:
            continue
        candidate = (cur + "\n\n" + p) if cur else p
        if len(candidate) <= max_chars:
            cur = candidate
        else:
            if cur:
                chunks.append(cur)
            # single paragraph too long -> hard split by max_chars
            if len(p) > max_chars:
                for i in range(0, len(p), max_chars):
                    chunks.append(p[i:i + max_chars])
                cur = ""
            else:
                cur = p
    if cur:
        chunks.append(cur)
    return chunks


def main():
    for book, vols in BOOKS.items():
        cdir = CHUNK_DIR[book]
        cdir.mkdir(parents=True, exist_ok=True)
        idx = 0
        for vol_label, docx in vols:
            if not docx.exists():
                print(f"[MISSING] {docx}", file=sys.stderr)
                continue
            tmp_md = ROOT / f"_tmp_{book}_{vol_label}.md"
            engine = convert_docx(docx, tmp_md, MEDIA_DIR)
            md_text = tmp_md.read_text(encoding="utf-8")
            print(f"[OK] {book}/{vol_label} via {engine}: {len(md_text)} chars, {docx.name}")
            chapters = split_by_chapter(md_text)
            chap_idx = 0
            for ch_title, ch_content in chapters:
                chap_idx += 1
                # book/volume/chapter banner
                banner = f"<!-- src_book={BOOK_TITLE[book]} | volume={vol_label} | chapter={ch_title} -->\n"
                full = banner + ch_content
                # reserve ~300 chars for the metadata header prepended at write time
                subchunks = split_chunks(full, MAX_CHARS - 300)
                for si, sc in enumerate(subchunks):
                    part = f"_p{si+1}" if len(subchunks) > 1 else ""
                    out_name = f"{book}_{vol_label}_ch{chap_idx:03d}{part}.md"
                    out_path = cdir / out_name
                    # prefix with char count + source
                    header = f"chars={len(sc)} | book={BOOK_TITLE[book]} | vol={vol_label} | ch={ch_title} | part={si+1}/{len(subchunks)}\n"
                    out_path.write_text(header + sc, encoding="utf-8")
                    idx += 1
            tmp_md.unlink(missing_ok=True)
        print(f"[DONE] {book}: {idx} chunks -> {cdir}")


if __name__ == "__main__":
    main()

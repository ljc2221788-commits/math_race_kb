"""
Convert 3 docx files of 大学生数学竞赛教程 (蒲和平) to Markdown with image extraction.
Since pandoc is not available, we parse .docx XML directly using lxml.
"""
import zipfile
import os
import re
import shutil
import lxml.etree as ET

BASE = r"D:\math_race_kb\mineru_out"
OUT = r"D:\math_race_kb\work_03_jiaocheng"
CHUNKS_DIR = os.path.join(OUT, "chunks")
MEDIA_DIR = os.path.join(OUT, "media")
CARDS_DIR = os.path.join(OUT, "cards")

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

files = [
    ("MinerU_docx_大学生数学竞赛教程_2121088629358043136.docx", "vol1"),
    ("MinerU_docx_大学生数学竞赛教程_2121088796211650560.docx", "vol2"),
    ("MinerU_docx_大学生数学竞赛教程_2121092379422334976.docx", "vol3"),
]

def get_ns():
    return {"w": W, "a": A, "r": R}

def para_to_text_and_images(p, ns, rels_map, media_map, image_counter):
    """
    Convert a paragraph to markdown text, handling:
    - w:t for text
    - w:drawing for images
    - w:pStyle for heading levels
    - w:math (OMML) for formulas
    Returns (markdown_text, heading_level, image_refs)
    """
    parts = []
    heading_level = 0
    image_refs = []

    # Get style
    pPr = p.find("w:pPr", ns)
    style = ""
    if pPr is not None:
        pStyle = pPr.find("w:pStyle", ns)
        if pStyle is not None:
            style = pStyle.get(f"{{{W}}}val", "")
    # Style '1' -> h1, '2' -> h2
    if style == "1":
        heading_level = 1
    elif style == "2":
        heading_level = 2

    # Iterate children of paragraph
    for child in p:
        tag = child.tag
        if tag == f"{{{W}}}t":
            text = child.text or ""
            parts.append(text)
        elif tag == f"{{{W}}}drawing":
            # Find image reference
            blips = child.findall(f".//{{{A}}}blip")
            for blip in blips:
                r_embed = blip.get(f"{{{R}}}embed", "")
                if r_embed and r_embed in rels_map:
                    target = rels_map[r_embed]
                    # Normalize path
                    img_path = target.replace("word/", "")
                    image_refs.append(img_path)
        elif tag == f"{{{W}}}r":
            # Run - can contain text or drawing
            for sub in child:
                sub_tag = sub.tag
                if sub_tag == f"{{{W}}}t":
                    parts.append(sub.text or "")
                elif sub_tag == f"{{{W}}}drawing":
                    blips = sub.findall(f".//{{{A}}}blip")
                    for blip in blips:
                        r_embed = blip.get(f"{{{R}}}embed", "")
                        if r_embed and r_embed in rels_map:
                            target = rels_map[r_embed]
                            img_path = target.replace("word/", "")
                            image_refs.append(img_path)
        elif tag == f"{{{W}}}br":
            parts.append("\n")
        elif tag == f"{{{W}}}tab":
            parts.append("\t")

    # Check for OMML math
    math_elems = p.findall(f".//{{http://schemas.openxmlformats.org/officeDocument/2006/math}}oMath")
    if math_elems:
        parts.append("[MATH]")

    text = "".join(parts).strip()
    return text, heading_level, image_refs

def get_rels_map(z):
    """Parse word/_rels/document.xml.rels to build rId -> target map."""
    try:
        rels_xml = z.read("word/_rels/document.xml.rels")
    except KeyError:
        return {}
    rels_tree = ET.fromstring(rels_xml)
    R_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
    rels_map = {}
    for rel in rels_tree.findall(f"{{{R_NS}}}Relationship"):
        rid = rel.get("Id", "")
        target = rel.get("Target", "")
        rel_type = rel.get("Type", "")
        if "image" in rel_type:
            rels_map[rid] = target
    return rels_map

def extract_media(z, media_dir, vol_prefix):
    """Extract all images from word/media/ and rename with vol prefix."""
    media_files = {}
    for name in z.namelist():
        if name.startswith("word/media/"):
            img_name = os.path.basename(name)
            out_name = f"{vol_prefix}_{img_name}"
            out_path = os.path.join(media_dir, out_name)
            with z.open(name) as src, open(out_path, "wb") as dst:
                shutil.copyfileobj(src, dst)
            media_files[img_name] = out_name
    return media_files

def docx_to_markdown(docx_path, vol_prefix, media_dir, chunks_dir):
    """Convert a docx file to markdown chunks."""
    z = zipfile.ZipFile(docx_path)
    xml = z.read("word/document.xml")
    tree = ET.fromstring(xml)
    ns = get_ns()

    rels_map = get_rels_map(z)
    media_files = extract_media(z, media_dir, vol_prefix)

    paras = tree.findall(".//w:p", ns)
    all_md = []
    current_heading = ""
    chunk_idx = 0
    current_chunk = []
    chunk_char_count = 0
    MAX_CHARS = 12000

    for p in paras:
        text, hlevel, image_refs = para_to_text_and_images(p, ns, rels_map, media_files, chunk_idx)

        # Add heading marker
        line = ""
        if hlevel > 0:
            line = "#" * hlevel + " " + text
            current_heading = text
            # Start new chunk on major heading
            if hlevel == 1 and current_chunk:
                chunk_idx += 1
                chunk_content = "\n".join(current_chunk)
                chunk_path = os.path.join(chunks_dir, f"{vol_prefix}_chunk{chunk_idx:03d}.md")
                with open(chunk_path, "w", encoding="utf-8") as f:
                    f.write(chunk_content)
                print(f"  Wrote {os.path.basename(chunk_path)} ({len(chunk_content)} chars, heading: {current_heading[:40]})")
                current_chunk = []
                chunk_char_count = 0
        else:
            line = text

        # Add image references
        if image_refs:
            for img in image_refs:
                # Map original name to extracted name
                orig_name = os.path.basename(img)
                if orig_name in media_files:
                    line += f" ![image](media/{media_files[orig_name]})"

        if line:
            current_chunk.append(line)
            chunk_char_count += len(line) + 1

            # Split chunk if too large
            if chunk_char_count > MAX_CHARS:
                chunk_idx += 1
                chunk_content = "\n".join(current_chunk)
                chunk_path = os.path.join(chunks_dir, f"{vol_prefix}_chunk{chunk_idx:03d}.md")
                with open(chunk_path, "w", encoding="utf-8") as f:
                    f.write(chunk_content)
                print(f"  Wrote {os.path.basename(chunk_path)} ({len(chunk_content)} chars, heading: {current_heading[:40]})")
                current_chunk = []
                chunk_char_count = 0

    # Write remaining
    if current_chunk:
        chunk_idx += 1
        chunk_content = "\n".join(current_chunk)
        chunk_path = os.path.join(chunks_dir, f"{vol_prefix}_chunk{chunk_idx:03d}.md")
        with open(chunk_path, "w", encoding="utf-8") as f:
            f.write(chunk_content)
        print(f"  Wrote {os.path.basename(chunk_path)} ({len(chunk_content)} chars, heading: {current_heading[:40]})")

    z.close()
    return chunk_idx

# Main
os.makedirs(CHUNKS_DIR, exist_ok=True)
os.makedirs(MEDIA_DIR, exist_ok=True)
os.makedirs(CARDS_DIR, exist_ok=True)

total_chunks = 0
for fname, vol in files:
    print(f"\nProcessing {fname} as {vol}...")
    path = os.path.join(BASE, fname)
    chunks = docx_to_markdown(path, vol, MEDIA_DIR, CHUNKS_DIR)
    total_chunks += chunks
    print(f"  => {chunks} chunks")

print(f"\nTotal: {total_chunks} chunks in {CHUNKS_DIR}")

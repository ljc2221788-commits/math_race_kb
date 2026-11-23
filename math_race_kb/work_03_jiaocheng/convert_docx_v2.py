"""
Improved docx to markdown converter with OMML math formula extraction.
Handles Office Math Markup Language (w:math) in Word docx files.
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

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

def get_ns():
    return {"w": W, "m": M, "a": A, "r": R}

def omml_to_latex(math_elem, ns):
    """
    Convert an OMML math element to a simplified LaTeX-like string.
    This is a heuristic converter - it handles common structures.
    """
    result_parts = []
    
    def walk(elem):
        tag = elem.tag
        text_parts = []
        
        if tag == f"{{{M}}}t":
            # Math text node
            text_parts.append(elem.text or "")
        elif tag == f"{{{M}}}r":
            # Math run - contains m:t
            for child in elem:
                if child.tag == f"{{{M}}}t":
                    text_parts.append(child.text or "")
                elif child.tag == f"{{{M}}}sSub":
                    # subscript
                    base = walk(child.find(f"{{{M}}}e"))
                    sub = walk(child.find(f"{{{M}}}sub"))
                    text_parts.append(f"{base}_{{{sub}}}")
                elif child.tag == f"{{{M}}}sSup":
                    # superscript
                    base = walk(child.find(f"{{{M}}}e"))
                    sup = walk(child.find(f"{{{M}}}sup"))
                    text_parts.append(f"{base}^{{{sup}}}")
                elif child.tag == f"{{{M}}}sSubSup":
                    base = walk(child.find(f"{{{M}}}e"))
                    sub = walk(child.find(f"{{{M}}}sub"))
                    sup = walk(child.find(f"{{{M}}}sup"))
                    text_parts.append(f"{base}_{{{sub}}}^{{{sup}}}")
                elif child.tag == f"{{{M}}}f":
                    # fraction
                    num = walk(child.find(f"{{{M}}}num"))
                    den = walk(child.find(f"{{{M}}}den"))
                    text_parts.append(f"\\frac{{{num}}}{{{den}}}")
                elif child.tag == f"{{{M}}}rad":
                    # radical
                    deg = child.find(f"{{{M}}}deg")
                    e = child.find(f"{{{M}}}e")
                    base = walk(e)
                    if deg is not None:
                        deg_text = walk(deg)
                        text_parts.append(f"\\sqrt[{deg_text}]{{{base}}}")
                    else:
                        text_parts.append(f"\\sqrt{{{base}}}")
                elif child.tag == f"{{{M}}}nary":
                    # n-ary operator (sum, integral)
                    chr_elem = child.find(f"{{{M}}}naryPr/{{{M}}}chr")
                    char = chr_elem.get("val", "∫") if chr_elem is not None else "∫"
                    if char == "∑":
                        char = "\\sum"
                    elif char == "∏":
                        char = "\\prod"
                    sub = walk(child.find(f"{{{M}}}sub"))
                    sup = walk(child.find(f"{{{M}}}sup"))
                    e = walk(child.find(f"{{{M}}}e"))
                    result = f"{char}_{{{sub}}}^{{{sup}}}"
                    if e:
                        result += f" {{{e}}}"
                    text_parts.append(result)
                elif tag == f"{{{M}}}d":
                    # matrix/parenthesis
                    for child_elem in elem:
                        if child_elem.tag == f"{{{M}}}e":
                            text_parts.append(walk(child_elem))
        elif tag == f"{{{M}}}sSub":
            base = walk(elem.find(f"{{{M}}}e"))
            sub = walk(elem.find(f"{{{M}}}sub"))
            text_parts.append(f"{base}_{sub}")
        elif tag == f"{{{M}}}sSup":
            base = walk(elem.find(f"{{{M}}}e"))
            sup = walk(elem.find(f"{{{M}}}sup"))
            text_parts.append(f"{base}^{sup}")
        elif tag == f"{{{M}}}f":
            num = walk(elem.find(f"{{{M}}}num"))
            den = walk(elem.find(f"{{{M}}}den"))
            text_parts.append(f"\\frac{{{num}}}{{{den}}}")
        elif tag == f"{{{M}}}rad":
            e = walk(elem.find(f"{{{M}}}e"))
            text_parts.append(f"\\sqrt{{{e}}}")
        elif tag == f"{{{M}}}nary":
            chr_elem = elem.find(f"{{{M}}}naryPr/{{{M}}}chr")
            char = chr_elem.get("val", "∫") if chr_elem is not None else "\\int"
            if char in ["∑", "\u2211"]:
                char = "\\sum"
            elif char in ["∏", "\u220F"]:
                char = "\\prod"
            elif char in ["∫", "\u222B"]:
                char = "\\int"
            elif char in ["∮", "\u222E"]:
                char = "\\oint"
            sub = walk(elem.find(f"{{{M}}}sub"))
            sup = walk(elem.find(f"{{{M}}}sup"))
            e = walk(elem.find(f"{{{M}}}e"))
            result = char
            if sub:
                result += f"_{{{sub}}}"
            if sup:
                result += f"^{{{sup}}}"
            if e:
                result += f" {{{e}}}"
            text_parts.append(result)
        elif tag == f"{{{M}}}d":
            # Delimiter (parenthesis, etc.)
            for child_elem in elem:
                if child_elem.tag == f"{{{M}}}e":
                    text_parts.append(walk(child_elem))
        
        for child in elem:
            if child.tag not in [f"{{{M}}}t", f"{{{M}}}r", f"{{{M}}}sSub", f"{{{M}}}sSup",
                                  f"{{{M}}}sSubSup", f"{{{M}}}f", f"{{{M}}}rad", f"{{{M}}}nary", f"{{{M}}}d"]:
                sub_text = walk(child)
                if sub_text:
                    text_parts.append(sub_text)
        
        return "".join(text_parts)
    
    latex = walk(math_elem)
    return latex

def extract_math_from_paragraph(p, ns):
    """Extract all math elements from a paragraph and convert to LaTeX-like strings."""
    math_elements = p.findall(f".//{{{M}}}oMath")
    if not math_elements:
        return []
    
    results = []
    for me in math_elements:
        latex = omml_to_latex(me, ns)
        results.append(f"${latex}$")
    return results

def para_to_markdown(p, ns, rels_map, media_files):
    """
    Convert a Word paragraph to markdown text.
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
    if style == "1":
        heading_level = 1
    elif style == "2":
        heading_level = 2

    # Process paragraph children in order
    for child in p:
        tag = child.tag
        
        if tag == f"{{{W}}}pPr":
            continue
            
        if tag == f"{{{W}}}r":
            # Run element - contains text or drawings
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
                elif sub_tag == f"{{{W}}}br":
                    parts.append(" ")
                elif sub_tag == f"{{{W}}}tab":
                    parts.append("\t")
                    
        elif tag == f"{{{M}}}oMath":
            # Direct OMML math element in paragraph
            latex = omml_to_latex(child, ns)
            parts.append(f"${latex}$")
            
        elif tag == f"{{{M}}}oMathPara":
            # OMML math paragraph (display math)
            for om in child.findall(f"{{{M}}}oMath"):
                latex = omml_to_latex(om, ns)
                parts.append(f"${latex}$")
                
        elif tag == f"{{{W}}}hyperlink":
            # Hyperlink - extract text
            for t in child.findall(f".//{{{W}}}t"):
                parts.append(t.text or "")

    text = "".join(parts).strip()
    
    # If heading, prefix with #
    if heading_level > 0 and text:
        text = "#" * heading_level + " " + text
    
    return text, heading_level, image_refs

def get_rels_map(z):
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

def docx_to_markdown_chunks(docx_path, vol_prefix, media_dir, chunks_dir):
    z = zipfile.ZipFile(docx_path)
    xml = z.read("word/document.xml")
    tree = ET.fromstring(xml)
    ns = get_ns()

    rels_map = get_rels_map(z)
    media_files = extract_media(z, media_dir, vol_prefix)

    paras = tree.findall(".//w:p", ns)
    chunk_idx = 0
    current_chunk = []
    chunk_char_count = 0
    current_heading = ""
    MAX_CHARS = 12000

    for p in paras:
        text, hlevel, image_refs = para_to_markdown(p, ns, rels_map, media_files)

        if hlevel > 0:
            current_heading = text.lstrip("#").strip()
            if hlevel == 1 and current_chunk:
                chunk_idx += 1
                chunk_content = "\n".join(current_chunk)
                chunk_path = os.path.join(chunks_dir, f"{vol_prefix}_chunk{chunk_idx:03d}.md")
                with open(chunk_path, "w", encoding="utf-8") as f:
                    f.write(chunk_content)
                current_chunk = []
                chunk_char_count = 0

        line = text
        if image_refs:
            for img in image_refs:
                orig_name = os.path.basename(img)
                if orig_name in media_files:
                    line += f" ![image](media/{media_files[orig_name]})"

        if line:
            current_chunk.append(line)
            chunk_char_count += len(line) + 1

            if chunk_char_count > MAX_CHARS:
                chunk_idx += 1
                chunk_content = "\n".join(current_chunk)
                chunk_path = os.path.join(chunks_dir, f"{vol_prefix}_chunk{chunk_idx:03d}.md")
                with open(chunk_path, "w", encoding="utf-8") as f:
                    f.write(chunk_content)
                current_chunk = []
                chunk_char_count = 0

    if current_chunk:
        chunk_idx += 1
        chunk_content = "\n".join(current_chunk)
        chunk_path = os.path.join(chunks_dir, f"{vol_prefix}_chunk{chunk_idx:03d}.md")
        with open(chunk_path, "w", encoding="utf-8") as f:
            f.write(chunk_content)

    z.close()
    return chunk_idx

if __name__ == "__main__":
    # Clean up old chunks
    if os.path.exists(CHUNKS_DIR):
        shutil.rmtree(CHUNKS_DIR)
    os.makedirs(CHUNKS_DIR)
    os.makedirs(MEDIA_DIR, exist_ok=True)

    files = [
        ("MinerU_docx_大学生数学竞赛教程_2121088629358043136.docx", "vol1"),
        ("MinerU_docx_大学生数学竞赛教程_2121088796211650560.docx", "vol2"),
        ("MinerU_docx_大学生数学竞赛教程_2121092379422334976.docx", "vol3"),
    ]

    total_chunks = 0
    for fname, vol in files:
        print(f"\nProcessing {fname} as {vol}...")
        path = os.path.join(BASE, fname)
        chunks = docx_to_markdown_chunks(path, vol, MEDIA_DIR, CHUNKS_DIR)
        total_chunks += chunks
        print(f"  => {chunks} chunks")

    print(f"\nTotal: {total_chunks} chunks in {CHUNKS_DIR}")

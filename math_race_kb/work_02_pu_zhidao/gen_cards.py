# -*- coding: utf-8 -*-
"""
Stage 2: 从 chunks/*.md 生成 cards/*.md（覆写占位骨架）。
每张卡片严格包含：来源书名/章节、卷/分册、映射模块(M1-01..M8-02)、
图片/多模态、核心定理与LaTeX公式、二级结论与解题套路、典型例题一句话思路索引(书名|章节)。
"""
import re
from pathlib import Path

ROOT = Path(r"D:\math_race_kb\work_02_pu_zhidao")
CHUNK = {"puheping": ROOT / "chunks" / "puheping", "zhidao": ROOT / "chunks" / "zhidao"}
CARD = {"puheping": ROOT / "cards" / "puheping", "zhidao": ROOT / "cards" / "zhidao"}
BOOK_TITLE = {
    "puheping": "《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)",
    "zhidao": "《大学数学竞赛指导》",
}

MODULE_RULES = [
    (r"函数、极限、连续|极限|连续|间断点", "M1-01/M1-02/M1-03"),
    (r"一元函数微分学|导数与偏导数|微分中值|导数", "M2-01/M2-02/M2-03"),
    (r"一元函数积分学|定积分与重积分|不定积分|反常积分|积分不等式|积分学", "M3-01/M3-02/M3-03/M3-04"),
    (r"多元函数微分学|偏导|全微分|隐函数|条件极值|拉格朗日|梯度", "M4-02/M4-03"),
    (r"空间解析几何", "M4-01"),
    (r"多元数量值函数积分|二重积分|三重积分", "M5-01/M5-02/M5-03"),
    (r"多元向量值函数积分|曲线积分|曲面积分|格林|高斯|斯托克斯", "M6-01/M6-02"),
    (r"常微分方程", "M7-01/M7-02"),
    (r"无穷级数|数列与级数|级数与不等式|级数", "M8-01/M8-02"),
    (r"线性代数|行列式|矩阵|线性方程组|二次型|若尔当|线性空间", "线性代数(超出M1-M8)"),
    (r"概率论|数理统计|随机变量", "概率统计(超出M1-M8)"),
    (r"附录|模拟试题|竞赛试题|习题|答案", "附录/综合(超出M1-M8)"),
]


def map_module(chapter: str, md: str = ""):
    text = chapter + "\n" + md
    for pat, mod in MODULE_RULES:
        if re.search(pat, text, re.IGNORECASE):
            return mod
    return "未映射"


def first_header(md: str):
    m = re.search(r"^\s*#\s+(.+)$", md, re.M)
    return m.group(1).strip() if m else None


def parse_meta(fname: str):
    """puheping_vol1_ch002_p1 -> (book, vol, chno, part)"""
    m = re.match(r"(puheping|zhidao)_(vol\d+)_ch(\d+)(_p\d+)?\.md$", fname)
    if not m:
        return None, None, None, None
    return m.group(1), m.group(2), m.group(3), m.group(4) or "_p1"


def extract_images(md: str):
    return re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md)


def extract_display_math(md: str):
    return re.findall(r"\$\$(.*?)\$\$", md, re.S)


def extract_inline_math(md: str):
    return re.findall(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", md)


def extract_examples(md: str):
    """返回 [(例号, 标题, 一句话思路)]"""
    out = []
    for m in re.finditer(r"例\s*\d+\.?\d*", md):
        start = m.end()
        # 标题：从例号后到下一句“证明/解/句号/换行”之前
        seg = md[start:start + 220]
        end_markers = [seg.find("证明"), seg.find("解"), seg.find("。"), seg.find("."), seg.find("\n")]
        end = min([e for e in end_markers if e != -1], default=60)
        title = re.sub(r"\s+", " ", seg[:end]).strip(" 。,:：；.。")
        title = re.sub(r"^(证明|解)\s*[:：]?\s*", "", title)
        # 思路：该例块内 '证'/'解' 后取第一句
        blk = md[start:start + 900]
        tm = re.search(r"(?:证|解)\s*[:：]?\s*([^。；\n]{0,150})", blk)
        think = tm.group(1).strip() if tm else ""
        think = re.sub(r"^(证明|解|：|:)\s*", "", think)
        no = m.group(0).strip()
        out.append((no, title, think))
    return out


def route_lines(md: str):
    route = []
    for ln in md.split("\n"):
        s = ln.strip()
        if re.search(r"(注|评注|方法|套路|技巧|结论|定理|推论|性质|重点|难点)", s) and len(s) > 6:
            route.append(s)
    return route


def build_card(book, vol, chno, part, fname, chapter, module, md):
    imgs = extract_images(md)
    disp = extract_display_math(md)
    inline = extract_inline_math(md)
    examples = extract_examples(md)
    routes = route_lines(md)

    lines = []
    lines.append(f"# 卡片: {fname}")
    lines.append(f"来源书名: {BOOK_TITLE[book]}")
    lines.append(f"章节: {chapter}")
    lines.append(f"卷/分册: {vol} | 片段: {part}")
    lines.append(f"映射模块: {module}")
    lines.append("")
    lines.append("## 图片/多模态")
    if imgs:
        for i, img in enumerate(imgs, 1):
            lines.append(f"{i}. {img}  (需结合多模态看图理解后填充几何图/公式图内容)")
    else:
        lines.append("图片链接: 无")
    lines.append("")
    lines.append("## 核心定理与 LaTeX 公式")
    pool = disp if disp else inline
    if pool:
        for d in pool[:20]:
            lines.append(f"- $$\n{d.strip()}\n$$" if d.strip().startswith("\\begin") or "\n" in d else f"- ${d.strip()}$")
    else:
        lines.append("(本切片未抓取到显式公式)")
    lines.append("")
    lines.append("## 二级结论与解题套路")
    if routes:
        for r in routes[:14]:
            lines.append(f"- {r[:220]}")
    else:
        lines.append("(待提炼: 本切片未检测到显式二级结论/解题套路)")
    lines.append("")
    lines.append("## 典型例题一句话思路索引 (书名 | 章节)")
    tag = f"[{BOOK_TITLE[book]} | {chapter}]"
    if examples:
        for no, title, think in examples[:24]:
            if think:
                lines.append(f"- {no} {title} — {think} {tag}")
            else:
                lines.append(f"- {no} {title} — (思路待提炼) {tag}")
    else:
        lines.append("(本切片未检测到编号例题)")
    lines.append("")
    lines.append(f"---\n*字符数: {len(md)} | 切片: {fname}*")
    return "\n".join(lines)


def main():
    for book, cdir in CHUNK.items():
        odir = CARD[book]
        odir.mkdir(parents=True, exist_ok=True)
        # group by (vol, chno)
        groups = {}
        for f in sorted(cdir.glob("*.md")):
            b, vol, chno, part = parse_meta(f.name)
            if b != book:
                continue
            groups.setdefault((vol, chno), []).append(f)
        n = 0
        for (vol, chno), files in groups.items():
            # chapter title + module from the first part (representative of chapter)
            first_md = files[0].read_text(encoding="utf-8")
            chapter = first_header(first_md) or f"(第{chno}章)"
            module = map_module(chapter, first_md)
            for f in files:
                b, vol2, chno2, part = parse_meta(f.name)
                md = f.read_text(encoding="utf-8")
                card = build_card(book, vol2, chno2, part, f.stem, chapter, module, md)
                (odir / f"{f.stem}.md").write_text(card, encoding="utf-8")
                n += 1
        print(f"[DONE] {book}: {n} cards -> {odir}")


if __name__ == "__main__":
    main()

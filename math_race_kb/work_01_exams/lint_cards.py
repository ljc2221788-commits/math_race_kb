# -*- coding: utf-8 -*-
"""
lint_cards.py — 卡片契约硬校验（复检用）

契约（card schema v1.1）:
  # 第X届（年份）全国大学生数学竞赛初赛 · 非数学类
  > 来源：...
  > 结构：...
  ### <题号> <填空|计算|证明> · <M1-01..M8-02 | OUT-LA>
  > 题干摘要（可含 $LaTeX$）
  - **核心考点**：...
  - **关键解题技巧**：...
  - **易错点**：①... ②... ③...
  ---
  **本届小结**：...

校验项:
  1 文件名->届数可解析
  2 标题行正则 & 节点在 TAXONOMY 内
  3 题号唯一
  4 三字段各出现一次、非空、无错别字标签
  5 易错点至少 3 个带圈编号
  6 每题有题干引用块
  7 每题以 --- 分隔（末题除外）
  8 文件以 本届小结 结尾
退出码非 0 表示有 ERROR。
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(r"D:\math_race_kb\work_01_exams")
CARDS = ROOT / "exam_cards"

NODES = {}
for m in range(1, 9):
    for n in range(1, 5):
        NODES[f"M{m}-{n:02d}"] = True
VALID_NODES = set(NODES) | {"OUT-LA"}

HEAD = re.compile(r"^### (\S+) (填空|计算|证明) · (M\d-\d{2}|OUT-LA)\s*$")
F_LABELS = ["**核心考点**", "**关键解题技巧**", "**易错点**"]
F_BAD = ["**关键考点**", "**考点**", "**解题技巧**", "**易错**", "**技巧**"]


def check_card(path: Path):
    errs, warns = [], []
    txt = path.read_text(encoding="utf-8")
    lines = txt.splitlines()

    if not re.match(r"^第(\d{2})届(-决赛)?\.md$", path.name):
        errs.append(f"文件名不合规: {path.name}")

    # split into question blocks by heading
    idxs = [i for i, l in enumerate(lines) if l.startswith("### ")]
    if not idxs:
        errs.append("无题目小节")
        return errs, warns, []

    qids, rows = [], []
    for k, i in enumerate(idxs):
        block = lines[i: idxs[k + 1] if k + 1 < len(idxs) else len(lines)]
        m = HEAD.match(block[0])
        if not m:
            errs.append(f"L{i+1} 标题格式错误: {block[0]}")
            continue
        qid, typ, node = m.groups()
        qids.append(qid)
        if node not in VALID_NODES:
            errs.append(f"{qid} 非法节点 {node}")
        if not any(l.startswith(">") for l in block[1:4]):
            errs.append(f"{qid} 缺题干引用块")
        for lab in F_LABELS:
            c = sum(1 for l in block if l.startswith(f"- {lab}"))
            if c != 1:
                errs.append(f"{qid} 字段 {lab} 出现 {c} 次")
        for bad in F_BAD:
            if any(l.startswith(f"- {bad}") for l in block):
                errs.append(f"{qid} 错标字段 {bad}")
        # field non-empty
        for lab in F_LABELS:
            line = next((l for l in block if l.startswith(f"- {lab}")), "")
            if len(line.split("：", 1)[-1].strip()) < 8:
                errs.append(f"{qid} 字段 {lab} 内容过短")
        err = next((l for l in block if l.startswith("- **易错点**")), "")
        marks = len(re.findall(r"[①②③④⑤⑥]", err))
        if marks < 3:
            warns.append(f"{qid} 易错点仅 {marks} 条")
        # separator: block must end with --- unless last
        tail = [l for l in block if l.strip()]
        if k + 1 < len(idxs) and (not tail or tail[-1].strip() != "---"):
            errs.append(f"{qid} 与下一题之间缺 --- 分隔")
        rows.append({"file": path.name, "qid": qid, "type": typ, "node": node})

    dup = [q for q, c in Counter(qids).items() if c > 1]
    if dup:
        errs.append(f"题号重复: {dup}")

    if not lines or not any(l.startswith("**本届小结**") for l in lines):
        errs.append("缺 **本届小结** 结尾")
    if "> 来源：" not in txt:
        warns.append("缺 > 来源 行")
    if "> 结构：" not in txt:
        warns.append("缺 > 结构 行")
    return errs, warns, rows


def main():
    files = sorted(CARDS.glob("*.md"))
    total_err, total_warn, all_rows = 0, 0, []
    print(f"{'file':<18}{'题数':>4}  status")
    for f in files:
        errs, warns, rows = check_card(f)
        all_rows += rows
        total_err += len(errs)
        total_warn += len(warns)
        print(f"{f.name:<18}{len(rows):>4}  {'OK' if not errs and not warns else ''}")
        for e in errs:
            print(f"    ERROR {e}")
        for w in warns:
            print(f"    WARN  {w}")
    print(f"\n合计 {len(files)} 份卡片 / {len(all_rows)} 题；ERROR={total_err} WARN={total_warn}")
    print("题型:", dict(Counter(r["type"] for r in all_rows)))
    print("节点:", dict(sorted(Counter(r["node"] for r in all_rows).items())))
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main())

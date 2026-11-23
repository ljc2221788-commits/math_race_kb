# -*- coding: utf-8 -*-
"""统一入口（支持断点续传 / 全链路可复现）

用法：
    python pipeline.py extract    # 28 个 PDF -> raw_text/ + raw_images/（已存在的页图跳过）
    python pipeline.py status     # 哪些届已写卡片 / 待做
    python pipeline.py lint       # 卡片契约硬校验（schema / 节点合法性 / 字段完整性）
    python pipeline.py playbook   # playbook_src.md + exam_data.csv -> node_playbook.md
    python pipeline.py stats      # exam_cards/*.md -> exam_stats.md + exam_data.csv
    python pipeline.py all        # lint -> stats -> playbook 一条龙

说明：卡片内容由多模态模型（读 raw_images 页图 / raw_text 文本）撰写，
脚本只负责识别"尚未生成卡片"的届次并校验已产出物，从而实现断点续传。
"""
import re
import subprocess
import sys
from pathlib import Path

import pymupdf

ROOT = Path(r"D:\math_race_kb")
PDF_DIR = ROOT / "mineru_out"
BASE = Path(__file__).resolve().parent
TEXT_DIR = BASE / "raw_text"
IMG_DIR = BASE / "raw_images"
CARD_DIR = BASE / "exam_cards"
DPI = 150


def extract():
    TEXT_DIR.mkdir(exist_ok=True)
    IMG_DIR.mkdir(exist_ok=True)
    for pdf in sorted(PDF_DIR.glob("*.pdf")):
        doc = pymupdf.open(pdf)
        txt = TEXT_DIR / f"{pdf.stem}.txt"
        if not txt.exists():
            chunks = []
            for i, page in enumerate(doc):
                chunks.append(f"\n===== PAGE {i+1} =====\n" + (page.get_text("text") or ""))
            total = sum(len((page.get_text("text") or "").strip()) for page in doc)
            txt.write_text(f"# SOURCE: {pdf.name}\n# PAGES: {len(doc)}  TOTAL_TEXT_CHARS: {total}\n"
                           + "".join(chunks), encoding="utf-8")
        # 文字层对公式不可靠 -> 全页 150 DPI 渲染（已存在则跳过）
        outdir = IMG_DIR / pdf.stem
        outdir.mkdir(exist_ok=True)
        for i, page in enumerate(doc):
            png = outdir / f"p{i+1:03d}.png"
            if not png.exists():
                page.get_pixmap(dpi=DPI).save(png)
        doc.close()
    print("[extract] done")


def card_key(pdf_stem: str) -> str:
    """PDF 文件名 -> 卡片文件名（第 NN 届.md / 第16届-决赛.md）"""
    m = re.search(r"第(十[一二三四五六七八九]?|[一二三四五六七八九十]+)届", pdf_stem)
    if "决赛" in pdf_stem:
        return "第16届-决赛.md"
    if not m:
        return ""
    cn = m.group(1)
    digits = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6,
              "七": 7, "八": 8, "九": 9}
    if cn == "十":
        n = 10
    elif cn.startswith("十"):
        n = 10 + digits[cn[1]]
    else:
        n = digits[cn]
    return f"第{n:02d}届.md"


def status():
    CARD_DIR.mkdir(exist_ok=True)
    done, todo = [], []
    for pdf in sorted(PDF_DIR.glob("*.pdf")):
        key = card_key(pdf.stem)
        if not key:
            continue
        (done if (CARD_DIR / key).exists() else todo).append(key)
    print(f"[status] 已完成 {len(set(done))} 份卡片（去重），待做 {len(set(todo))} 份")
    if todo:
        print("  待做：" + "、".join(sorted(set(todo))))
    return 0


def _run(script):
    return subprocess.call([sys.executable, str(BASE / script)])


def lint():
    return _run("lint_cards.py")


def stats():
    return _run("exam_stats.py")


def playbook():
    return _run("build_playbook.py")


def all_():
    for fn in (lint, stats, playbook):
        rc = fn()
        if rc:
            print(f"[all] 中断于 {fn.__name__}，返回码 {rc}")
            return rc
    print("[all] lint / stats / playbook 全部通过")
    return 0


COMMANDS = {
    "extract": extract,
    "status": status,
    "lint": lint,
    "stats": stats,
    "playbook": playbook,
    "all": all_,
}

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd not in COMMANDS:
        print(__doc__)
        sys.exit(2)
    sys.exit(COMMANDS[cmd]() or 0)

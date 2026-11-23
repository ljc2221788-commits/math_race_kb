# -*- coding: utf-8 -*-
"""Generate cards/_OUTLINE.md: node -> cards (grouped, readable)."""
import glob
import os
import re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NODE_NAME = {
    "M1-01": "函数性质与构造", "M1-02": "极限求解", "M1-03": "连续性与间断点",
    "M2-01": "导数与高阶导数计算", "M2-02": "中值定理与不等式证明", "M2-03": "极值、凹凸性与曲率",
    "M3-01": "不定积分技巧", "M3-02": "定积分计算与对称性", "M3-03": "变限积分与反常积分", "M3-04": "积分不等式与几何应用",
    "M4-01": "空间解析几何与向量代数", "M4-02": "多元极限、偏导与全微分", "M4-03": "隐函数与条件极值",
    "M5-01": "二重积分", "M5-02": "三重积分", "M5-03": "第一型曲线与曲面积分",
    "M6-01": "第二型曲线积分与格林", "M6-02": "第二型曲面积分/高斯/斯托克斯",
    "M7-01": "一阶与可降阶方程", "M7-02": "高阶常系数/欧拉方程/应用",
    "M8-01": "常数项级数判敛", "M8-02": "幂级数与傅里叶级数",
}


def main():
    cards = []
    for p in sorted(glob.glob(os.path.join(ROOT, "cards", "*", "*.md"))):
        if os.path.basename(p).startswith("_"):
            continue
        txt = open(p, encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---\n", txt, re.S)
        fm = {}
        for line in m.group(1).split("\n"):
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip()
        cards.append(fm)

    by = defaultdict(list)
    for fm in cards:
        by[fm.get("node", "?")].append(fm)

    out = ["# 卡片总览（按二级知识点）", "", "共 %d 张卡，覆盖 chunks/jingjiang 57 片 + chunks/wujie 56 片。"
           % len(cards), ""]
    out.append("| node | 名称 | 张数 |")
    out.append("|---|---|---|")
    for k in sorted(by):
        out.append("| %s | %s | %d |" % (k, NODE_NAME.get(k, ""), len(by[k])))
    out.append("")
    for k in sorted(by):
        out.append("## %s %s（%d）" % (k, NODE_NAME.get(k, ""), len(by[k])))
        out.append("")
        for fm in sorted(by[k], key=lambda x: x["id"]):
            out.append("- `%s` %s — *%s · %s*" % (fm["id"], fm.get("title", ""), fm.get("book", "")[:8], fm.get("section", "")))
        out.append("")
    p = os.path.join(ROOT, "cards", "_OUTLINE.md")
    open(p, "w", encoding="utf-8").write("\n".join(out))
    print("wrote", p, len("\n".join(out)), "chars")


if __name__ == "__main__":
    main()

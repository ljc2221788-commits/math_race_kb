# -*- coding: utf-8 -*-
"""Audit: (1) node classification sanity by keywords, (2) near-duplicate titles."""
import glob
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RULES = [
    (r"函数方程|f\(x\+y\)=f\(x\)\+f\(y\)|柯西方程|奇偶|周期函数|有界性|单调性.*证", "M1-01"),
    (r"间断|连续.*充要|一致连续|介值定理.*连续", "M1-03"),
    (r"二重积分|换序|极坐标.*二重", "M5-01"),
    (r"三重积分|柱面坐标|球面坐标|切片法", "M5-02"),
    (r"第一型曲线|第一型曲面|对弧长|对面积.*dS", "M5-03"),
    (r"格林|第二型曲线", "M6-01"),
    (r"高斯|斯托克斯|第二型曲面", "M6-02"),
    (r"傅里叶", "M8-02"),
    (r"常数项级数|正项级数|交错级数|判敛|敛散", "M8-01"),
    (r"幂级数|和函数|收敛半径", "M8-02"),
    (r"欧拉方程|常系数|特征根|微分方程.*应用|逻辑斯蒂", "M7-02"),
    (r"一阶线性|可降阶|变量分离|齐次方程|伯努利", "M7-01"),
]


def fm_of(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", txt, re.S)
    fm = {}
    for line in m.group(1).split("\n"):
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, txt


def main():
    cards = []
    for p in sorted(glob.glob(os.path.join(ROOT, "cards", "*", "*.md"))):
        if os.path.basename(p).startswith("_"):
            continue
        fm, txt = fm_of(p)
        cards.append((fm, p, txt))

    # 1) keyword suspicion
    print("== 分类可疑（关键词指向与 node 不符，仅提示）==")
    n_sus = 0
    for fm, p, txt in cards:
        head = fm.get("title", "") + " " + fm.get("triggers", "")
        for pat, want in RULES:
            if re.search(pat, head) and fm.get("node") != want:
                # 只在明确冲突时提示
                if want[0] == fm.get("node", " ")[0]:
                    n_sus += 1
                    if n_sus <= 25:
                        print("  %-22s %-8s %-8s %s" % (fm["id"], fm["node"], want, fm["title"][:40]))
                break
    print("  共 %d 条提示（同模块内）" % n_sus)

    # 2) duplicate titles
    print("== 相似标题（可能重复，同 node 内）==")
    key = defaultdict(list)
    for fm, p, txt in cards:
        t = re.sub(r"[\s$\\{}_^（）()、，,：:~→=<>*·\-]|frac|left|right", "", fm.get("title", ""))
        key[(fm.get("node"), t[:18])].append((fm["id"], fm["title"]))
    dup = [(k, v) for k, v in key.items() if len(v) > 1]
    for k, v in sorted(dup, key=lambda x: -len(x[1]))[:20]:
        print("  %-8s x%d  %s" % (k[0], len(v), " | ".join(i for i, _ in v)))
    print("  重复组数：%d / 总卡片 %d" % (len(dup), len(cards)))

    # 3) per book counts
    bk = defaultdict(int)
    for fm, p, txt in cards:
        bk[fm.get("book", "?")[:12]] += 1
    print("== 分书统计 ==", dict(bk))


if __name__ == "__main__":
    main()

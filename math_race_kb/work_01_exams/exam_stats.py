# -*- coding: utf-8 -*-
"""Parse exam_cards/*.md -> exam_stats.md + exam_data.csv"""
import re
import csv
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(r"D:\math_race_kb\work_01_exams")
CARDS = BASE / "exam_cards"

TAXONOMY = [
    ("M1", "函数、极限与连续", [
        ("M1-01", "函数性质与构造"),
        ("M1-02", "极限求解（洛必达/泰勒/夹逼/定积分定义/Stolz）"),
        ("M1-03", "连续性与间断点"),
    ]),
    ("M2", "一元函数微分学", [
        ("M2-01", "导数与高阶导数计算（莱布尼茨/隐函数/参数方程）"),
        ("M2-02", "微分中值定理与不等式证明（构造辅助函数）"),
        ("M2-03", "极值、凹凸性与曲率"),
    ]),
    ("M3", "一元函数积分学", [
        ("M3-01", "不定积分技巧"),
        ("M3-02", "定积分计算与对称性/区间再现"),
        ("M3-03", "变限积分与反常积分敛散性"),
        ("M3-04", "积分不等式与几何应用"),
    ]),
    ("M4", "多元函数微分学（含空解）", [
        ("M4-01", "空间解析几何与向量代数"),
        ("M4-02", "多元极限、偏导与全微分"),
        ("M4-03", "隐函数求导与条件极值（拉格朗日）"),
    ]),
    ("M5", "多元数量值函数积分", [
        ("M5-01", "二重积分（换序/极坐标/对称性）"),
        ("M5-02", "三重积分（柱面/球面坐标）"),
        ("M5-03", "第一型曲线与曲面积分"),
    ]),
    ("M6", "多元向量值函数积分", [
        ("M6-01", "第二型曲线积分与格林公式"),
        ("M6-02", "第二型曲面积分、高斯公式与斯托克斯公式"),
    ]),
    ("M7", "常微分方程", [
        ("M7-01", "一阶与可降阶微分方程"),
        ("M7-02", "高阶常系数/欧拉方程与微分方程应用"),
    ]),
    ("M8", "无穷级数", [
        ("M8-01", "常数项级数敛散性判别"),
        ("M8-02", "幂级数收敛域、求和与傅里叶级数"),
    ]),
]
NODE_ORDER = [c for _, _, ns in TAXONOMY for c, _ in ns]
NODE_NAME = {c: n for _, _, ns in TAXONOMY for c, n in ns}
MOD_OF = {c: m for m, _, ns in TAXONOMY for c, _ in ns}

HEAD = re.compile(r"^###\s+(\S+)\s+(填空|计算|证明)\s*·\s*(\S+)\s*$")
FIELD = re.compile(r"^-\s+\*\*(核心考点|关键解题技巧|易错点)\*\*[：:]\s*(.*)$")
SESS = re.compile(r"^#\s+第(.+?)届")


def clean(s):
    return re.sub(r"\s+", " ", s).strip()


def parse():
    rows = []
    for path in sorted(CARDS.glob("*.md")):
        session = path.stem
        lines = path.read_text(encoding="utf-8").splitlines()
        cur = None
        skips = 0
        for ln in lines:
            m = HEAD.match(ln.strip())
            if m:
                if cur:
                    rows.append(cur)
                cur = {"file": session, "qid": m.group(1), "type": m.group(2),
                       "node": m.group(3), "core": "", "tech": "", "err": ""}
                continue
            f = FIELD.match(ln.strip())
            if f and cur:
                key = {"核心考点": "core", "关键解题技巧": "tech", "易错点": "err"}[f.group(1)]
                cur[key] = clean(f.group(2))
        if cur:
            rows.append(cur)
        # footprint check: any line starting with '### ' that failed to parse
        skips = sum(1 for ln in lines if ln.startswith("### ") and not HEAD.match(ln.strip()))
        if skips:
            print(f"[WARN] {path.name}: {skips} heading(s) unparsed")
    return rows


def order_key(session):
    if "决赛" in session:
        n = re.search(r"(\d+)", session)
        return (int(n.group(1)) if n else 0, 1)
    n = re.search(r"(\d+)", session)
    return (int(n.group(1)) if n else 0, 0)


def main():
    rows = parse()
    for r in rows:
        r["off"] = 0 if r["node"] in NODE_NAME else 1

    sessions = sorted({r["file"] for r in rows}, key=order_key)
    counts = defaultdict(Counter)
    for r in rows:
        counts[r["node"]][r["type"]] += 1
    node_total = Counter(r["node"] for r in rows)

    out = []
    A = out.append
    total = len(rows)
    A("# 全国大学生数学竞赛（非数学类）初赛/决赛 · 考点统计")
    A("")
    A(f"> 数据来源：`exam_cards/` 共 **{len(sessions)}** 份卡片（第 01–17 届初赛 + 第 16 届决赛），"
      f"合计 **{total}** 道题。")
    A("> 节点体系：`TAXONOMY.md` 的 M1-01–M8-02（共 22 个节点，单选主节点）。")
    A("> 题型口径：填空 / 计算 / 证明（部分解答题含多小问时按主问归型）。")
    A("")
    A("## 一、总体概览")
    A("")
    A("| 指标 | 数值 |")
    A("| --- | --- |")
    tc = Counter(r["type"] for r in rows)
    A(f"| 题目总数 | {total} |")
    A(f"| 填空题 | {tc['填空']}（{tc['填空']/total:.1%}） |")
    A(f"| 计算题 | {tc['计算']}（{tc['计算']/total:.1%}） |")
    A(f"| 证明题 | {tc['证明']}（{tc['证明']/total:.1%}） |")
    A(f"| 覆盖节点数 | {len([n for n in NODE_ORDER if node_total[n]])} / {len(NODE_ORDER)} |")
    off = [r for r in rows if r["off"]]
    off_txt = "、".join(f"{r['file']} {r['qid']}" for r in off) or "无"
    A(f"| 大纲外题目 | {len(off)}（{off_txt}） |")
    A("")
    A("## 二、各届题量结构")
    A("")
    A("| 届次 | 总题数 | 填空 | 计算 | 证明 | 覆盖节点 |")
    A("| --- | --- | --- | --- | --- | --- |")
    for s in sessions:
        rs = [r for r in rows if r["file"] == s]
        c = Counter(r["type"] for r in rs)
        label = s.replace("第", "").replace("届", " 届")
        A(f"| {label} | {len(rs)} | {c['填空']} | {c['计算']} | {c['证明']} | "
          f"{len({r['node'] for r in rs})} |")
    A(f"| **合计** | **{total}** | **{tc['填空']}** | **{tc['计算']}** | **{tc['证明']}** | - |")
    A("")

    A("## 三、节点考频排行（M1-01 → M8-02）")
    A("")
    A("| 排名 | 节点 | 考点 | 所属模块 | 考频 | 占比 | 填空 | 计算 | 证明 | 出现届次 |")
    A("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    ranked = sorted([n for n in NODE_ORDER if node_total[n]],
                    key=lambda n: (-node_total[n], NODE_ORDER.index(n)))
    for i, n in enumerate(ranked, 1):
        c = counts[n]
        ss = [r["file"] for r in rows if r["node"] == n]
        uniq = sorted({x.replace("第", "").replace("届", "") for x in ss}, key=lambda x: (int(re.match(r"\d+", x).group()), "决" in x))
        A(f"| {i} | {n} | {NODE_NAME[n]} | {MOD_OF[n]} | {node_total[n]} | "
          f"{node_total[n]/total:.1%} | {c['填空']} | {c['计算']} | {c['证明']} | {', '.join(uniq)} |")
    A("")
    zero = [n for n in NODE_ORDER if not node_total[n]]
    A(f"**未考节点（{len(zero)} 个）**：" + ("、".join(f"{n} {NODE_NAME[n]}" for n in zero) if zero else "无"))
    A("")

    A("## 四、模块级分布")
    A("")
    A("| 模块 | 模块名 | 题数 | 占比 | 节点明细（题数） |")
    A("| --- | --- | --- | --- | --- |")
    for m, name, ns in TAXONOMY:
        sub = [(c, node_total[c]) for c, _ in ns]
        tot = sum(v for _, v in sub)
        detail = " · ".join(f"{c}({v})" for c, v in sub)
        A(f"| {m} | {name} | {tot} | {tot/total:.1%} | {detail} |")
    A("")

    A("## 五、题型 × 节点分布")
    A("")
    A("| 节点 | 填空 | 计算 | 证明 | 合计 |")
    A("| --- | --- | --- | --- | --- |")
    for n in ranked:
        c = counts[n]
        A(f"| {n} {NODE_NAME[n]} | {c['填空']} | {c['计算']} | {c['证明']} | {node_total[n]} |")
    A("")

    A("## 六、节点 × 届次 交叉矩阵（行=节点，列=届次，数值=题数）")
    A("")
    short = {s: s.replace("第", "").replace("届", "") for s in sessions}
    A("| 节点 | " + " | ".join(short[s] for s in sessions) + " | 合计 |")
    A("| --- | " + " | ".join("---" for _ in sessions) + " | --- |")
    for n in NODE_ORDER:
        cells = []
        for s in sessions:
            v = sum(1 for r in rows if r["file"] == s and r["node"] == n)
            cells.append("·" if v == 0 else str(v))
        A(f"| {n} | " + " | ".join(cells) + f" | {node_total[n]} |")
    A("| **合计** | " + " | ".join(str(sum(1 for r in rows if r['file'] == s)) for s in sessions)
      + f" | **{total}** |")
    A("")

    A("## 七、图像与解读")
    A("")
    A("### 7.1 高频节点 Top 10（条形图）")
    A("")
    A("```")
    top = ranked[:10]
    mx = max(node_total[n] for n in top)
    for n in top:
        bar = "█" * node_total[n]
        A(f"{n} {NODE_NAME[n][:18]:<20} {bar} {node_total[n]}")
    A("```")
    A("")
    A("### 7.2 模块考频")
    A("")
    A("```")
    mods = []
    for m, name, ns in TAXONOMY:
        mods.append((m, name, sum(node_total[c] for c, _ in ns)))
    mmx = max(v for _, _, v in mods)
    for m, name, v in mods:
        A(f"{m} {name[:14]:<16} {'█'*v} {v}")
    A("```")
    A("")

    A("## 八、与官方大纲的覆盖对照")
    A("")
    A("> 大纲依据：全国大学生数学竞赛命题组《全国大学生数学竞赛参赛指南》所载考试内容（初赛仅高等数学；决赛高等数学约 80%、线性代数约 20%）。"
      "详见 `sources.md`。")
    A("")
    A("| 大纲章 | 大纲内容 | 对应节点 | 真题数 | 占总题数 |")
    A("| --- | --- | --- | --- | --- |")
    SYL = [
        ("1", "函数、极限、连续", ["M1-01", "M1-02", "M1-03"]),
        ("2", "一元函数微分学", ["M2-01", "M2-02", "M2-03"]),
        ("3", "一元函数积分学", ["M3-01", "M3-02", "M3-03", "M3-04"]),
        ("4", "常微分方程", ["M7-01", "M7-02"]),
        ("5", "向量代数与空间解析几何", ["M4-01"]),
        ("6", "多元函数微分学", ["M4-02", "M4-03"]),
        ("7", "多元函数积分学", ["M5-01", "M5-02", "M5-03", "M6-01", "M6-02"]),
        ("8", "无穷级数", ["M8-01", "M8-02"]),
        ("附", "线性代数（仅决赛）", []),
    ]
    for ch, title, ns in SYL:
        v = sum(node_total[n] for n in ns)
        detail = " · ".join(f"{n}({node_total[n]})" for n in ns) if ns else "OUT-LA(1)"
        A(f"| {ch} | {title} | {detail} | {v} | {v/total:.1%} |")
    A(f"| **合计** | 高等数学 8 章（另：线性代数 {len(off)} 题） | 22 个节点 | **{total - len(off)}** | {(total-len(off))/total:.1%} |")
    A("")
    A("**对照结论**：`TAXONOMY.md` 的 22 个节点可完整覆盖大纲高等数学 8 章，无遗漏、无重复映射；"
      "唯一缺口是**线性代数**（决赛 20%），当前以 `OUT-LA` 单题标记，未纳入 M 统计。"
      "若后续扩充决赛真题，建议增设 `LA-01 行列式与矩阵 / LA-02 向量与方程组 / LA-03 特征值与二次型` 三条附录节点，与 M 体系并行统计。")
    A("")

    A("## 九、命题演化（时间轴）")
    A("")
    A("| 届次 | 题数 | 填空占比 | 计算占比 | 证明占比 | 当届第一考点 |")
    A("| --- | --- | --- | --- | --- | --- |")
    for s in sessions:
        rs = [r for r in rows if r["file"] == s]
        c = Counter(r["type"] for r in rs)
        dom = Counter(r["node"] for r in rs).most_common(1)[0]
        label = s.replace("第", "").replace("届", " 届")
        A(f"| {label} | {len(rs)} | {c['填空']/len(rs):.0%} | {c['计算']/len(rs):.0%} | "
          f"{c['证明']/len(rs):.0%} | {dom[0]} ×{dom[1]} |")
    A("")
    eras = [("第 01–08 届（2009–2016）", 1, 8), ("第 09–16 届（2017–2024）", 9, 16), ("第 17 届（2025）", 17, 17)]
    A("**三段式演化**：")
    for name, a, b in eras:
        rs = [r for r in rows if "决" not in r["file"]
              and a <= int(re.match(r"\d+", r["file"].replace("第", "")).group()) <= b]
        c = Counter(r["type"] for r in rs)
        n = len(rs)
        A(f"- {name}：{n} 题，填空 {c['填空']/n:.0%} / 计算 {c['计算']/n:.0%} / 证明 {c['证明']/n:.0%}；"
          f"第一考点 {Counter(r['node'] for r in rs).most_common(1)[0][0]}。")
    A("")
    A("**结构事实**：① 2019 年（第 11 届）起填空固定 5 题 × 6 分，解答题分值向 14 分集中；"
      "② 2023 年（第 15 届）起非数学类分 A/B 卷，A 卷难度上移，抽象函数与对称性题显著增多；"
      "③ 第 16 届决赛首次出现线性代数（20% 权重），标志决赛考核面扩张；"
      "④ 第 17 届（2025）无一道格林/高斯公式题，但三题依赖对称性，命题从“套公式”转向“结构识别”。")
    A("")

    A("## 十、命题规律结论")
    A("")
    A("1. **绝对主力模块**：")
    for m, name, v in sorted([(m, name, sum(node_total[c] for c, _ in ns)) for m, name, ns in TAXONOMY],
                             key=lambda x: -x[2])[:4]:
        A(f"   - {m} {name}：{v} 题（{v/total:.1%}）")
    A("2. **题型结构**：填空题稳定占约 30% 分值（6 分/题 × 5 题），解答题以计算为主、证明为辅；"
      "证明题集中在 M2-02（中值定理）、M3-04（积分不等式）、M8-01（级数）三大块。")
    A("3. **高频技巧复用**：对称性（M5-01/M5-03/M3-02）、挖洞与补面（M6-01/M6-02）、"
      "变限积分求导与积分方程（M3-03）、泰勒定阶（M1-02）、$\\frac{f}{g}$ 单调性辅助函数（M2-02）。")
    A("4. **备考优先级建议**：M1-02 > M3-02/M3-03 > M6-01/M6-02 > M5-01/M5-02 > M2-02 > M8-01。")
    A("")

    (BASE / "exam_stats.md").write_text("\n".join(out), encoding="utf-8")

    with (BASE / "exam_data.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["file", "qid", "type", "node", "core", "tech", "err"])
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in w.fieldnames})

    print(f"cards={len(sessions)} questions={total} nodes_covered={len(ranked)}")
    print("types:", dict(tc))
    print("top:", [(n, node_total[n]) for n in ranked[:8]])
    print("zero:", zero)
    bad = [(r["file"], r["qid"], k) for r in rows for k in ("core", "tech", "err") if not r[k]]
    print(f"missing_field={len(bad)}", bad[:5])


if __name__ == "__main__":
    main()


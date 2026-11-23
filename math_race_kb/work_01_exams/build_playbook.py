# -*- coding: utf-8 -*-
"""
build_playbook.py — 组装 node_playbook.md

内容来自 playbook_src.md（人工蒸馏，纯文本、无转义问题）；
真题索引与题数由 exam_data.csv 自动生成（不会与卡片漂移）。
"""
import csv
import io
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(r"D:\math_race_kb\work_01_exams")
SRC = BASE / "playbook_src.md"
CSV = BASE / "exam_data.csv"

MODULES = [
    ("M1", "函数、极限与连续", "得分地基：极限是唯一每届必考节点，先保 M1-02。"),
    ("M2", "一元函数微分学", "证明题主战场：中值定理 + 构造辅助函数决定 12 分档。"),
    ("M3", "一元函数积分学", "题量最大、技巧最杂：变限积分与积分不等式是分水岭。"),
    ("M4", "多元微分（含空解）", "填空常客：算得快比想得深更重要，符号不能错。"),
    ("M5", "多元数量值积分", "计算主力：画域 / 选坐标 / 用对称，三步定生死。"),
    ("M6", "多元向量值积分", "套路最固定：格林 / 高斯 + 挖洞补面，几乎无变体。"),
    ("M7", "常微分方程", "低频高分：识别类型 + 代换，弃之可惜。"),
    ("M8", "无穷级数", "两级分化：判敛靠放缩，求和靠逐项积分。"),
]
FIELDS = [("定位", "定位"), ("识别信号", "识别信号"),
          ("三步解法链", "三步解法链"), ("必背", "必背"), ("陷阱", "高频陷阱")]


def load_src():
    """-> {node: [(label, text), ...]} 保持源文件顺序"""
    data, cur = {}, None
    for ln in SRC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##\s+(M\d-\d{2})\s*$", ln.strip())
        if m:
            cur = m.group(1)
            data[cur] = []
            continue
        if cur is None or not ln.strip() or ln.startswith("#"):
            continue
        for key, _ in FIELDS:
            if ln.startswith(key + "："):
                data[cur].append((key, ln[len(key) + 1:].strip()))
                break
    return data


def main():
    src = load_src()
    rows = list(csv.DictReader(io.open(CSV, encoding="utf-8-sig")))
    by_node = defaultdict(list)
    for r in rows:
        by_node[r["node"]].append(r)
    total = len(rows)

    out = []
    A = out.append
    A("# 非数学类竞赛 · 22 节点作战手册")
    A("")
    A(f"> 由 `exam_cards/` 的 {total} 道真题卡片蒸馏；索引与题数由 `exam_data.csv` 自动生成。")
    A("> 用法：模块优先级 → 定位节点 → 背「三步链」→ 按真题索引刷原题 → 只记自己的陷阱。")
    A("> 配套：`exam_stats.md`（数据）、`REVIEW.md`（复检）、`sources.md`（大纲依据）。")
    A("")
    A("## 零、模块优先级")
    A("")
    A("| 模块 | 名称 | 题数 | 占比 | 一句话策略 |")
    A("| --- | --- | --- | --- | --- |")
    for m, name, tip in MODULES:
        cnt = sum(1 for r in rows if r["node"].startswith(m + "-"))
        A(f"| {m} | {name} | {cnt} | {cnt / total:.1%} | {tip} |")
    A("")
    A("**三档投入**：① 保底档 M1-02 / M3-02 / M3-03 / M5-01 / M5-02（必拿分）；"
      "② 拉分档 M2-02 / M3-04 / M8-01（12 分证明题）；"
      "③ 补漏档 M4-03 / M7-01 / M7-02（低频但套路固定）。")
    A("")
    A("## 一、节点手册（M1-01 → M8-02）")
    A("")
    for m, mname, _ in MODULES:
        A(f"### {m} {mname}")
        A("")
        for node in [k for k in src if k.startswith(m + "-")]:
            rs = by_node.get(node, [])
            c = Counter(r["type"] for r in rs)
            head = f"#### {node} ｜ {len(rs)} 题"
            A(head + ("" if rs else "（17 届零直接考频）"))
            A("")
            for key, text in src[node]:
                label = dict(FIELDS)[key]
                if key == "陷阱":
                    text = text.replace("陷阱：", "")
                A(f"- **{label}**：{text}")
            if rs:
                idx = defaultdict(list)
                for r in rs:
                    key2 = r["file"].replace("第", "").replace("届", "")
                    idx[key2].append(r["qid"])
                txt = "；".join(f"{k}: {' '.join(v)}" for k, v in idx.items())
                A(f"- **真题索引**（{c['填空']}填 / {c['计算']}算 / {c['证明']}证）：{txt}")
            else:
                A("- **真题索引**：无（仅大纲中出现，属低频盲区）")
            A("")

    A("## 二、跨节点元技巧（阅卷人视角的加分点）")
    A("")
    A("1. **先定阶再动笔**：任何极限/估计题，先判断答案是几阶，再决定展开几项。")
    A("2. **对称性三连问**：区域对称？轮换对称？被积函数奇偶？—— 能砍掉一半计算量。")
    A("3. **闭曲面先补面，闭曲线先挖洞**：方向比计算更容易丢分。")
    A("4. **证明题先写「要证 ⇔ 只需证」**：把结论变形到能套定理的形状，再宣告用哪个定理。")
    A("5. **反常积分/级数先分档**：绝对收敛、条件收敛、发散，判据不同。")
    A("6. **30 秒验算**：ODE 代回、积分求导、几何点代入。")
    A("")
    A("## 三、按题位的应试节奏")
    A("")
    A("| 题位 | 分值 | 目标用时 | 策略 |")
    A("| --- | --- | --- | --- |")
    A("| 填空 1–5 | 5×6 | 30 min | 允许猜+验，不容许空；M1-02 常在首题 |")
    A("| 解答前 3 题 | 10–14 | 45 min | 计算题写全步骤，跳步=丢分 |")
    A("| 解答后 2–3 题 | 12–14 | 45 min | 证明题写清定理条件与辅助函数构造动机 |")
    A("")
    A("> 命题事实：初赛恒为「5 填空 + 5~6 解答」；决赛为「5 填空 + 6 解答（含 1 道线代）」——见 `sources.md`。")
    A("")

    miss = [n for n in src if not any(True for _ in src[n])]
    (BASE / "node_playbook.md").write_text("\n".join(out), encoding="utf-8")
    print(f"node_playbook.md written: nodes={len(src)} questions={total} empty={miss}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将 work_01 ~ work_04 中的零散卡片 Markdown 批量转换为：
1. readable_notes_md/  : 按模块 (M1~M8) 与历年真题合并的标准 Markdown 笔记（适合 Typora/Obsidian/VSCode 编辑）
2. readable_notes_html/: 可直接在浏览器双击打开的精排版 HTML 笔记（支持目录导航、搜索、KaTeX 公式渲染、打印导出 PDF）

用法：
  python convert_cards_to_notes.py --root D:\math_race_kb
  （默认使用脚本所在目录或当前目录作为 root）
"""

import os
import re
import json
import html
import argparse
from pathlib import Path

MODULES = [
    ("M0", "真题总览与综合策略"),
    ("M1", "函数、极限与连续"),
    ("M2", "一元函数微分学"),
    ("M3", "一元函数积分学"),
    ("M4", "多元函数微分学（含空解）"),
    ("M5", "多元数量值函数积分"),
    ("M6", "多元向量值函数积分"),
    ("M7", "常微分方程"),
    ("M8", "无穷级数"),
]


def parse_frontmatter(text: str):
    """提取 YAML frontmatter 并返回 (meta_dict, body_text)"""
    meta = {}
    body = text.lstrip("\ufeff")
    if body.startswith("---\n") or body.startswith("---\r\n"):
        m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", body, flags=re.S)
        if m:
            raw_yaml, rest = m.group(1), m.group(2)
            for line in raw_yaml.splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"').strip("'")
            return meta, rest.strip()
    return meta, body.strip()


def detect_module(meta: dict, body: str, filename: str) -> str:
    """识别卡片所属模块 M1~M8 或 M0"""
    for key in ("module", "node", "tags"):
        val = meta.get(key, "")
        m = re.search(r"\b(M[1-8])\b", val)
        if m:
            return m.group(1)
    m = re.search(r"映射模块[:：]\s*(M[1-8])", body)
    if m:
        return m.group(1)
    m = re.search(r"\b(M[1-8])-\d{2}\b", body)
    if m:
        return m.group(1)
    m = re.search(r"^(M[1-8])-", filename)
    if m:
        return m.group(1)
    return "M0"


def format_card_md(rel_path: str, source_group: str, raw_text: str):
    """将单张卡片标准化为可读 Markdown"""
    meta, body = parse_frontmatter(raw_text)
    if not body or len(body) < 30:
        return None, "M0"

    # 跳过纯前言/无公式的空壳切片
    if "(本切片未抓取到显式公式)" in body and len(body) < 350:
        return None, "M0"

    mod = detect_module(meta, body, Path(rel_path).name)
    title = meta.get("title") or ""
    if not title:
        h_match = re.search(r"^#\s+(.+)$", body, flags=re.M)
        title = h_match.group(1).strip() if h_match else Path(rel_path).stem

    # 去掉正文开头的重复一级标题，统一升/降级为二级标题
    body_clean = re.sub(r"^#\s+.+\r?\n+", "", body, count=1).strip()
    # 把正文中原本的 ## 降为 ###，### 降为 ####，避免和合集的一级/二级目录冲突
    body_clean = re.sub(r"^(#{2,4})\s+", lambda m: "#" + m.group(1) + " ", body_clean, flags=re.M)

    source_info = meta.get("source") or meta.get("book") or source_group
    chapter_info = meta.get("chapter") or meta.get("section") or ""
    node_info = meta.get("node") or meta.get("tags") or mod

    info_parts = [f"**来源**：{source_info}"]
    if chapter_info:
        info_parts.append(f"**章节**：{chapter_info}")
    info_parts.append(f"**归属**：`{node_info}`")
    info_parts.append(f"**原文件**：`{rel_path}`")

    md_block = f"## {title}\n\n> {' ｜ '.join(info_parts)}\n\n{body_clean}\n"
    return {
        "title": title,
        "module": mod,
        "source_group": source_group,
        "info": " ｜ ".join(info_parts),
        "body": body_clean,
        "md": md_block,
    }, mod


def collect_cards(root: Path):
    """收集 4 个工作目录中的所有卡片"""
    sources = [
        ("历年真题精析", root / "work_01_exams" / "exam_cards"),
        ("蒲和平 & 竞赛指导", root / "work_02_pu_zhidao" / "cards"),
        ("大学生数学竞赛教程", root / "work_03_jiaocheng" / "cards"),
        ("习题精讲 & 吴洁版", root / "work_04_wujie_jingjiang" / "cards"),
    ]
    exam_cards = []
    module_buckets = {m[0]: [] for m in MODULES}
    stats = {}

    for label, folder in sources:
        if not folder.exists():
            stats[label] = 0
            continue
        files = sorted(folder.rglob("*.md"))
        count = 0
        for f in files:
            if f.name.upper() in ("INDEX.MD", "README.MD"):
                continue
            rel = str(f.relative_to(root)).replace("\\", "/")
            raw = f.read_text(encoding="utf-8", errors="ignore")
            card, mod = format_card_md(rel, label, raw)
            if not card:
                continue
            count += 1
            if label == "历年真题精析":
                exam_cards.append(card)
            else:
                module_buckets.setdefault(mod, []).append(card)
        stats[label] = count

    return exam_cards, module_buckets, stats


def build_html_page(page_title: str, subtitle: str, cards: list, nav_links: list, active_href: str) -> str:
    """生成带侧边栏目录、搜索与 KaTeX 渲染的独立 HTML 页面"""
    cards_json = json.dumps(
        [{"id": f"card-{i}", "title": c["title"], "info": c["info"], "body": c["body"]} for i, c in enumerate(cards)],
        ensure_ascii=False,
    ).replace("</script>", "<\\/script>")

    nav_html = "\n".join(
        f'<a class="nav-item {"active" if href == active_href else ""}" href="{href}">{html.escape(label)} <span class="badge">{cnt}</span></a>'
        for href, label, cnt in nav_links
    )

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(page_title)} - 数学竞赛可读笔记</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <style>
    :root {{
      --bg: #f8fafc; --panel: #ffffff; --border: #e2e8f0;
      --text: #1e293b; --muted: #64748b; --accent: #2563eb; --accent-bg: #eff6ff;
    }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif; background: var(--bg); color: var(--text); display: flex; height: 100vh; overflow: hidden; }}
    aside {{ width: 290px; background: var(--panel); border-right: 1px solid var(--border); display: flex; flex-direction: column; flex-shrink: 0; }}
    .aside-header {{ padding: 18px 16px; border-bottom: 1px solid var(--border); }}
    .aside-header h1 {{ font-size: 15px; margin: 0 0 6px; color: var(--accent); }}
    .aside-header p {{ font-size: 12px; color: var(--muted); margin: 0; }}
    .nav-list {{ padding: 10px; overflow-y: auto; flex: 1; }}
    .nav-item {{ display: flex; justify-content: space-between; align-items: center; padding: 9px 12px; margin-bottom: 4px; border-radius: 8px; text-decoration: none; color: var(--text); font-size: 13px; }}
    .nav-item:hover {{ background: #f1f5f9; }}
    .nav-item.active {{ background: var(--accent-bg); color: var(--accent); font-weight: 600; }}
    .badge {{ background: #e2e8f0; color: #475569; border-radius: 999px; padding: 1px 8px; font-size: 11px; }}
    .nav-item.active .badge {{ background: var(--accent); color: #fff; }}
    main {{ flex: 1; overflow-y: auto; padding: 24px 36px; }}
    .toolbar {{ display: flex; gap: 12px; align-items: center; margin-bottom: 20px; position: sticky; top: 0; background: var(--bg); padding: 10px 0; z-index: 10; border-bottom: 1px solid var(--border); }}
    .search-box {{ flex: 1; padding: 9px 14px; border: 1px solid var(--border); border-radius: 8px; font-size: 14px; outline: none; }}
    .search-box:focus {{ border-color: var(--accent); }}
    .btn {{ padding: 8px 14px; border: 1px solid var(--border); background: var(--panel); border-radius: 8px; cursor: pointer; font-size: 13px; }}
    .btn:hover {{ background: #f1f5f9; }}
    .page-title {{ margin: 0 0 6px; font-size: 24px; }}
    .page-sub {{ margin: 0 0 22px; color: var(--muted); font-size: 13px; }}
    .card {{ background: var(--panel); border: 1px solid var(--border); border-radius: 12px; padding: 20px 24px; margin-bottom: 18px; box-shadow: 0 1px 2px rgba(0,0,0,0.03); }}
    .card h2 {{ margin: 0 0 10px; font-size: 18px; color: #0f172a; border-bottom: 1px solid #f1f5f9; padding-bottom: 8px; }}
    .card-meta {{ font-size: 12px; color: var(--muted); background: #f8fafc; padding: 8px 12px; border-radius: 6px; margin-bottom: 14px; border-left: 3px solid var(--accent); }}
    .card-body {{ line-height: 1.75; font-size: 14.5px; overflow-x: auto; }}
    .card-body table {{ border-collapse: collapse; width: 100%; margin: 12px 0; font-size: 13.5px; }}
    .card-body th, .card-body td {{ border: 1px solid var(--border); padding: 8px 10px; text-align: left; }}
    .card-body th {{ background: #f8fafc; }}
    .card-body blockquote {{ margin: 10px 0; padding: 8px 14px; background: #f8fafc; border-left: 3px solid #94a3b8; color: #334155; }}
    @media print {{
      aside, .toolbar {{ display: none !important; }}
      body {{ height: auto; overflow: visible; background: #fff; }}
      main {{ padding: 0; overflow: visible; }}
      .card {{ break-inside: avoid; box-shadow: none; border: 1px solid #cbd5e1; }}
    }}
  </style>
</head>
<body>
  <aside>
    <div class="aside-header">
      <h1>📐 竞赛原子笔记全集</h1>
      <p>999 张原始卡片整合 · 可读可打印</p>
    </div>
    <div class="nav-list">{nav_html}</div>
  </aside>
  <main>
    <div class="toolbar">
      <input id="searchInput" class="search-box" type="text" placeholder="🔍 在本模块内搜索公式、定理、题型关键词...">
      <button class="btn" onclick="window.print()">🖨️ 打印 / 另存为 PDF</button>
    </div>
    <h1 class="page-title">{html.escape(page_title)}</h1>
    <p class="page-sub">{html.escape(subtitle)}</p>
    <div id="cardsContainer"></div>
  </main>

  <script>
    const CARDS = {cards_json};
    const container = document.getElementById("cardsContainer");
    const searchInput = document.getElementById("searchInput");

    function renderMdSafe(mdText) {{
      // 保护 LaTeX 公式不被 marked 破坏下划线和星号
      const mathBlocks = [];
      let protectedText = mdText.replace(/\\$\\$([\\s\\S]*?)\\$\\$/g, (m) => {{
        mathBlocks.push(m);
        return `@@MATH_BLOCK_${{mathBlocks.length - 1}}@@`;
      }}).replace(/\\$([^\\n$]+?)\\$/g, (m) => {{
        mathBlocks.push(m);
        return `@@MATH_BLOCK_${{mathBlocks.length - 1}}@@`;
      }});
      let htmlOut = window.marked ? marked.parse(protectedText) : protectedText.replace(/\\n/g, "<br>");
      htmlOut = htmlOut.replace(/@@MATH_BLOCK_(\\d+)@@/g, (_, idx) => mathBlocks[Number(idx)]);
      return htmlOut;
    }}

    function renderCards(filter = "") {{
      const q = filter.trim().toLowerCase();
      container.innerHTML = "";
      let shown = 0;
      CARDS.forEach(c => {{
        if (q && !(c.title + " " + c.info + " " + c.body).toLowerCase().includes(q)) return;
        shown++;
        const div = document.createElement("div");
        div.className = "card";
        div.innerHTML = `<h2>${{c.title.replace(/</g,"&lt;")}}</h2><div class="card-meta">${{renderMdSafe(c.info)}}</div><div class="card-body">${{renderMdSafe(c.body)}}</div>`;
        container.appendChild(div);
      }});
      if (shown === 0) {{
        container.innerHTML = '<p style="color:#64748b;">未找到匹配的笔记卡片。</p>';
      }}
      if (window.renderMathInElement) {{
        renderMathInElement(container, {{
          delimiters: [
            {{ left: "$$", right: "$$", display: true }},
            {{ left: "$", right: "$", display: false }}
          ],
          throwOnError: false
        }});
      }}
    }}

    searchInput.addEventListener("input", () => renderCards(searchInput.value));
    window.addEventListener("DOMContentLoaded", () => renderCards());
  </script>
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser(description="转换零散卡片为可读 Markdown 与 HTML 笔记")
    parser.add_argument("--root", default=".", help="math_race_kb 根目录路径")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    exam_cards, module_buckets, stats = collect_cards(root)
    out_md = root / "readable_notes_md"
    out_html = root / "readable_notes_html"
    out_md.mkdir(parents=True, exist_ok=True)
    out_html.mkdir(parents=True, exist_ok=True)

    pages = [("00_历年真题精析", "00_历年真题精析（第01~17届）", f"共 {len(exam_cards)} 届真题解析", exam_cards)]
    for code, title in MODULES:
        cards = module_buckets.get(code, [])
        if cards:
            pages.append((f"{code}_{title.replace(' ', '_')}", title, f"共 {len(cards)} 张教材提炼卡片", cards))

    nav_links = [(f"{slug}.html", title, len(cards)) for slug, title, _, cards in pages]

    for slug, title, sub, cards in pages:
        # Write merged Markdown
        md_content = f"# {title}\n\n> {sub}\n\n" + "\n---\n\n".join(c["md"] for c in cards)
        (out_md / f"{slug}.md").write_text(md_content, encoding="utf-8")

        # Write standalone HTML
        html_content = build_html_page(title, sub, cards, nav_links, f"{slug}.html")
        (out_html / f"{slug}.html").write_text(html_content, encoding="utf-8")

    # Copy first page as index.html
    if pages:
        first_slug = pages[0][0]
        (out_html / "index.html").write_text(
            (out_html / f"{first_slug}.html").read_text(encoding="utf-8"),
            encoding="utf-8",
        )

    print("转换完成！统计：", json.dumps(stats, ensure_ascii=False))
    print("输出目录：", out_md, "与", out_html)


if __name__ == "__main__":
    main()

# 数学竞赛知识库 · work_04（习题精讲 + 吴洁教程）

把两本竞赛书变成"看到题就能动手"的卡片库。**不存原文、不存题解流水账**，只存
「题型特征 → 第一反应（秒杀套路/二级结论）→ 常见陷阱」。

## 数据来源
| key | 书名 | docx（mineru_out） | 切片 |
|---|---|---|---|
| jingjiang | 大学生数学竞赛习题精讲（陈兆斗 郑连存 王辉 李为东，清华大学出版社） | `MinerU_docx_大学生数学竞赛习题精讲_2121089171954184192.docx` + `..._2121089238756859904.docx` | `chunks/jingjiang/001–057` |
| wujie | 大学生数学竞赛教程（吴洁，清华大学出版社） | `MinerU_docx_大学数学竞赛教程-吴洁_2121089385775603712.docx` + `..._2121089542147645440.docx` | `chunks/wujie/001–056` |

mineru_out 里另有《大学数学竞赛指导》《大学生数学竞赛教程》《蒲和平·大学生数学竞赛教程》等分卷，
**不属于本批任务**（分别由 work_01/02/03 处理）。

## 流水线
```
docx ──docx2md.py──> raw/*.md (+ raw/media/**)  ──chunk.py──> chunks/<book>/NNN.md  ──(AI 提炼)──> cards/<book>/XX-NNN-k.md
```
1. **抽取**：环境无 pandoc，`tools/docx2md.py` 直接解 `word/document.xml`，自写 OMML→LaTeX
   （分式/上下标/根式/求和积分/括号/矩阵/方程组/极限）、Unicode 数学符号→LaTeX、`w:drawing`→`![](media/xxx.jpg)` 并导出 `word/media`。
   `python tools/docx2md.py <in.docx> <out.md> <media_dir>`
2. **切片**：`tools/chunk.py <book_key> <cfg.json> <out_dir> <raw...>`。软阈值 8600 / 目标 11200 / 硬切 11800 字符，
   优先在 `例X-Y`、`题型X-Y`、`N.N 小节` 处断开；每片写 YAML（book/chunk_id/chars/chapter_tags/sources），
   图片路径改写为绝对路径。**结果：113 片，最大单片 11,540 字符（约束 ≤12,000 满足）。**
3. **提炼**：按 `docs/CARD_SPEC.md`，每片 4–8 张卡；封面/目录/纯答案页写 `_EMPTY-*.md` 或 1 张"考查点地图"。
   遇 `![](…jpg)` 承载几何信息时先看图再写卡。

## 产物
| 路径 | 内容 |
|---|---|
| `raw/jj_v1.md` `jj_v2.md` `wj_v1.md` `wj_v2.md` | 全书 markdown（含公式、图片引用），1.13M 字符 |
| `raw/media/{jj_v1,jj_v2,wj_v1,wj_v2}/` | 从 docx 导出的 112 张配图 |
| `chunks/jingjiang/001–057.md`、`chunks/wujie/001–056.md` | 113 个切片（+ `_index.tsv`） |
| `cards/jingjiang/JJ-*.md`、`cards/wujie/WJ-*.md` | **783 张卡片** |
| `cards/_index.tsv` | id/node/title/book/chapter/section/source_chunk 全表 |
| `cards/_OUTLINE.md` | 按 22 个二级知识点分组的总览（含每卡标题） |
| `docs/CARD_SPEC.md` | 提炼规范（分类表、模板、质量红线） |
| `tools/` | docx2md / chunk / card_index / audit / outline |

## 卡片格式
```yaml
---
id: JJ-007-2          # 书前缀-切片号-序号
book: 大学生数学竞赛习题精讲
chapter: 第2章 微分学
section: 2.2 中值定理与不等式
module: M1            # M1–M8
node: M1-02           # 22 个二级知识点之一
title: 麦克劳林展开的四则运算：代入 / 乘 / 复合 / 长除
triggers: [麦克劳林, 展开到三阶, 长除法]
source_chunk: chunks/jingjiang/007.md
source_ref: 例7
---
## 题型特征 / ## 第一反应（秒杀套路）/ ## 常见陷阱 [/ ## 秒杀示例]
```

## 检索方式
- 按知识点：`cards/_OUTLINE.md`，或 `tools/card_index.py --index` 后过滤 `cards/_index.tsv` 的 node 列。
- 按触发词：`Select-String -Path cards/*/*.md -Pattern "1\^∞|洛必达"`。
- 回溯原文：卡片 front matter 的 `source_chunk` + `source_ref`（例号/题号）可定位到 `chunks/`，再回到 `raw/`。

## 校验
```
python tools/card_index.py            # 覆盖度/字段/node 合法性/正文字数
python tools/card_index.py --index     # 重建 _index.tsv
python tools/audit.py                  # 分类可疑提示 + 相似标题查重
python tools/outline.py                # 重建 _OUTLINE.md
```
当前状态：**113/113 片覆盖，783 张卡，0 字段错误，0 重复标题**，22 个 node 全覆盖；
每卡均含「题型特征/第一反应/常见陷阱」三节。

## 已知瑕疵（源自 OCR，卡片中不臆造）
- 部分 `\int` 的积分上下限在 OCR 中丢失；涉及处卡片标 `> 待核`（全库 25 处）。
- 少数例题原文数值/符号自身不自洽（吴洁书个别答案），卡片给出自洽推导并注明差异。
- 《习题精讲》正文标题层级大量丢失，章节由 `N.N 小节名` 与例题编号推断，`section` 可能有 ±1 节的偏差。
- `M1-01（函数性质与构造）` 卡片偏少（2 张）：两本书基本不把"函数性质/构造"当独立专题，
  全文仅 3 个切片提到"函数方程"，相关技巧分别归入 M1-03（连续性定形）与 M2-02（构造辅助函数）。

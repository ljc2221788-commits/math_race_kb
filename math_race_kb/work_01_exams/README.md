# work_01_exams · 非数学类真题考点库

17 届初赛 + 第 16 届决赛，共 **184 题**，统一挂到 `../TAXONOMY.md` 的 22 个节点。

## 读哪个文件

| 想干什么 | 打开 |
| --- | --- |
| 备考 / 查某类题怎么打 | **`node_playbook.md`**（22 节点作战手册，含真题索引） |
| 看考频、题型、大纲覆盖、命题演化 | `exam_stats.md` |
| 查数据（可筛选/画图） | `exam_data.csv` |
| 查某年原题考点拆解 | `exam_cards/第NN届.md` |
| 核对我为什么这么判、有哪些已知风险 | `REVIEW.md` |
| 核对官方大纲依据 | `sources.md` |

## 跑什么命令

```bash
python pipeline.py status     # 断点续传：还有哪些届没写卡片
python pipeline.py extract    # PDF -> raw_text/ + raw_images/（150 DPI，已存在跳过）
python pipeline.py all        # lint -> stats -> playbook
```

`lint_cards.py` 是硬门禁：标题格式、节点合法性、三字段完整性、题号唯一，**ERROR 必须为 0**。

## 目录

```
raw_text/    28 个 PDF 的文字层（公式不可靠，仅作检索）
raw_images/  28 个目录 / 157 张 150 DPI 页面图（真正的题目来源）
exam_cards/  18 份卡片 / 184 题（一题一节，五要素齐备）
```

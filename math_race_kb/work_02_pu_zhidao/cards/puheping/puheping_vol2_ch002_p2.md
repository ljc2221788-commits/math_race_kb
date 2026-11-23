# 卡片: puheping_vol2_ch002_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $a_{n} = \frac{u_{n}v_{n}}{u_{n + 1}} - v_{n + 1} > \delta$
- $\lim_{n \rightarrow \infty}\left( \frac{b_{n}}{a_{n}}/a_{n} \right) = \lim_{n \rightarrow \infty}\frac{b_{n}}{a_{n}^{2}} = \lim_{n \rightarrow \infty}\frac{\ln\left( e^{a_{n}} - a_{n} \right)}{a_{n}^{2}},$
- $\lim_{x \rightarrow 0^{+}}\frac{\ln\left( e^{x} - x \right)}{x^{2}} = \lim_{x \rightarrow 0^{+}}\frac{e^{x} - 1}{2x\left( e^{x} - x \right)} = \frac{1}{2},$
- $f'(x) = e^{x} - 1,\quad g'(x) = 2xe^{x^{2}},\quad f^{''}(x) = e^{x},\quad g^{''}(x) = (2 + 4x^{2})e^{x^{2}}$
- $e^{a_{n}^{2}} \geq e^{a_{n}} - a_{n} = e^{b_{n}} \Rightarrow b_{n} \leq a_{n}^{2}$
- $$
\begin{aligned}
\left| \frac{a_{n}}{a_{n + 1}} - \frac{a_{n - 1}}{a_{n}} \right| & = \frac{\left| a_{n}^{2} - a_{n + 1}a_{n - 1} \right|}{a_{n + 1}a_{n}} = \frac{\left| a_{n}^{2} - (a_{n} + a_{n - 1})a_{n - 1} \right|}{a_{n + 1}a_{n}} = \frac{\left| a_{n}^{2} - a_{n}a_{n - 1} - a_{n - 1}^{2} \right|}{a_{n + 1}a_{n}} \\
 & = \frac{\left| a_{n}(a_{n} - a_{n - 1}) - a_{n - 1}^{2} \right|}{a_{n + 1}a_{n}} = \frac{\left| a_{n}a_{n - 2} - a_{n - 1}^{2} \right|}{a_{n + 1}a_{n}} = \frac{\left| a_{n - 1}^{2} - a_{n}a_{n - 2} \right|}{a_{n + 1}a_{n}} \\
 & = \frac{\left| a_{n - 1}^{2} - a_{n}a_{n - 2} \right|}{a_{n + 1}a_{n}} = \ldots = \frac{\left| a_{2}^{2} - a_{3}a_{1} \right|}{a_{n + 1}a_{n}} = \frac{|1 - 2 \cdot 1|}{a_{n + 1}a_{n}} \leq \frac{1}{a_{n}^{2}} \leq \frac{1}{n^{2}}(n \geq 5)
\end{aligned}
$$
- $\lim_{n \rightarrow \infty}\frac{u_{n + 1}}{u_{n}} = \lim_{n \rightarrow \infty}\left( \frac{a_{n + 1}}{2^{n + 1}}/\frac{a_{n}}{2^{n}} \right) = \lim_{n \rightarrow \infty}\frac{a_{n + 1}}{2a_{n}} = \frac{1}{\sqrt{5} - 1} < 1$
- $$
\begin{aligned}
\frac{u_{n + 1}}{u_{n}} & = \frac{a_{n + 1}}{2^{n + 1}}/\frac{a_{n}}{2^{n}} = \frac{a_{n + 1}}{2a_{n}} = \frac{1}{2}\frac{a_{n} + a_{n - 1}}{a_{n}} = \frac{1}{2}\left( 1 + \frac{a_{n - 1}}{a_{n}} \right) = \frac{1}{2}\left( 1 + \frac{a_{n - 1}}{a_{n - 1} + a_{n - 2}} \right) \\
 & = \frac{1}{2}\left( 1 + \frac{1}{1 + \frac{a_{n - 2}}{a_{n - 1}}} \right) < \frac{1}{2}\left( 1 + \frac{1}{1 + \frac{1}{2}} \right) = \frac{5}{6} < 1,
\end{aligned}
$$
- $S_{n} = \frac{1}{2} + \frac{1}{2^{2}} + \frac{2}{2^{3}} + \frac{3}{2^{4}} + \frac{5}{2^{5}} + \frac{8}{2^{6}} + \frac{13}{2^{7}} + \ldots + \frac{a_{n - 1}}{2^{n - 1}} + \frac{a_{n}}{2^{n}}$
- $\frac{1}{2}S_{n} = \frac{1}{2^{2}} + \frac{1}{2^{3}} + \frac{2}{2^{4}} + \frac{3}{2^{5}} + \frac{5}{2^{6}} + \frac{8}{2^{7}} + \frac{13}{2^{8}} + \ldots + \frac{a_{n - 1}}{2^{n}} + \frac{a_{n}}{2^{n + 1}}$
- $$
\begin{aligned}
 & \frac{1}{2}S_{n} = \frac{1}{2} + \left( \frac{1}{2^{3}} + \frac{1}{2^{4}} + \frac{2}{2^{5}} + \frac{3}{2^{6}} + \frac{5}{2^{7}} + \frac{8}{2^{8}} + \ldots + \frac{a_{n - 2}}{2^{n}} \right) - \frac{a_{n}}{2^{n + 1}} \\
 & \quad\quad S_{n} = 1 + \frac{1}{2}\left( \frac{1}{2} + \frac{1}{2^{2}} + \frac{2}{2^{3}} + \frac{3}{2^{4}} + \frac{5}{2^{5}} + \frac{8}{2^{6}} + \ldots + \frac{a_{n - 2}}{2^{n - 2}} \right) - \frac{a_{n}}{2^{n}} \\
 & \quad\quad = 1 + \frac{1}{2}S_{n} - \frac{1}{2} \cdot \frac{a_{n - 1}}{2^{n - 1}} - \frac{3}{2} \cdot \frac{a_{n}}{2^{n}} \\
 & \quad\quad\frac{1}{2}S_{n} = 1 - \frac{a_{n - 1}}{2^{n}} + \frac{3a_{n}}{2^{n + 1}} \rightarrow 1(n \rightarrow \infty),\text{所以}\lim_{n \rightarrow \infty}S_{n} = 2.
\end{aligned}
$$
- $\sum_{n = 1}^{\infty}\frac{a_{n}}{2^{n}} = A\sum_{n = 1}^{\infty}\left( \frac{r_{1}}{2} \right)^{n} + B\sum_{n = 1}^{\infty}\left( \frac{r_{2}}{2} \right)^{n}$
- $\sum_{n = 1}^{\infty}\frac{a_{n}}{2^{n}} = A \cdot \frac{\frac{r_{1}}{2}}{1 - \frac{r_{1}}{2}} + B \cdot \frac{\frac{r_{2}}{2}}{1 - \frac{r_{2}}{2}} = 2$
- $$
\begin{aligned}
 & S_{2^{n}} < a_{1} + (a_{2} + a_{3}) + \ldots + (a_{2^{n}} + \ldots + a_{2^{n + 1} - 1}) < a_{1} + 2a_{2} + \ldots + 2^{n}a_{2^{n}} = \sigma_{n} \\
 & S_{2^{n}} = a_{1} + a_{2} + (a_{3} + a_{4}) + \ldots + (a_{2^{n} + 1} + \ldots + a_{2^{n}}) > \frac{1}{2}a_{1} + a_{2} + 2a_{4} + \ldots + 2^{n - 1}a_{2^{n}} \\
 & = \frac{1}{2}(a_{1} + 2a_{2} + 2^{2}a_{4} + \ldots + 2^{n}a_{2^{n}}) = \frac{1}{2}\sigma_{n}
\end{aligned}
$$
- $$
\begin{matrix}
0 \leq a_{2n} \leq 100a_{n} \\
0 \leq a_{2n} \leq 100a_{n + 1} \\
 \vdots \\
0 \leq a_{2n} \leq 100a_{2n - 1}
\end{matrix}
$$
- $0 \leq na_{2n} \leq 100(a_{n} + a_{n + 1} + \ldots + a_{2n - 1}),$
- $0 \leq (2n - 1)a_{2n - 1} \leq 2na_{2n - 1} \leq 200\left( a_{n} + \ldots + a_{2n - 1} \right)$
- $\sum_{n = 1}^{\infty}\left( a_{n} \right)^{\frac{n}{n + 1}} = \sum_{n \in T}^{}\left( a_{n} \right)^{\frac{n}{n + 1}} + \sum_{n \notin T}^{}\left( a_{n} \right)^{\frac{n}{n + 1}} \leq \sum_{n = 1}^{\infty}2a_{n} + \sum_{n = 1}^{\infty}\frac{1}{2^{n}}$
- $0 < \frac{p_{n} - p_{n - 1}}{p_{n}p_{n - 1}^{a}} < \left( \frac{2}{A} \right)^{a + 1}(p_{n} - p_{n - 1})$

## 二级结论与解题套路
- 方法1 证明 $\lim_{n \rightarrow \infty}\left( \frac{b_{n}}{a_{n}}/a_{n} \right)$ 存在.
- 方法2 证明 $\frac{b_{n}}{a_{n}} \leq a_{n}$ ，即证 $b_{n} \leq a_{n}^{2}$ .
- 评注 要判断通项为抽象形式的正项级数的敛散性，常用方法有：
- 方法3 $a_{n} = a_{n - 1} + a_{n - 2}$ 所对应的特征方程为 $r^{2} - r - 1 = 0$ ，其特征根为 $r_{1} = \frac{1 + \sqrt{5}}{2}$ ， $r_{2} = \frac{1 - \sqrt{5}}{2}$ ，则 $a_{n} = Ar_{1}^{n} + Br_{2}^{n}$ ，由 $a_{1} = a_{2} = 1$ 得 $A = \frac{1}{\sq
- 评注 "方法1" 中求级数和的方法必须要有级数收敛为前提，否则不保证部分和极限存在。"方法3"中用特征根法解差分方程问题不属于微积分的范畴.
- 评注 证明两正项级数有相同的敛散性最常用的方法是比较审敛法，即证明两级数通项的大小关系仅取决于不同的正常数因子，或两通项之比有非零极限。当两级数通项直接比较有困难时，可考虑其部分和的大小。
- 评注 注意正项级数任意交换各项的顺序，不改变其敛散性与和. 但这对任意项级数不成立.

## 典型例题一句话思路索引 (书名 | 章节)
- 例11 设实数列 $\{ a_{n}\},\{ b_{n}\}$ 满足 $e^{a_{n}} = a_{n} + e^{b_{n}}(n \geq 1)$ — 明： $\sum_{n = 1}^{\infty}\frac{b_{n}}{a_{n}}$ 也收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 12 已知某级数的部分和为 $S_{n} = \frac{1}{2} + \frac{1}{2^{2}} + \frac{2 — 明此级数收敛 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例13 设 $\sum_{n = 1}^{\infty}a_{n}$ 为正项级数， $a_{n}$ 单调减少，试证 $\sum_{n = 1}^{\infty}a_{n}$ 收敛的充分必要条件是 $\sum_{n = 1}^{\infty}2^{n}a_{2^{n}}$ 收敛 — $\sum_{n = 1}^{\infty}a_{n}$ 收敛的充分必要条件是 $\sum_{n = 1}^{\infty}2^{n}a_{2^{n}}$ 收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 14 设 $\{ a_{n}\}$ 是实数序列，它满足不等式 $0 \leq a_{k} \leq 100a_{n}$ ，其中 $n \leq k \leq 2n,n = 1,2,\cdots$ — 明 $\lim_{n \rightarrow \infty}na_{n} = 0$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例15 设正项级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛， — 明：级数 $\sum_{n = 1}^{\infty}(a_{n})^{\frac{n}{n + 1}}$ 也收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例16 设 $a > 1$ ，数列 $\{ p_{n}\}$ 满足 $p_{n} > 0,p_{n + 1} \geq p_{n}$ — 明：级数 $\sum_{n = 1}^{\infty}\frac{p_{n} - p_{n - 1}}{p_{n}p_{n - 1}^{a}}$ 收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11646 | 切片: puheping_vol2_ch002_p2*
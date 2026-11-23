# 卡片: puheping_vol2_ch002_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第8章 无穷级数
卷/分册: vol2 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $S_{n}^{1 - \alpha} - S_{n - 1}^{1 - \alpha} = (1 - \alpha)\xi^{- \alpha}(S_{n} - S_{n - 1}),(S_{n - 1} < \xi < S_{n})$
- $\frac{1}{S_{n - 1}^{\alpha - 1}} - \frac{1}{S_{n}^{\alpha - 1}} = (\alpha - 1)\frac{u_{n}}{\xi^{\alpha}} > (\alpha - 1)\frac{u_{n}}{S_{n}^{\alpha}}$
- $\sum_{k = n + 1}^{n + p}\frac{u_{k}}{S_{k}} \geq \frac{1}{S_{n + p}}\sum_{k = n + 1}^{n + p}u_{k} = \frac{S_{n + p} - S_{n}}{S_{n + p}} = 1 - \frac{S_{n}}{S_{n + p}}$
- $\sum_{k = n + 1}^{n + p}\frac{u_{k}}{S_{k}} > 1 - \frac{1}{2} = \frac{1}{2},$
- $\frac{u_{n}}{S_{n}^{\alpha}} = \frac{S_{n} - S_{n - 1}}{S_{n}^{\alpha}} = \int_{S_{n - 1}}^{S_{n}}\frac{dx}{S_{n}^{\alpha}} \leq \int_{S_{n - 1}}^{S_{n}}\frac{dx}{x^{\alpha}} \Rightarrow \sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}} \leq \int_{u_{1}}^{+ \infty}\frac{dx}{x^{\alpha}}$
- $\frac{u_{n}}{S_{n - 1}^{\alpha}} = \frac{S_{n} - S_{n - 1}}{S_{n - 1}^{\alpha}} = \int_{S_{n - 1}}^{S_{n}}\frac{dx}{S_{n - 1}^{\alpha}} \geq \int_{S_{n - 1}}^{S_{n}}\frac{dx}{x^{\alpha}} \Rightarrow \sum_{n = 2}^{\infty}\frac{u_{n}}{S_{n - 1}^{\alpha}} \geq \int_{u_{1}}^{+ \infty}\frac{dx}{x^{\alpha}}$
- $$
\begin{aligned}
S_{N} & = \sum_{n = 1}^{N}\frac{n^{2}}{\left( p_{1} + p_{2} + \cdots + p_{n} \right)^{2}}p_{n} = \sum_{n = 1}^{N}\frac{n^{2}}{q_{n}^{2}}(q_{n} - q_{n - 1}) \\
 & \leq \frac{1}{p_{1}} + \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}q_{n - 1}}(q_{n} - q_{n - 1}) = \frac{1}{p_{1}} + \sum_{n = 2}^{N}\frac{n^{2}}{q_{n - 1}} - \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}} \\
 & = \frac{1}{p_{1}} + \sum_{n = 1}^{N}\frac{(n + 1)^{2}}{q_{n}} - \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}} \leq \frac{5}{p_{1}} + \sum_{n = 2}^{N}\frac{2n}{q_{n}} + \sum_{n = 2}^{N}\frac{1}{q_{n}}
\end{aligned}
$$
- $\left( \sum_{n = 2}^{N}\frac{n}{q_{n}} \right)^{2} \leq \left( \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}^{2}}p_{n} \right)\left( \sum_{n = 2}^{N}\frac{1}{p_{n}} \right)$
- $u_{n} = \frac{1}{(n + 1)\sqrt[p]{n}} = n^{1 - \frac{1}{p}}\frac{1}{n(n + 1)} = n^{(p - 1)/p}\left( \frac{1}{n} - \frac{1}{n + 1} \right) = n^{(p - 1)/p}\left( \left( \frac{1}{\sqrt[p]{n}} \right)^{p} - \left( \frac{1}{\sqrt[p]{n + 1}} \right)^{p} \right)$
- $u_{n} = n^{(p - 1)/p}p\xi^{p - 1}\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right)\quad\quad\left( \xi \in \left( \frac{1}{\sqrt[p]{n + 1}},\frac{1}{\sqrt[p]{n}} \right) \right)$
- $$
\begin{matrix}
 = n^{(p - 1)/p}p\left( \frac{1}{\sqrt[p]{n + \theta}} \right)^{p - 1}\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right)(0 < \theta < 1) \\
 = \left( \frac{n}{n + \theta} \right)^{(p - 1)/p}p\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right) < p\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right) \\
\sum_{n = 1}^{\infty}\frac{1}{(n + 1)\sqrt[p]{n}} < p\sum_{n = 1}^{\infty}\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right) = p\lim_{n \rightarrow \infty}\left( 1 - \frac{1}{\sqrt[p]{n + 1}} \right) = p
\end{matrix}
$$
- $$
c_{n} = \left\{ \begin{matrix}
1, & n < N_{1} \\
k, & N_{k} \leq n < N_{k + 1}
\end{matrix} \right.\
$$
- $\sum_{n = 0}^{\infty}c_{n}a_{n} \leq \sum_{n = 0}^{N_{1} - 1}a_{n} + \sum_{k = 1}^{\infty}k\sum_{n = N_{k}}^{N_{k + 1}}a_{n} \leq \sum_{n = 0}^{N_{1} - 1}a_{n} + \sum_{k = 1}^{\infty}\frac{k}{k^{3}} \leq \sum_{n = 0}^{N_{1} - 1}a_{n} + \sum_{k = 1}^{\infty}\frac{1}{k^{2}}$
- $\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{f(n)} > \frac{\ln b}{f(d)}.$
- $\sum_{n \geq 1}^{}\frac{1}{f(n)} = \sum_{d \geq 1}^{}{\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{f(n)}} > \ln b\sum_{d \geq 1}^{}\frac{1}{f(d)}$
- $\sum_{2^{d - 1} \leq n < 2^{d}}^{}\frac{1}{n} = \frac{1}{2^{d - 1}} + \frac{1}{2^{d - 1} + 1} + \ldots + \frac{1}{2^{d} - 1} \leq \frac{2^{d - 2}}{2^{d - 1}} + \frac{2^{d - 2}}{2^{d - 1} + 2^{d - 2}} = \frac{1}{2} + \frac{1}{3} = \frac{5}{6}$
- $\sum_{a_{k} \leq n < a_{k + 1}}^{}\frac{1}{f(n)} \leq \left( \frac{5}{6} \right)^{k} \cdot \frac{1}{f(d)} \leq \left( \frac{5}{6} \right)^{k} \cdot \frac{1}{f(3)}$
- $$
\begin{matrix}
S = \sum_{n = 1}^{\infty}\frac{1}{n(n + 1)}\sum_{i = 1}^{\infty}n_{i} = \sum_{i = 0}^{\infty}{\sum_{j = 0}^{\infty}{\sum_{k = 0}^{2^{i} - 1}\frac{1}{(k + 2^{i} + 2^{i + 1}j)(1 + k + 2^{i} + 2^{i + 1}j)}}} \\
 = \sum_{i = 0}^{\infty}{\sum_{j = 0}^{\infty}\left( \frac{1}{2^{i}(1 + 2j)} - \frac{1}{2^{i}(2 + 2j)} \right)} = \sum_{i = 0}^{\infty}\frac{1}{2^{i}}\sum_{j = 1}^{\infty}( - 1)^{j - 1}\frac{1}{j}
\end{matrix}
$$

## 二级结论与解题套路
- 评注 这里用到了"收敛级数任意添加括号也收敛"的法则，但去括号却不能保持收敛性.
- 当 $\alpha > 1$ 时，对函数 $x^{1 - \alpha}$ 在区间 $\lbrack S_{n - 1},S_{n}\rbrack$ 上用拉格朗日中值定理，有
- 方法2 因为 $\forall x \in \lbrack S_{n - 1},S_{n}\rbrack$ ，所以有 $\frac{1}{S_{n}^{\alpha}} \leq \frac{1}{x^{\alpha}} \leq \frac{1}{S_{n - 1}^{\alpha}}$
- 评注 当一个级数的通项中同时出现 $u_{n}$ 与 $S_{n} = u_{1} + u_{2} + \cdots + u_{n}$ 时，常利用关系式 $u_{n} = S_{n} - S_{n - 1}$ 来统一符号，以利于进一步简化.
- 解 注意 $\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{f(n)} = \frac{1}{f(d)}\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{n}$ ，由于 $\sum_{n = A}^{B}\frac{1}{n} > \int_{A}^{B}\frac{dt}{t} = \ln\left( \frac{B}{A} \right)$ ，则有
- 对于 $b = 2$ ，我们注意，当 $d \geq 2$ 时
- 评注 证明中用到了对级数添加括号的方法，注意正项级数任意添加（或去掉）括号，不改变其敛散性与和。但这对任意项级数不成立。
- 下面用两种方法来计算级数的和:
- 方法 1 每个 n 都可以唯一的表示为 $n_{0} + 2n_{1} + 2^{2}n_{2} + \cdots$ ，其中 $n_{i} \in \{ 0,1\}$ 。（除了有限多个 i 以外， $n_{i} = 0$ ）.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 17 设 $u_{n} > 0$ ，且 $S_{n} = u_{1} + u_{2} + \cdots + u_{n}$ ， — 明： [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 18  — 明：若正项级数 $\sum_{n = 1}^{\infty}\frac{1}{p_{n}}$ 收敛，则级数 $\sum_{n = 1}^{\infty}\frac{n^{2}}{(p_{1} + p_{2} + \cdots + p_{n})^{2}}p_{n}$ 收敛. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例19  — 明当 $p \geq 1$ 时， $\sum_{n = 1}^{\infty}\frac{1}{(n + 1)\sqrt[p]{n}} < p$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例 20 设 $\sum_{n = 0}^{\infty}a_{n}$ 是收敛的正项级数， — 明存在正数 $c_{0},c_{1},\cdots$ ，使得 $\lim_{n \rightarrow \infty}c_{n} = \infty$ ，并且级数 $\sum_{n = 0}^{\infty}c_{n}a_{n}$ 也是收敛的. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例21 固定一个整数 $b \geq 2$ — 注意 $\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{f(n)} = \frac{1}{f(d)}\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{n}$ ，由于 $\sum_{n = A}^{B}\frac{1}{n} > [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]
- 例22 设 $B(n)$ 为正整数 $n$ 的二进制表达式中1的数目 — 决. 要求出级数的和必须要知道 $B(n)$ 与 $n$ 的关系或者 $B(n)$ 的递推式. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第8章 无穷级数]

---
*字符数: 11638 | 切片: puheping_vol2_ch002_p3*
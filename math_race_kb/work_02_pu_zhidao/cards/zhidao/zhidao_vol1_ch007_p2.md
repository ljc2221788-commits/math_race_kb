# 卡片: zhidao_vol1_ch007_p2
来源书名: 《大学数学竞赛指导》
章节: 数学分析
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\lim_{n \rightarrow \infty}\frac{\varphi_{n}(0)}{n} = \lim_{n \rightarrow \infty}\frac{\varphi_{n}(x)}{n}.$
- $f'(x) > 0,\quad x \in (a,b),$
- $x_{1} = a - \frac{f(a)}{f(b) - f(a)}(b - a),$
- $\lim_{n \rightarrow \infty}a_{n} = \alpha = \sup\{ a_{n}\},\quad\lim_{n \rightarrow \infty}b_{n} = \beta = \inf\{ b_{n}\},\quad\text{且}\quad\alpha \leq \beta.$
- $x_{n + 1} = a_{n} - \frac{(b_{n} - a_{n})f(a_{n})}{f(b_{n}) - f(a_{n})},$
- $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}x_{n}$
- $S_{n}^{\frac{3}{2}} - S_{n - 1}^{\frac{3}{2}} = \frac{3}{2}(S_{n} - S_{n - 1})\sqrt{\xi_{n}},$
- $S_{n - 1} < \xi_{n} < S_{n},$
- $\lim_{n \rightarrow \infty}(S_{n}^{\frac{3}{2}} - S_{n - 1}^{\frac{3}{2}}) = \lim_{n \rightarrow \infty}\frac{3}{2}(S_{n} - S_{n - 1})\sqrt{\xi_{n}} = \sqrt[\frac{3}{2}]{\frac{3}{2}}.$
- $\lim_{n \rightarrow \infty}\frac{S_{n}^{\frac{3}{2}}}{n} = \lim_{n \rightarrow \infty}\frac{S_{n}^{\frac{3}{2}} - S_{n - 1}^{\frac{3}{2}}}{n + 1 - 1} = \sqrt[\frac{3}{2}]{\frac{3}{2}},$
- $\lim_{n \rightarrow \infty}\frac{S_{n}^{\frac{1}{2}}}{n^{\frac{1}{3}}} = \sqrt{\frac{3}{2}},$
- $\lim_{n \rightarrow \infty}a_{n}\sqrt[3]{n} = \lim_{n \rightarrow \infty}\frac{a_{n}\sqrt[3]{n}S_{n}^{\frac{1}{2}}}{S_{n}^{\frac{1}{2}}} = \lim_{n \rightarrow \infty}a_{n}S_{n}^{\frac{1}{2}} \cdot \lim_{n \rightarrow \infty}\frac{\sqrt[3]{n}}{S_{n}^{\frac{1}{2}}} = 1.$
- $\frac{1}{\sin^{2}x} - \frac{1}{x^{2}} = \frac{x^{2} - \sin^{2}x}{x^{2}\sin^{2}x} = \frac{1 - \left( 1 - \frac{1}{6}x^{2} + o(x^{2}) \right)^{2}}{\sin^{2}x} = \frac{1}{3} + o(1),$
- $(\beta + \beta_{n})^{2} = \alpha_{n} + \alpha + \beta + \beta_{n - 1},$
- $\beta_{n} = \frac{\alpha_{n}}{\gamma_{n}} + \frac{\beta_{n - 1}}{\gamma_{n}},$
- $\mid \beta_{n} \mid \leq \frac{\mid \alpha_{n} \mid}{\beta} + \frac{\mid \alpha_{n - 1} \mid}{\beta^{2}} + \ldots + \frac{\mid \alpha_{1} \mid}{\beta^{n - 1}} + \frac{\mid \beta_{1} \mid}{\beta^{n - 1}},$
- $\alpha = 2 + \frac{1}{\alpha} \Rightarrow \alpha = 1 + \sqrt{2}.$
- $a_{n + 1} = 2 + \frac{1}{a_{n}} = 2 + \frac{1}{\sqrt{2} + 1 + \delta_{n}} = \sqrt{2} + 1 + \delta_{n + 1},$
- $\delta_{n + 1} = 1 - \sqrt{2} + \frac{1}{\sqrt{2} + 1 + \delta_{n}} = \frac{(1 - \sqrt{2})\delta_{n}}{\sqrt{2} + 1 + \delta_{n}},$
- $\mid \delta_{n + 1} \mid \leq \mid \delta_{n} \mid \left| \frac{1 - \sqrt{2}}{2} \right| \leq \frac{1}{2} \mid \delta_{n} \mid ,$

## 二级结论与解题套路
- 注 施托尔茨定理：设 $\{ a_{n}\}$ 为任意单调数列，且 $a_{n} \rightarrow \infty(n \rightarrow \infty),\{ b_{n}\}$ 为任意数列。若 $\lim_{n \rightarrow \infty}\frac{b_{n} - b_{n - 1}}{a_{n} - a_{n - 1}}$ 存在，则有 $\lim_{n \rightarrow \infty}\frac{b_{n}
- 然后对于区间 $(a,x_{1})$ 或 $(x_{1},b)$ 中函数在其两端异号的那一个区间运用这种方法得到 $x_{2}$ ，依此类推得一序列 $\{ x_{n}\}$ ，则 $\{ x_{n}\}$ 收敛至 $f(x)$ 在 $\lbrack a,b\rbrack$ 的唯一零点。
- 从而有 $f(\alpha) = 0$ ，故结论成立。
- 证 令 $S_{n} = \sum_{k = 1}^{n}a_{k}$ , 显然有 $\lim_{n \rightarrow \infty}S_{n} = \infty$ , $\lim_{n \rightarrow \infty}S_{n}^{\frac{1}{2}}(S_{n} - S_{n - 1}) = \sqrt{\frac{3}{2}}$ , 又不难看出 $\lim_{n \rightarrow \infty}a_{n} \
- 由施托尔茨定理
- 解 显然 $\{ a_{n}\}$ 是单调下降的正数列，故有 $a_{n} \rightarrow 0(n \rightarrow \infty)$ ，注意到
- 注意到 $\lim_{n \rightarrow \infty}\alpha_{n} = 0$ ，结合上式，有 $\lim_{n \rightarrow \infty}\beta_{n} = 0$ ，即 $\lim_{n \rightarrow \infty}b_{n} = \beta.$
- 证 方法1 考虑数列 $\{ a_{n}\}:a_{1} = 2,a_{n} = \frac{1}{a_{n - 1}} + 2(n = 1,2,\cdots)$ ，如果极限存在且为 $\alpha$ ，则必有
- 方法2 $a_{n} - a_{n - 1} = \frac{a_{n - 1} - a_{n - 2}}{a_{n - 1}a_{n - 2}}$ ，注意到 $|a_{n}| \geq 2$ ，故有
- 注意到级数 $\sum_{k}^{}\frac{( - 1)^{k - 1}}{q_{k}q_{k - 1}}$ 收敛, 故有数列 $\{ a_{n}\}$ 收敛, 设其极限为 $\alpha$ , 则有 $|a_{n} - \alpha| \leq \frac{1}{q_{n}q_{n - 1}}$ , 且 $\alpha$ 一定是无理数. 若不然, 设 $\alpha = \frac{p}{q}$ , 则对任意的 $n$ , 有
- $a_{n}^{2} - 4 = a_{0}^{2}a_{1}^{2}\ldots a_{n - 1}^{2}(a_{0}^{2} - 4) = 5a_{0}^{2}a_{1}^{2}\ldots a_{n - 1}^{2},$ 注意到， $\lim_{n \rightarrow \infty}a_{n} = \infty.$
- (2) 注意到级数 $\frac{1}{a_{0}} + \frac{1}{a_{0}a_{1}} + \cdots + \frac{1}{a_{0}a_{1}\cdots a_{n}} + \cdots$ 收敛, 不妨设
- 故由(1)知 $\lambda = \sqrt{5}$ ，从而结论成立.

## 典型例题一句话思路索引 (书名 | 章节)
- 例7.8 设 $f(x)$ 在 $\lbrack a,b\rbrack$ 上连续，在开区间 $(a,b)$ 可微且 $f(a)f(b) < 0$ — 不妨设 $f(a) < 0,f(b) > 0,f'(x) > 0,f(x)$ 在 $\lbrack a,b\rbrack$ 的唯一零点为 $r$ . 记 $(a_{0},b_{0}) = (a,b)$ . 若 $f(x_{1}) < 0$ , 则记 $(a_{1},b_{1}) = (x_{1},b [《大学数学竞赛指导》 | 数学分析]
- 例7.9 $a_{n} > 0$ ，且 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}a_{k}a_{n}^{2} = \frac{3}{2}$ ，试 — 明： $\lim_{n \rightarrow \infty}a_{n}\sqrt[3]{n} = 1.$ [《大学数学竞赛指导》 | 数学分析]
- 例 7.10 设 $0 < a_{1} < \frac{\pi}{2},a_{n} = \sin a_{n - 1},n = 2,3,\cdots$ ，求 $\lim_{n \rightarrow \infty}\sqrt{n}a_{n}$ — 显然 $\{ a_{n}\}$ 是单调下降的正数列，故有 $a_{n} \rightarrow 0(n \rightarrow \infty)$ ，注意到 [《大学数学竞赛指导》 | 数学分析]
- 例7.11 设 $a_{n} > 0,b_{n} = \sqrt{a_{n} + b_{n - 1}},b_{0} = 0$ ， — 明： $\lim_{n \rightarrow \infty}a_{n}$ 存在当且仅当 $\lim_{n \rightarrow \infty}b_{n}$ 存在 [《大学数学竞赛指导》 | 数学分析]
- 例 7.12  — 明：数列 $2,2 + \frac{1}{2},2 + \frac{1}{2 + \frac{1}{2}},\cdots$ 收敛，并求其极限. [《大学数学竞赛指导》 | 数学分析]
- 例 7.13 将上述数列改为 $a_{1} = n_{1},a_{2} = n_{1} + \frac{1}{n_{2}},\cdots,a_{k} = n_{1} + \frac{1}{n_{2} + \cdots + \frac{1}{n_{k - 1} + \frac{1}{n_{k}}}},\cdots$ 其中 $n_{1},n_{2},\cdots,n_{k},\cdots$ ，是一列自然数，试 — 明：数列 [《大学数学竞赛指导》 | 数学分析]
- 例7.14 设 $a_{0} = 3,a_{n} = a_{n - 1}^{2} - 2$ ， — 明： [《大学数学竞赛指导》 | 数学分析]
- 例7.15 设数列 $\{ a_{n}\}$ 有界，且 $\lim_{n \rightarrow \infty}(a_{n + 1 — 不妨设 $m < \alpha < M$ ，往证对任意的 $\varepsilon > 0$ ，存在无穷多个 $a_{n}$ 使得 $|a_{n} - \alpha| < \varepsilon$ [《大学数学竞赛指导》 | 数学分析]
- 例7.16 设 $f(x)$ 在有限闭区间 $\lbrack a,b\rbrack$ 上单调上升，且 $f(a) > a,f(b) < b$ ，则存在 $c \in \lbrack a,b\rbrack$ ，使得 $f(c) = c$ — 将区间 $\lbrack a,b\rbrack$ 两等分，若 [《大学数学竞赛指导》 | 数学分析]

---
*字符数: 11763 | 切片: zhidao_vol1_ch007_p2*
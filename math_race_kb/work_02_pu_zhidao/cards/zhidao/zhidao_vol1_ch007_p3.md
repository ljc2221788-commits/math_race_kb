# 卡片: zhidao_vol1_ch007_p3
来源书名: 《大学数学竞赛指导》
章节: 数学分析
卷/分册: vol1 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $b_{1} = \frac{a + b}{2},\quad a_{1} = a,$
- $f(a_{1}) > a_{1},\quad f(b_{1}) < b_{1},$
- $b_{1} - a_{1} = \frac{b - a}{2},$
- $f\left( \frac{a_{1} + b_{1}}{2} \right) = \frac{a_{1} + b_{1}}{2},$
- $f\left( \frac{a_{1} + b_{1}}{2} \right) > \frac{a_{1} + b_{1}}{2},$
- $a_{2} = \frac{a_{1} + b_{1}}{2},\quad b_{2} = b_{1},$
- $f\left( \frac{a_{1} + b_{1}}{2} \right) < \frac{a_{1} + b_{1}}{2},$
- $b_{2} = \frac{a_{1} + b_{1}}{2},a_{2} = a_{1};$
- $f\left( \frac{a_{n} + b_{n}}{2} \right) = \frac{a_{n} + b_{n}}{2},$
- $a_{n} < f(a_{n}) \leq f(c) \leq f(b_{n}) < b_{n},$
- $$
\begin{aligned}
 & \lim_{x \rightarrow 0}\varepsilon(x) = 0, \\
 & f(x) = f\left( \frac{x}{2} \right) + \varepsilon(x)x = f\left( \frac{x}{4} \right) + \varepsilon\left( \frac{x}{2} \right)\frac{x}{2} + \varepsilon(x)x = \ldots \\
 & \quad\quad = x\varepsilon(x) + \frac{x}{2}\varepsilon\left( \frac{x}{2} \right) + \ldots + \frac{x}{2^{n}}\varepsilon\left( \frac{x}{2^{n}} \right) + f\left( \frac{x}{2^{n + 1}} \right), \\
 & \frac{f(x)}{x} = \varepsilon(x) + \frac{1}{2}\varepsilon\left( \frac{x}{2} \right) + \ldots + \frac{1}{2^{n}}\varepsilon\left( \frac{x}{2^{n}} \right) + \frac{1}{x}f\left( \frac{x}{2^{n + 1}} \right),
\end{aligned}
$$
- $\frac{f(x)}{x} = \sum_{n = 1}^{\infty}\frac{1}{2^{n - 1}}\varepsilon\left( \frac{x}{2^{n - 1}} \right),$
- $\left| \frac{f(x)}{x} \right| \leq \sum_{n = 1}^{\infty}\frac{1}{2^{n - 1}}\left| \varepsilon\left( \frac{x}{2^{n - 1}} \right) \right|,$
- $\overline{\lim_{x \rightarrow 0}}\left| \frac{f(x)}{x} \right| \leq \overline{\lim_{x \rightarrow 0}}\sum_{n = 1}^{\infty}\frac{1}{2^{n - 1}}\left| \epsilon\left( \frac{x}{2^{n - 1}} \right) \right|,$
- $f(y) = f(x_{0} + n + r) - f(x_{0} + r) + f(x_{0} + r) \geq nM + f(x_{0} + r)$
- $\frac{f(y)}{y} \geq \frac{y - x_{0} - r}{y}M + \frac{f(x_{0} + r)}{y} \geq M - \frac{x_{0} + r}{y}M - \frac{A}{y},$
- $\mid f(y_{2}) - f(y_{1}) \mid = \mid f(r_{2}) - f(r_{1}) \mid < \varepsilon;$
- $\delta \geq y_{2} - y_{1} = (m_{2} - m_{1})T + r_{2} - r_{1} > (m_{2} - m_{1} - 1)T,$
- $m_{2} = m_{1} + 1,\quad y_{2} - y_{1} = r_{2} - (r_{1} - T),$
- $\mid f(y_{2}) - f(y_{1}) \mid = \mid f(r_{2}) - f(r_{1} - T) \mid < \varepsilon,$

## 二级结论与解题套路
- 由区间套定理有 $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}b_{n} = c \in \lbrack a,b\rbrack$ 又由于 $f(x)$ 的单调性，有
- 注 区间套定理是数学分析中一个十分有用的定理,灵活地运用区间套定理常常能解决一些其他方法难以解决的问题,例如上题.
- 证 若不然, 设 $T$ 为其周期, 注意到 $f(x)$ 在 $\lbrack - T,T\rbrack$ 上一致连续, $\forall\varepsilon > 0$ , $\exists\delta > 0(\delta < T)$ , 使得 $x_{1},x_{2} \in \lbrack - T,T\rbrack,|x_{2} - x_{1}| < \delta$ 时, 有 $|f(x_{2}) - f(x_{1})| < 
- 再由连续函数的性质知
- 当 $k \geq k_{0}$ 时，考虑数列 $x_{m_{k}},x_{m_{k} + 1},\cdots,x_{l_{k}}$ ，这个数列中必有 $p_{k}$ ，使得 $|x_{p_{k}} - \alpha| \leq \varepsilon$ 。若不然，设 $x_{m_{k}},x_{m_{k} + 1},\cdots,x_{l_{k}}$ 均在 $(\alpha - \varepsilon,\alpha + \vareps
- 证 方法1 设
- 由拉格朗日中值定理可知
- 注 利用方法2中介绍的方法可以证明下面的结论：
- 证 不妨设 $\sum_{i = 1}^{n}k_{i} = 1$ . 若 $f(x) = x(0 \leq x \leq 1)$ , 结论明显成立. 否则, 由 $f(0) = 0,f(1) = 1$ 知在 $(0,1)$ 中存在 $\xi,\eta$ 使得
- 于是，由达布(Darboux)定理知存在着正实数 $\delta$ ，使得
- 注意到，当自然数 $p$ 充分大时，

## 典型例题一句话思路索引 (书名 | 章节)
- 例7.17 设 $\lim_{x \rightarrow 0}f(x) = 0$ ，且 $f(x) - f\left( \frac{x}{2} \right) = o(x)$ ， — 明： $f(x) = o(x)$ [《大学数学竞赛指导》 | 数学分析]
- 例7.18 设 $f(x)$ 在 $(a, + \infty)$ 上定义且在每一有限区间上有界， — 明：如果 $\lim_{x \rightarrow + \infty}(f(x + 1) - f(x)) = + \infty$ ，则 $\lim_{x \rightarrow + \infty}\frac{f(x)}{x} = + \infty$ . [《大学数学竞赛指导》 | 数学分析]
- 例7.19 设 $f(x)$ 在 $\lbrack a,b\rbrack$ 上定义，对任意的 $\lbrack x_{1},x_{2}\rbrack \subset \lbrack a,b\rbrack$ ，对介于 $f(x_{1})$ 与 $f(x_{2})$ 之间的任意常数 $l$ ，方程 $f(x) = l$ 在 $\lbrack x_{1},x_{2}\rbrack$ 内有且仅有有限多个 — ，试证明： $f(x)$ 在 $\lbrack a,b\rbrack$ 上连续 [《大学数学竞赛指导》 | 数学分析]
- 例7.20  — 明： $f(x) = \cos^{2}x + \cos x^{2}$ 不是周期函数. [《大学数学竞赛指导》 | 数学分析]
- 例 7.21 $f(x)$ 为闭区间 $\lbrack a,b\rbrack$ 上的连续函数，那么 $m(x) = \inf\{ f(t):t \in \lbrack a,x\rbrack\}$ 亦为闭区间 $\lbrack a,b\rbrack$ 上的连续函数 — 由 $f(x)$ 为闭区间 $\lbrack a,b\rbrack$ 上的连续函数知， $f(x)$ 在 $\lbrack a,b\rbrack$ 上一致连续 [《大学数学竞赛指导》 | 数学分析]
- 例 7.22 设 $n_{1},n_{2},\cdots,n_{k},\cdots$ 是一单调不减的自然数列，则序列 — 令 $x_{k} = \frac{n_{k}}{k + n_{k}}$ ，记 $m = \lim_{n \rightarrow \infty}x_{k},M = {\overline{\lim}}_{n \rightarrow \infty}x_{k}$ ，取子列 $\{ x_{m_{k}}\}$ [《大学数学竞赛指导》 | 数学分析]
- 例8.1 设 $f(x)(x \in \mathbb{R})$ 处处可导, $f(0) = 0$ 且 $|f'(x)| \leq \lambda|f(x)|$ 对所有 $x \in \mathbb{R}$ 均成立, 其中, $\lambda$ 是一正的常数 — 明: $f(x) \equiv 0(x \in \mathbb{R})$ . [《大学数学竞赛指导》 | 数学分析]
- 例 8.2 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，在 $(0,1)$ 中可微且 $f(0) = 0,f(1) = 1$ — 明：在 $(0,1)$ 中存在着 n 个两两互不相同的 $x_{1},x_{2},\cdots,x_{n}$ ，满足方程 [《大学数学竞赛指导》 | 数学分析]
- 例8.3  — 明：球极投影是保角映射. [《大学数学竞赛指导》 | 数学分析]

---
*字符数: 11487 | 切片: zhidao_vol1_ch007_p3*
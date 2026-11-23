# 卡片: zhidao_vol1_ch008_p2
来源书名: 《大学数学竞赛指导》
章节: 级数与不等式
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\mid AB \mid \geq \mid AO \mid - \mid BO \mid = \mid PO \mid - \mid BO \mid = \mid PB \mid ,$
- $\mid AD \mid \geq \mid AB \mid + \mid BC \mid + \mid CD \mid \geq \mid PB \mid + \mid BC \mid + \mid CQ \mid = 2.$
- $$
\begin{matrix}
a_{n} - \frac{a_{n - 1}}{3!} + \frac{a_{n - 2}}{5!} - \ldots + ( - 1)^{n - 1}\frac{a_{1}}{(2n - 1)!} \\
 + ( - 1)^{n}\frac{n}{(2n + 1)!} = 0,\quad n = 1,2,\ldots
\end{matrix}
$$
- $a_{1} = \frac{1}{6},\quad a_{1}a_{n - 1} + a_{2}a_{n - 2} + \ldots + a_{1}a_{n - 1} = \left( n + \frac{1}{2} \right)a_{n},\quad n = 2,3,\ldots.$
- $f(x) = a_{1}x^{2} + a_{2}x^{4} + a_{3}x^{6} + \ldots + a_{n}x^{2n} + \ldots,$
- $f(x)\frac{\sin x}{x} = \sum_{n = 1}^{\infty}\left\lbrack \sum_{k = 1}^{n}\frac{( - 1)^{n - k}}{(2n - 2k + 1)!}a_{k} \right\rbrack x^{2n} = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{n}{(2n + 1)!}x^{2n}.$
- $g(x) = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{n}{(2n + 1)!}x^{n - 1},$
- $\int_{0}^{x^{2}}g(t)dt = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{1}{(2n + 1)!}x^{2n} = 1 - \frac{\sin x}{x}.$
- $g(x^{2}) = \frac{\sin x - x\cos x}{2x^{3}},$
- $f(x)\frac{\sin x}{x} = x^{2}g(x^{2}) = \frac{\sin x - x\cos x}{2x}.$
- $f(x) = \frac{1}{2}\left( 1 - \frac{x}{\tan x} \right).$
- $h(x) = \sum_{n = 2}^{\infty}\left( n + \frac{1}{2} \right)a_{n}x^{2n},$
- $\int_{0}^{x}h(t)dt = \sum_{n = 2}^{\infty}\frac{1}{2}a_{n}x^{2n + 1} = \frac{1}{2}x\left( f(x) - \frac{1}{6}x^{2} \right),$
- $h(x) = \frac{1}{4}\left( x - \frac{1}{3}x^{3} - \frac{x^{2}}{\tan x} \right)' = \frac{1}{4}\left( 1 - \frac{x}{\tan x} \right)^{2} = f(x)^{2}.$
- $a_{1}a_{n - 1} + a_{2}a_{n - 2} + \ldots + a_{1}a_{n - 1} = \left( n + \frac{1}{2} \right)a_{n},\quad n = 2,3,\ldots.$
- $\pi^{2n}a_{n} = \zeta(2n) = 1 + \frac{1}{2^{2n}} + \frac{1}{3^{2n}} + \ldots,\quad n = 1,2,\ldots.$
- $f(x) = \frac{1}{2}\left( 1 - \frac{x}{\tan x} \right),$
- $\zeta(2n) = \frac{2^{2n - 1}}{(2n)!}\pi^{2n}B_{n}.$
- $\frac{\zeta_{2n}}{\pi^{2n}} - \frac{\zeta_{2n - 2}}{3!\pi^{2n - 2}} + \frac{\zeta_{2n - 4}}{5!\pi^{2n - 4}} - \ldots + ( - 1)^{n - 1}\frac{\zeta_{2}}{(2n - 1)!\pi^{2}}$
- $+ ( - 1)^{n}\frac{n}{(2n + 1)!} = 0,\quad n = 1,2,\ldots.$

## 二级结论与解题套路
- 最后，注意到 $f(x)^{2} = \sum_{n = 2}^{\infty}{\sum_{k = 1}^{n - 1}a_{k}}a_{n - k}x^{2n}$ ，故
- 注 在下一例中我们将看到
- 注 此题的原创属于天才的印度数学家拉马努金(Ramanujan)(1887---1920).
- 注意到 $\frac{m}{n_{k}} \leq 1$ ，于是有

## 典型例题一句话思路索引 (书名 | 章节)
- 例9.10 设数列 $\{ a_{n}\}$ 由递推关系 — 明：数列 $\{ a_{n}\}$ 亦满足递推关系 [《大学数学竞赛指导》 | 级数与不等式]
- 例 9.11 设 $\zeta(n) = 1 + \frac{1}{2^{n}} + \frac{1}{3^{n}} + \cdots(n = 2,3,\cdots)$ — 明： [《大学数学竞赛指导》 | 级数与不等式]
- 例9.12 求 $\sum_{n = 1}^{\infty}\frac{1}{(2n + 1)(3n + 1)}$ 的值 — $$\begin{aligned} [《大学数学竞赛指导》 | 级数与不等式]
- 例9.13  — 方程组 [《大学数学竞赛指导》 | 级数与不等式]
- 例 9.14 试问 $\alpha$ 取哪些正值时, 级数 $\sum_{n = 1}^{\infty}(2 - e^{\frac{\alpha}{1}})(2 - e^{\frac{\alpha}{2}})\cdots(2 - e^{\frac{\alpha}{n}})$ 收敛? — 若 $\alpha = k\ln 2,k = 1,2,\cdots$ ，则 $n \geq k$ 时，一般项为 0，故级数收敛 [《大学数学竞赛指导》 | 级数与不等式]
- 例9.15 试 — 明：级数 $\sum_{n = 2}^{\infty}\frac{\cos(\ln\ln n)}{\ln n}$ 发散. [《大学数学竞赛指导》 | 级数与不等式]
- 例9.16 设 $S_{n} = \sum_{k = 1}^{n}\frac{( - 1)^{k - 1}}{k},S_{n} \rightarrow S$ , 求 $\sum_{n = 1}^{\infty}(S - S_{n})$ 的值 — $S - S_{n} = \sum_{k = n + 1}^{\infty}\frac{( - 1)^{k - 1}}{k} = \int_{0}^{1}{\sum_{k = n + 1}^{\infty}(} - 1)^{k - 1}x^{k - 1}dx$ $= ( - 1)^{n}\int_{ [《大学数学竞赛指导》 | 级数与不等式]
- 例9.17 $n$ 为正整数，求级数 $\sum_{k = 1}^{\infty}{\sum_{m = 1}^{n}\frac{n(m - 1)}{(nk + m - 1)(nk + m)}}$ 的和 — 设 $H_{k} = 1 + \frac{1}{2} + \ldots + \frac{1}{k} = \ln k + c + r_{k},$ [《大学数学竞赛指导》 | 级数与不等式]
- 例9.18 $n$ 为正整数，求积分 $\int_{0}^{1}\left( \left\lbrack \frac{n}{x} \right\rbrack - n\left\lbrack \frac{1}{x} \right\rbrack \right)dx — $$\begin{aligned} [《大学数学竞赛指导》 | 级数与不等式]
- 例9.19 利用函数 $\cos ax( - \pi \leq x \leq \pi)$ 的傅里叶展开式 — 明： [《大学数学竞赛指导》 | 级数与不等式]
- 例 9.20 设 $f(x)$ 在 $( - \infty, + \infty)$ 上连续可导，且 $\sup_{- \infty < x < + \infty}|e^{- x^{2}}f'(x)| < + \infty$ — 明： $\sup_{- \infty < x < + \infty}|xe^{- x^{2}}f(x)| < + \infty$ . [《大学数学竞赛指导》 | 级数与不等式]

---
*字符数: 11515 | 切片: zhidao_vol1_ch008_p2*
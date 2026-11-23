# 卡片: puheping_vol2_ch005_p8
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p8
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId168.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\frac{1}{2}(\sqrt{K - 1} + \sqrt{K}) < \int_{K - 1}^{K}\sqrt{x}dx$
- $$
\begin{aligned}
\sqrt{1} + \sqrt{2} + \ldots + \sqrt{n} & = \frac{1}{2}(\sqrt{0} + \sqrt{1}) + \frac{1}{2}(\sqrt{1} + \sqrt{2}) + \ldots + \frac{1}{2}(\sqrt{n - 1} + \sqrt{n}) + \frac{1}{2}\sqrt{n} \\
 & < \int_{0}^{n}\sqrt{x}dx + \frac{1}{2}\sqrt{n} = \frac{4n + 3}{6}\sqrt{n}
\end{aligned}
$$
- $$
\begin{matrix}
\lim_{n \rightarrow \infty}\int_{0}^{\infty}xe^{- x^{2}/2}\sum_{k = 0}^{n}\frac{x^{2k}}{2^{2k}(k!)^{2}}dx = \sum_{k = 0}^{n}{\int_{0}^{\infty}\frac{x^{2k + 1}e^{- x^{2}/2}}{2^{2k}(k!)^{2}}}dx \\
\int_{0}^{\infty}x^{2k + 1}e^{- x^{2}/2}dx = 2k\int_{0}^{\infty}x^{2k - 1}e^{- x^{2}/2}dx
\end{matrix}
$$
- $\int_{0}^{+ \infty}x^{2k + 1}e^{- x^{2}/2}dx = 2^{k}k!\int_{0}^{+ \infty}xe^{- x^{2}/2}dx = 2^{k}k!\lbrack - e^{- x^{2}/2}\rbrack_{0}^{+ \infty} = 2^{k}k!$
- $\sum_{k = 0}^{\infty}(2^{k}k!)^{- 1} = \sqrt{e}$
- $\int_{0}^{\infty}x^{2k + 1}e^{- x^{2}/2}dx\overset{x^{2} = 2t}{=}2^{k}\int_{0}^{\infty}t^{k}e^{- t}dt = 2^{k}\Gamma(k + 1) = 2^{k}k!$
- $$
\begin{aligned}
\int_{1}^{b}\sin x\sin x^{2}dx & = \int_{1}^{b}\frac{\sin x}{x}d\left( - \frac{\cos x^{2}}{2} \right) \\
 & = \left( \frac{\sin x}{x} \right)\left( \frac{- \cos x^{2}}{2} \right)|_{1}^{b} - \int_{1}^{b}\left( \frac{- \cos x^{2}}{2} \right)\left( \frac{- \sin x}{x^{2}} + \frac{\cos x}{x} \right)dx \\
 & = \left( \frac{\sin x}{x} \right)\left( \frac{- \cos x^{2}}{2} \right)|_{1}^{b} - \int_{1}^{b}\frac{\cos x^{2}\sin x}{2x^{2}}dx + \int_{1}^{b}\frac{\cos x^{2}\cos x}{2x}dx \\
 & = \left( \frac{\sin x}{x} \right)\left( \frac{- \cos x^{2}}{2} \right)|_{1}^{b} - \int_{1}^{b}\frac{\cos x^{2}\sin x}{2x^{2}}dx + \frac{\cos x}{2x^{2}}\left( \frac{\sin x^{2}}{2} \right)|_{1}^{b} - \\
 & \int_{1}^{b}\left( \frac{\sin x^{2}}{2} \right)\left\lbrack \frac{1}{2}\left( \frac{- \sin x}{x^{2}} - \frac{2\cos x}{x^{3}} \right) \right\rbrack dx
\end{aligned}
$$
- $\int_{0}^{\infty}u^{n}e^{- u}du > 2\int_{0}^{n}u^{n}e^{- u}du\quad\text{即}\quad\int_{n}^{\infty}u^{n}e^{- u}du > \int_{0}^{n}u^{n}e^{- u}du$
- $\int_{0}^{\infty}(n + h)^{n}e^{- (n + h)}dh > \int_{0}^{n}(n - h)^{n}e^{- (n - h)}dh,\text{即}\int_{0}^{\infty}(n + h)^{n}e^{- h}dh > \int_{0}^{n}(n - h)^{n}e^{h}dh$
- $\frac{dg}{dh} = \frac{n}{n + h} + \frac{n}{n - h} - 2 = \frac{2n^{2}}{n^{2} - h^{2}} - 2 > 0$
- $$
\begin{aligned}
\int_{- d}^{d}\lbrack f(x) - ( - g(x))\rbrack dx & = \int_{- d}^{d}\lbrack f(x) + g(x)\rbrack dx = \int_{- d}^{d}f(x)dx + \int_{d}^{- d}g( - t)d( - t) \\
 & = \int_{- d}^{d}\lbrack f(x) + g( - x)\rbrack dx < \int_{- d}^{d}\sqrt{1 - 4x^{2}}dx < \int_{- \frac{1}{2}}^{\frac{1}{2}}\sqrt{1 - 4x^{2}}dx = \frac{\pi}{4}
\end{aligned}
$$
- $g(x) = \frac{\int_{0}^{x}tf(t)dt}{\int_{0}^{x}f(t)dt},x \neq 0$
- $$
\begin{matrix}
F(x)g(x) = \int_{0}^{x}tf(t)dt \\
F'(x)g(x) + F(x)g'(x) = xf(x) = xF'(x) \\
F'(x) = \frac{g'(x)}{x - g(x)}F(x)
\end{matrix}
$$
- $\psi(x) = \int_{0}^{x}\frac{g'(t)}{t - g(x)}dt = \int_{0}^{x}\frac{dt}{t - g(t)} - \ln(x - g(x))$
- $F(x) = \frac{A}{x - g(x)}\exp\int_{0}^{x}\frac{dt}{t - g(t)}$
- $f(x) = A\frac{g'(x)}{(x - g(x))^{2}}\exp\int_{0}^{x}\frac{dt}{t - g(t)}$
- $f(x) = \frac{- Ag'(x)}{(x - g(x))^{2}}\exp\int_{0}^{x}\frac{dt}{t - g(t)}$
- $V = \int_{- h/2}^{h/2}\left( a_{0}z^{3} + a_{1}z^{2} + a_{2}z + a_{3} \right)dz = \frac{a_{1}h^{3}}{12} + a_{3}h$
- $B_{1} = \frac{a_{0}h^{3}}{8} + \frac{a_{1}h^{2}}{4} + \frac{a_{2}h}{2} + a_{3},\quad B_{2} = - \frac{a_{0}h^{3}}{8} + \frac{a_{1}h^{2}}{4} - \frac{a_{2}h}{2} + a_{3},\quad M = a_{3}$
- $\frac{1}{6}h\left( \frac{a_{1}h^{2}}{2} + 6a_{3} \right) = \frac{a_{1}h^{3}}{12} + a_{3}h = V$

## 二级结论与解题套路
- 19. 解 被积函数乘积中的第一部分为 $xe^{- x^{2}/2}$ ，且对任何 $x \geq 0$ ，其值都大于等于 0，所以由单调收敛定理得，所求积分等于
- 注：上面的积分也可以利用 $\Gamma$ 函数来计算，即
- 注：泰勒公式的积分余项形式为： $f(x) = \sum_{k = 0}^{n}\frac{f^{(k)}(x_{0})}{k!} + \frac{1}{n!}\int_{x_{0}}^{x}(x - t)^{n}f^{(n + 1)}(t)\, dt$ ．这可由 $f(x) - f(x_{0}) = - \int_{x_{0}}^{x}f'(t)\, d(x - t)$ 逐次作分部积分得到.

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11719 | 切片: puheping_vol2_ch005_p8*
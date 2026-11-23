# 卡片: zhidao_vol1_ch004_p6
来源书名: 《大学数学竞赛指导》
章节: 曲线积分与曲面积分 第3讲
卷/分册: vol1 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
\varphi(x) & = \varphi(0) + \int_{0}^{x}\frac{1}{1 + t^{3}}dt = \int_{0}^{x}\frac{1 - t^{2} + t^{2}}{1 + t^{3}}dt = \frac{1}{3}\int_{0}^{x}\frac{d(1 + t^{3})}{1 + t^{3}} + \int_{0}^{x}\frac{1 - t}{t^{2} - t + 1}dt \\
 & = \frac{1}{3}\ln(1 + x^{3}) - \frac{1}{2}\int_{0}^{x}\frac{2t - 1}{t^{2} - t + 1}dt + \frac{1}{2}\int_{0}^{x}\frac{1}{\left( t - \frac{1}{2} \right)^{2} + \frac{3}{4}}dt \\
 & = \frac{1}{3}\ln(1 + x^{3}) - \frac{1}{2}\ln(x^{2} - x + 1) + \frac{1}{\sqrt{3}}\arctan\frac{2x - 1}{\sqrt{3}} + \frac{\pi}{6\sqrt{3}},
\end{aligned}
$$
- $$
S(x) = \left\{ \begin{matrix}
\frac{1}{3}\ln(1 + x^{3}) - \frac{1}{2}\ln(x^{2} - x + 1) & \\
 + \frac{1}{\sqrt{3}}\arctan\frac{2x - 1}{\sqrt{3}} + \frac{3\pi}{\sqrt{3}}, & - 1 < x \leq 1,x \neq 0, \\
1, & x = 0.
\end{matrix} \right.\
$$
- $S'(x) = \sum_{n = 1}^{\infty}\frac{x^{4n - 1}}{(4n - 1)!},\quad S^{''}(x) = \sum_{n = 1}^{\infty}\frac{x^{4n - 2}}{(4n - 2)!},$
- $S^{'''}(x) = \sum_{n = 1}^{\infty}\frac{x^{4n - 3}}{(4n - 3)!},\quad S^{(4)}(x) = \sum_{n = 1}^{\infty}\frac{x^{4n - 4}}{(4n - 4)!}.$
- $S(x) = C_{1}e^{x} + C_{2}e^{- x} + C_{3}\cos x + C_{4}\sin x.$
- $S(x) = \frac{e^{x} + e^{- x}}{4} + \frac{1}{2}\cos x.$
- $f(x) - f(0) = - 2\sum_{n = 0}^{\infty}{\int_{0}^{x}(} - 1)^{n}4^{n}t^{2n}dt = - 2\sum_{n = 0}^{\infty}\frac{( - 1)^{n}4^{n}}{2n + 1}x^{2n},$
- $f(x) = \frac{\pi}{4} - 2\sum_{n = 0}^{\infty}\frac{( - 1)^{n}4^{n}}{2n + 1}x^{2n}, - \frac{1}{2} < x < \frac{1}{2}.$
- $f(x) = \frac{\pi}{4} - 2\sum_{n = 0}^{\infty}\frac{( - 1)^{n}4^{n}}{2n + 1}x^{2n},\quad - \frac{1}{2} < x \leq \frac{1}{2}.$
- $\mid a_{n} \mid \leq \int_{n}^{n + 1}\frac{1}{x^{p} + 1}dx \leq \frac{1}{n^{p}},$
- $\int_{a}^{b}f(x)g(x)dx = f(\xi)\int_{a}^{b}g(x)dx.$
- $$
\begin{aligned}
a_{n} & = \int_{n}^{n + 1}\frac{\sin\pi x}{x^{p} + 1}dx = - \left. \ \frac{1}{\pi}\frac{\cos\pi x}{x^{p} + 1} \right|_{n}^{n + 1} - \frac{1}{\pi}\int_{n}^{n + 1}\frac{px^{p - 1}\cos\pi x}{(x^{p} + 1)^{2}}dx \\
 & = \frac{( - 1)^{n}}{\pi}\left\lbrack \frac{1}{n^{p} + 1} + \frac{1}{(n + 1)^{p} + 1} \right\rbrack - \frac{1}{\pi}\int_{n}^{n + 1}\frac{px^{p - 1}\cos\pi x}{(x^{p} + 1)^{2}}dx,
\end{aligned}
$$
- $\mid b_{n} \mid \leq \int_{n}^{n + 1}\frac{px^{p - 1}}{(x^{p} + 1)^{2}}dx = \frac{1}{n^{p} + 1} - \frac{1}{(n + 1)^{p} + 1} = \frac{n^{p}\left\lbrack \left( 1 + \frac{1}{n} \right)^{p} - 1 \right\rbrack}{(n^{p} + 1)\lbrack(n + 1)^{p} + 1\rbrack},$
- $\mid b_{n} \mid \leq \frac{n^{p} \cdot \frac{1}{n}}{(n^{p} + 1)\lbrack(n + 1)^{p} + 1\rbrack} < \frac{1}{n\lbrack(n + 1)^{p} + 1\rbrack} < \frac{1}{n^{1 + p}}.$
- $$
\begin{aligned}
S(x) & = \sum_{n = 2}^{\infty}\frac{a_{n}}{n^{2} - 1}x^{n} = \sqrt{2}\sum_{n = 2}^{\infty}\left( \frac{1}{n - 1} + \frac{1}{n + 1} \right)x^{n} \\
 & = \sqrt{2}\left( x\sum_{n = 1}^{\infty}\frac{x^{n}}{n} + \frac{1}{x}\sum_{n = 3}^{\infty}\frac{x^{n}}{n} \right),
\end{aligned}
$$
- $$
\begin{aligned}
S(x) & = \sqrt{2}\left\lbrack - x\ln(1 - x) - \frac{1}{x}\left( - \ln(1 - x) - x - \frac{x^{2}}{2} \right) \right\rbrack \\
 & = \sqrt{2}\left( \frac{1 - x^{2}}{x}\ln(1 - x) + 1 + \frac{x}{2} \right),
\end{aligned}
$$
- $a_{0} = \frac{1}{\pi}\int_{0}^{2\pi}e^{\alpha x}dx = \frac{1}{\alpha\pi}(e^{2\pi\alpha} - 1),$
- $a_{n} = \frac{1}{\pi}\int_{0}^{2\pi}e^{\alpha x}\cos nxdx = \frac{e^{2\pi\alpha} - 1}{\pi} \cdot \frac{\alpha}{\alpha^{2} + n^{2}},\quad n = 1,2,\ldots,$
- $b_{n} = \frac{1}{\pi}\int_{0}^{2\pi}e^{\alpha x}\sin nxdx = - \frac{e^{2\pi\alpha} - 1}{\pi} \cdot \frac{n}{\alpha^{2} + n^{2}},\quad n = 1,2,\ldots,$
- $e^{\alpha x} = \frac{e^{2\pi\alpha} - 1}{\pi}\left\lbrack \frac{1}{2\alpha} + \sum_{n = 1}^{\infty}\frac{\alpha\cos nx - n\sin nx}{\alpha^{2} + n^{2}} \right\rbrack,\quad 0 < x < 2\pi.$

## 二级结论与解题套路
- (2) 当 $0 < p \leq 1$ 时，由广义积分中值定理知
- 注（1）广义积分中值定理：设 $f(x),g(x)$ 在区间 $\lbrack a,b\rbrack$ 上都连续且 $g(x)$ 不变号，则在 $\lbrack a,b\rbrack$ 上至少存在一点 $\xi$ ，使得
- 因此，由狄利克雷(Dirichlet)收敛定理知
- 令 $\alpha = 1,x = 0$ ，由狄利克雷收敛定理知

## 典型例题一句话思路索引 (书名 | 章节)
- 例4.18 求幂级数 $\sum_{n = 0}^{\infty}\frac{x^{4n}}{(4n)!}$ 的和函数 $S(x)$ — 因为 $\lim_{n \rightarrow \infty}\left| \frac{u_{n + 1}(x)}{u_{n}(x)} \right| = \lim_{n \rightarrow \infty}\left| \frac{x^{4}}{(4n + 4)(4n + 3)(4n + 2)( [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例4.19 将函数 $f(x) = \arctan\frac{1 - 2x}{1 + 2x}$ 展开成 $x$ 的幂级数，并求级数 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2n + 1}$ 的和 — 因 $f'(x) = - \frac{2}{1 + 4x^{2}} = - 2\sum_{n = 0}^{\infty}( - 1)^{n}4^{n}x^{2n}, - \frac{1}{2} < x < \frac{1}{2}$ ，且 $f(0) = \frac{\pi}{4}$ ， [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.20 设 $a_{n} = \int_{n}^{n + 1}\frac{\sin\pi x}{x^{p} + 1}dx,n = 1,2,\cdots$ ，其中 p 为正数， — 明： [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.21 设函数 $F(x)$ 是函数 $f(x)$ 的一个原函数，且 $F(0) = 1$ ， $F(x)f(x) = \cos 2x,a_{n} = \int_{0}^{n\pi}|f(x)|dx,n = 1,2,\cdots$ — $F'(x) = f(x),F(x)F'(x) = \cos 2x,\int F(x)F'(x)dx = \int\cos 2xdx,$ $F^{2}(x) = \sin 2x + C$ ，由 $F(0) = 1$ 知 $C = 1,F(x) = \sqrt{1 + \sin 2x} = |\cos [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例4.22 设函数 $f(x)$ 是以 $2\pi$ 为周期的周期函数，且 $f(x) = e^{\alpha x}$ ( $0 \leq x < 2\pi$ ), 其中 $\alpha \neq 0$ — $$a_{0} = \frac{1}{\pi}\int_{0}^{2\pi}e^{\alpha x}dx = \frac{1}{\alpha\pi}(e^{2\pi\alpha} - 1),$$ [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]

---
*字符数: 7957 | 切片: zhidao_vol1_ch004_p6*
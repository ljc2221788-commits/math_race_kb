chars=7885 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 曲线积分与曲面积分 第3讲 | part=6/6
$$\begin{aligned}
\varphi(x) & = \varphi(0) + \int_{0}^{x}\frac{1}{1 + t^{3}}dt = \int_{0}^{x}\frac{1 - t^{2} + t^{2}}{1 + t^{3}}dt = \frac{1}{3}\int_{0}^{x}\frac{d(1 + t^{3})}{1 + t^{3}} + \int_{0}^{x}\frac{1 - t}{t^{2} - t + 1}dt \\
 & = \frac{1}{3}\ln(1 + x^{3}) - \frac{1}{2}\int_{0}^{x}\frac{2t - 1}{t^{2} - t + 1}dt + \frac{1}{2}\int_{0}^{x}\frac{1}{\left( t - \frac{1}{2} \right)^{2} + \frac{3}{4}}dt \\
 & = \frac{1}{3}\ln(1 + x^{3}) - \frac{1}{2}\ln(x^{2} - x + 1) + \frac{1}{\sqrt{3}}\arctan\frac{2x - 1}{\sqrt{3}} + \frac{\pi}{6\sqrt{3}},
\end{aligned}$$

于是，

$$S(x) = \left\{ \begin{matrix}
\frac{1}{3}\ln(1 + x^{3}) - \frac{1}{2}\ln(x^{2} - x + 1) & \\
 + \frac{1}{\sqrt{3}}\arctan\frac{2x - 1}{\sqrt{3}} + \frac{3\pi}{\sqrt{3}}, & - 1 < x \leq 1,x \neq 0, \\
1, & x = 0.
\end{matrix} \right.\ $$

令 $x = 1$ 得 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{3n + 1} = \frac{1}{3}\ln 2 + \frac{\pi}{3\sqrt{3}}$ .

例4.18 求幂级数 $\sum_{n = 0}^{\infty}\frac{x^{4n}}{(4n)!}$ 的和函数 $S(x)$ .

解 因为 $\lim_{n \rightarrow \infty}\left| \frac{u_{n + 1}(x)}{u_{n}(x)} \right| = \lim_{n \rightarrow \infty}\left| \frac{x^{4}}{(4n + 4)(4n + 3)(4n + 2)(4n + 1)} \right| = 0,$

所以该幂级数的收敛域为 $( - \infty, + \infty)$ .

由 $S(x) = \sum_{n = 0}^{\infty}\frac{x^{4n}}{(4n)!}$ 逐项求导 4 次，依次得

$$S'(x) = \sum_{n = 1}^{\infty}\frac{x^{4n - 1}}{(4n - 1)!},\quad S^{''}(x) = \sum_{n = 1}^{\infty}\frac{x^{4n - 2}}{(4n - 2)!},$$

$$S^{'''}(x) = \sum_{n = 1}^{\infty}\frac{x^{4n - 3}}{(4n - 3)!},\quad S^{(4)}(x) = \sum_{n = 1}^{\infty}\frac{x^{4n - 4}}{(4n - 4)!}.$$

整理得 $S^{(4)}(x) - S(x) = 0$ .解此四阶常系数齐次线性微分方程得

$$S(x) = C_{1}e^{x} + C_{2}e^{- x} + C_{3}\cos x + C_{4}\sin x.$$

代入初始条件 $S(0) = 1,S'(0) = S''(0) = S'''(0) = 0$ 得 $C_{1} = C_{2} = \frac{1}{4},C_{3} = \frac{1}{2},C_{4} = 0$ ，所以

$$S(x) = \frac{e^{x} + e^{- x}}{4} + \frac{1}{2}\cos x.$$

例4.19 将函数 $f(x) = \arctan\frac{1 - 2x}{1 + 2x}$ 展开成 $x$ 的幂级数，并求级数 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2n + 1}$ 的和.

解 因 $f'(x) = - \frac{2}{1 + 4x^{2}} = - 2\sum_{n = 0}^{\infty}( - 1)^{n}4^{n}x^{2n}, - \frac{1}{2} < x < \frac{1}{2}$ ，且 $f(0) = \frac{\pi}{4}$ ，

逐项积分得

$$f(x) - f(0) = - 2\sum_{n = 0}^{\infty}{\int_{0}^{x}(} - 1)^{n}4^{n}t^{2n}dt = - 2\sum_{n = 0}^{\infty}\frac{( - 1)^{n}4^{n}}{2n + 1}x^{2n},$$

整理，得

$$f(x) = \frac{\pi}{4} - 2\sum_{n = 0}^{\infty}\frac{( - 1)^{n}4^{n}}{2n + 1}x^{2n}, - \frac{1}{2} < x < \frac{1}{2}.$$

因为 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2n + 1}$ 收敛, 函数 $f(x)$ 在 $x = \frac{1}{2}$ 处连续, 所以上式右端幂级数在 $x = \frac{1}{2}$ 处收敛, 所以, 有

$$f(x) = \frac{\pi}{4} - 2\sum_{n = 0}^{\infty}\frac{( - 1)^{n}4^{n}}{2n + 1}x^{2n},\quad - \frac{1}{2} < x \leq \frac{1}{2}.$$

在上述展开式中令 $x = \frac{1}{2}$ , 得 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2n + 1} = \frac{\pi}{4}$ .

例 4.20 设 $a_{n} = \int_{n}^{n + 1}\frac{\sin\pi x}{x^{p} + 1}dx,n = 1,2,\cdots$ ，其中 p 为正数，证明：

(1) 当 $p > 1$ 时, 级数 $\sum_{n = 0}^{\infty}a_{n}$ 绝对收敛; (2) 当 $0 < p \leq 1$ 时, 级数 $\sum_{n = 0}^{\infty}a_{n}$ 收敛.

证 (1) 当 $p > 1$ 时, 有

$$\mid a_{n} \mid \leq \int_{n}^{n + 1}\frac{1}{x^{p} + 1}dx \leq \frac{1}{n^{p}},$$

由于级数 $\sum_{n = 0}^{\infty}\frac{1}{n^{p}}$ 收敛, 所以级数 $\sum_{n = 0}^{\infty}a_{n}$ 绝对收敛.

(2) 当 $0 < p \leq 1$ 时，由广义积分中值定理知

$a_{n} = \int_{n}^{n + 1}\frac{\sin\pi x}{x^{p} + 1}dx = \frac{1}{\xi_{n}^{p} + 1}\int_{n}^{n + 1}\sin\pi xdx = \frac{2( - 1)^{n}}{\pi(\xi_{n}^{p} + 1)},$ 其中 $n < \xi_{n} < n + 1$ 因此级数 $\sum_{n = 0}^{\infty}a_{n}$ 为交错级数.

记 $a_{n} = ( - 1)^{n}b_{n},n = 1,2,\ldots$ ，则 $0 < b_{n + 1} = \frac{2}{\pi(\xi_{n + 1}^{p} + 1)} < \frac{2}{\pi(\xi_{n}^{p} + 1)} = b_{n}$ ，所以 $\{ b_{n}\}$ 单调递减；又 $0 < b_{n} < \frac{2}{\pi(n^{p} + 1)}$ ，所以 $\lim_{n \rightarrow \infty}b_{n} = 0$ 。

于是，由莱布尼茨判别法知级数 $\sum_{n = 0}^{\infty}a_{n}$ 收敛.

注（1）广义积分中值定理：设 $f(x),g(x)$ 在区间 $\lbrack a,b\rbrack$ 上都连续且 $g(x)$ 不变号，则在 $\lbrack a,b\rbrack$ 上至少存在一点 $\xi$ ，使得

$$\int_{a}^{b}f(x)g(x)dx = f(\xi)\int_{a}^{b}g(x)dx.$$

(2) 利用分部积分可以得到关于 $0 < p \leq 1$ 的另一证明. 因为

$$\begin{aligned}
a_{n} & = \int_{n}^{n + 1}\frac{\sin\pi x}{x^{p} + 1}dx = - \left. \ \frac{1}{\pi}\frac{\cos\pi x}{x^{p} + 1} \right|_{n}^{n + 1} - \frac{1}{\pi}\int_{n}^{n + 1}\frac{px^{p - 1}\cos\pi x}{(x^{p} + 1)^{2}}dx \\
 & = \frac{( - 1)^{n}}{\pi}\left\lbrack \frac{1}{n^{p} + 1} + \frac{1}{(n + 1)^{p} + 1} \right\rbrack - \frac{1}{\pi}\int_{n}^{n + 1}\frac{px^{p - 1}\cos\pi x}{(x^{p} + 1)^{2}}dx,
\end{aligned}$$

记 $b_{n} = \int_{n}^{n + 1}\frac{px^{p - 1}\cos\pi x}{(x^{p} + 1)^{2}}dx,n = 1,2,\cdots$ ，则

$$\mid b_{n} \mid \leq \int_{n}^{n + 1}\frac{px^{p - 1}}{(x^{p} + 1)^{2}}dx = \frac{1}{n^{p} + 1} - \frac{1}{(n + 1)^{p} + 1} = \frac{n^{p}\left\lbrack \left( 1 + \frac{1}{n} \right)^{p} - 1 \right\rbrack}{(n^{p} + 1)\lbrack(n + 1)^{p} + 1\rbrack},$$

进一步，有

$$\mid b_{n} \mid \leq \frac{n^{p} \cdot \frac{1}{n}}{(n^{p} + 1)\lbrack(n + 1)^{p} + 1\rbrack} < \frac{1}{n\lbrack(n + 1)^{p} + 1\rbrack} < \frac{1}{n^{1 + p}}.$$

所以，由比较判别法知，级数 $\sum_{n = 0}^{\infty}b_{n}$ 绝对收敛，又 $\sum_{n = 1}^{\infty}( - 1)^{n}\left\lbrack \frac{1}{n^{p} + 1} + \frac{1}{(n + 1)^{p} + 1} \right\rbrack$ 条件收敛，因此级数 $\sum_{n = 0}^{\infty}a_{n}$ 条件收敛.

例 4.21 设函数 $F(x)$ 是函数 $f(x)$ 的一个原函数，且 $F(0) = 1$ ， $F(x)f(x) = \cos 2x,a_{n} = \int_{0}^{n\pi}|f(x)|dx,n = 1,2,\cdots$ 。求幂级数 $\sum_{n = 2}^{\infty}\frac{a_{n}}{n^{2} - 1}x^{n}$ 的收敛域与和函数。

解 $F'(x) = f(x),F(x)F'(x) = \cos 2x,\int F(x)F'(x)dx = \int\cos 2xdx,$ $F^{2}(x) = \sin 2x + C$ ，由 $F(0) = 1$ 知 $C = 1,F(x) = \sqrt{1 + \sin 2x} = |\cos x + \sin x|$ ， $|f(x)| = \frac{|\cos 2x|}{|F(x)|} = \frac{|\cos^{2}x - \sin^{2}x|}{|\cos x + \sin x|} = |\cos x - \sin x|,\int_{0}^{\pi}|f(x)|dx =$ $\int_{0}^{\frac{\pi}{4}}(\cos x - \sin x)dx + \int_{\frac{\pi}{4}}^{\pi}(\sin x - \cos x)dx = (\sqrt{2} - 1) + (1 + \sqrt{2}) = 2\sqrt{2}$ . 因为 $|f(x)|$ 的周期为 $\pi$ ，则 $a_{n} = \int_{0}^{n\pi}|f(x)|dx = n\int_{0}^{\pi}|f(x)|dx = 2n\sqrt{2},$ $n = 1,2,\ldots$ ，于是， $\sum_{n = 2}^{\infty}\frac{a_{n}}{n^{2} - 1}x^{n} = 2\sqrt{2}\sum_{n = 2}^{\infty}\frac{n}{n^{2} - 1}x^{n}$ ，其收敛域为\[-1,1).当 $x \neq 0$ 时，有

$$\begin{aligned}
S(x) & = \sum_{n = 2}^{\infty}\frac{a_{n}}{n^{2} - 1}x^{n} = \sqrt{2}\sum_{n = 2}^{\infty}\left( \frac{1}{n - 1} + \frac{1}{n + 1} \right)x^{n} \\
 & = \sqrt{2}\left( x\sum_{n = 1}^{\infty}\frac{x^{n}}{n} + \frac{1}{x}\sum_{n = 3}^{\infty}\frac{x^{n}}{n} \right),
\end{aligned}$$

且 $S(0) = 0$ 又因为 $\sum_{n = 1}^{\infty}\frac{x^{n}}{n} = - \ln(1 - x), - 1 \leq x < 1$ ，故当 $x \neq 0$ 时，

$$\begin{aligned}
S(x) & = \sqrt{2}\left\lbrack - x\ln(1 - x) - \frac{1}{x}\left( - \ln(1 - x) - x - \frac{x^{2}}{2} \right) \right\rbrack \\
 & = \sqrt{2}\left( \frac{1 - x^{2}}{x}\ln(1 - x) + 1 + \frac{x}{2} \right),
\end{aligned}$$

所以， $S(x) = \left\{ \begin{matrix}
 & \sqrt{2}\left( \frac{1 - x^{2}}{x}\ln(1 - x) + 1 + \frac{x}{2} \right), & - 1 \leq x < 1, \\
 & 0, & x = 0.
\end{matrix} \right.\$

例4.22 设函数 $f(x)$ 是以 $2\pi$ 为周期的周期函数，且 $f(x) = e^{\alpha x}$ ( $0 \leq x < 2\pi$ ), 其中 $\alpha \neq 0$ . 试将 $f(x)$ 展开成傅里叶级数，并求数值级数 $\sum_{n = 1}^{\infty}\frac{1}{1 + n^{2}}$

的和.

解

$$a_{0} = \frac{1}{\pi}\int_{0}^{2\pi}e^{\alpha x}dx = \frac{1}{\alpha\pi}(e^{2\pi\alpha} - 1),$$

$$a_{n} = \frac{1}{\pi}\int_{0}^{2\pi}e^{\alpha x}\cos nxdx = \frac{e^{2\pi\alpha} - 1}{\pi} \cdot \frac{\alpha}{\alpha^{2} + n^{2}},\quad n = 1,2,\ldots,$$

$$b_{n} = \frac{1}{\pi}\int_{0}^{2\pi}e^{\alpha x}\sin nxdx = - \frac{e^{2\pi\alpha} - 1}{\pi} \cdot \frac{n}{\alpha^{2} + n^{2}},\quad n = 1,2,\ldots,$$

因此，由狄利克雷(Dirichlet)收敛定理知

$$e^{\alpha x} = \frac{e^{2\pi\alpha} - 1}{\pi}\left\lbrack \frac{1}{2\alpha} + \sum_{n = 1}^{\infty}\frac{\alpha\cos nx - n\sin nx}{\alpha^{2} + n^{2}} \right\rbrack,\quad 0 < x < 2\pi.$$

令 $\alpha = 1,x = 0$ ，由狄利克雷收敛定理知

$$\frac{e^{2\pi} - 1}{\pi}\left\lbrack \frac{1}{2} + \sum_{n = 1}^{\infty}\frac{1}{1 + n^{2}} \right\rbrack = \frac{f(0) + f(2\pi)}{2} = \frac{e^{2\pi} + 1}{2},$$

故

$$\sum_{n = 1}^{\infty}\frac{1}{1 + n^{2}} = \frac{\pi}{2} \cdot \frac{e^{2\pi} + 1}{e^{2\pi} - 1} - \frac{1}{2}.$$
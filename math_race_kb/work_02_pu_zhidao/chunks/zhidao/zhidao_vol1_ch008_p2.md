chars=11449 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 级数与不等式 | part=2/3
$$\mid AB \mid \geq \mid AO \mid - \mid BO \mid = \mid PO \mid - \mid BO \mid = \mid PB \mid ,$$

故

$$\mid AD \mid \geq \mid AB \mid + \mid BC \mid + \mid CD \mid \geq \mid PB \mid + \mid BC \mid + \mid CQ \mid = 2.$$

一般地，过圆心 $O$ 向此曲线作切线 $OP$ ，此时，若此曲线与 $OQ$ 不相交，那么整个曲线位于直径 $PQ$ 的一侧与题设矛盾.

例9.10 设数列 $\{ a_{n}\}$ 由递推关系

$$\begin{matrix}
a_{n} - \frac{a_{n - 1}}{3!} + \frac{a_{n - 2}}{5!} - \ldots + ( - 1)^{n - 1}\frac{a_{1}}{(2n - 1)!} \\
 + ( - 1)^{n}\frac{n}{(2n + 1)!} = 0,\quad n = 1,2,\ldots
\end{matrix}$$

所确定，证明：数列 $\{ a_{n}\}$ 亦满足递推关系

$$a_{1} = \frac{1}{6},\quad a_{1}a_{n - 1} + a_{2}a_{n - 2} + \ldots + a_{1}a_{n - 1} = \left( n + \frac{1}{2} \right)a_{n},\quad n = 2,3,\ldots.$$

证设

$$f(x) = a_{1}x^{2} + a_{2}x^{4} + a_{3}x^{6} + \ldots + a_{n}x^{2n} + \ldots,$$

那么

$$f(x)\frac{\sin x}{x} = \sum_{n = 1}^{\infty}\left\lbrack \sum_{k = 1}^{n}\frac{( - 1)^{n - k}}{(2n - 2k + 1)!}a_{k} \right\rbrack x^{2n} = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{n}{(2n + 1)!}x^{2n}.$$

记

$$g(x) = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{n}{(2n + 1)!}x^{n - 1},$$

于是

$$\int_{0}^{x^{2}}g(t)dt = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{1}{(2n + 1)!}x^{2n} = 1 - \frac{\sin x}{x}.$$

上式两边求导可得

$$g(x^{2}) = \frac{\sin x - x\cos x}{2x^{3}},$$

因而

$$f(x)\frac{\sin x}{x} = x^{2}g(x^{2}) = \frac{\sin x - x\cos x}{2x}.$$

整理后得

$$f(x) = \frac{1}{2}\left( 1 - \frac{x}{\tan x} \right).$$

另一方面，若记

$$h(x) = \sum_{n = 2}^{\infty}\left( n + \frac{1}{2} \right)a_{n}x^{2n},$$

那么

$$\int_{0}^{x}h(t)dt = \sum_{n = 2}^{\infty}\frac{1}{2}a_{n}x^{2n + 1} = \frac{1}{2}x\left( f(x) - \frac{1}{6}x^{2} \right),$$

因而，

$$h(x) = \frac{1}{4}\left( x - \frac{1}{3}x^{3} - \frac{x^{2}}{\tan x} \right)' = \frac{1}{4}\left( 1 - \frac{x}{\tan x} \right)^{2} = f(x)^{2}.$$

最后，注意到 $f(x)^{2} = \sum_{n = 2}^{\infty}{\sum_{k = 1}^{n - 1}a_{k}}a_{n - k}x^{2n}$ ，故

$$a_{1}a_{n - 1} + a_{2}a_{n - 2} + \ldots + a_{1}a_{n - 1} = \left( n + \frac{1}{2} \right)a_{n},\quad n = 2,3,\ldots.$$

注 在下一例中我们将看到

$$\pi^{2n}a_{n} = \zeta(2n) = 1 + \frac{1}{2^{2n}} + \frac{1}{3^{2n}} + \ldots,\quad n = 1,2,\ldots.$$

利用本题所得数列 $\{ a_{n}\}$ 的母函数

$$f(x) = \frac{1}{2}\left( 1 - \frac{x}{\tan x} \right),$$

很快可以得到 $\zeta(2n)$ 与伯努利数 $B_{n}$ 之间的关系

$$\zeta(2n) = \frac{2^{2n - 1}}{(2n)!}\pi^{2n}B_{n}.$$

另外， $y = \frac{1}{2}xf(x)$ 满足里卡蒂(Riccati)方程 $4x^{2}y' = 16y^{2} + x^{4}$

例 9.11 设 $\zeta(n) = 1 + \frac{1}{2^{n}} + \frac{1}{3^{n}} + \cdots(n = 2,3,\cdots)$ . 证明：

$$\frac{\zeta_{2n}}{\pi^{2n}} - \frac{\zeta_{2n - 2}}{3!\pi^{2n - 2}} + \frac{\zeta_{2n - 4}}{5!\pi^{2n - 4}} - \ldots + ( - 1)^{n - 1}\frac{\zeta_{2}}{(2n - 1)!\pi^{2}}$$

$$+ ( - 1)^{n}\frac{n}{(2n + 1)!} = 0,\quad n = 1,2,\ldots.$$

证 由傅里叶级数理论知

$$\frac{\pi - x}{2} = \sum_{k = 1}^{\infty}\frac{\sin kx}{k},\quad 0 < x < 2\pi,$$

积分 $2n$ 次后可得

$$\begin{aligned}
\frac{\pi}{2}\frac{x^{2n}}{(2n)!} - \frac{1}{2}\frac{x^{2n + 1}}{(2n + 1)!} & = \zeta_{2}\frac{x^{2n - 1}}{(2n - 1)!} - \zeta_{4}\frac{x^{2n - 3}}{(2n - 3)!} + \zeta_{6}\frac{x^{2n - 5}}{(2n - 5)!} - \ldots \\
 & + ( - 1)^{n - 1}\zeta_{2n}\frac{x}{1!} + ( - 1)^{n}\sum_{k = 1}^{\infty}\frac{\sin kx}{k^{2n}}.
\end{aligned}$$

将 $x = \pi$ 代入后整理即得

$$\begin{matrix}
\frac{\zeta_{2n}}{\pi^{2n}} - \frac{\zeta_{2n - 2}}{3!\pi^{2n - 2}} + \frac{\zeta_{2n - 4}}{5!\pi^{2n - 4}} - \ldots + ( - 1)^{n - 1}\frac{\zeta_{2}}{(2n - 1)!\pi^{2}} \\
 + ( - 1)^{n}\frac{n}{(2n + 1)!} = 0,\quad n = 1,2,\ldots.
\end{matrix}$$

例9.12 求 $\sum_{n = 1}^{\infty}\frac{1}{(2n + 1)(3n + 1)}$ 的值.

解

$$\begin{aligned}
\sum_{n = 1}^{\infty}\frac{1}{(2n + 1)(3n + 1)} & = \sum_{n = 1}^{\infty}\left( \frac{1}{n + \frac{1}{3}} - \frac{1}{n + \frac{1}{2}} \right) \\
 & = \sum_{n = 1}^{\infty}{\int_{0}^{1}(}x^{n - \frac{2}{3}} - x^{n - \frac{1}{2}})dx = \int_{0}^{1}\frac{x^{\frac{1}{3}} - x^{\frac{1}{2}}}{1 - x}dx \\
 & = \int_{0}^{1}\frac{6t^{7}}{(1 + t)(1 + t + t^{2})(1 - t + t^{2})}dt \\
 & = \int_{0}^{1}\left( 6t^{2} - 6t - \frac{2}{1 + t} + \frac{2 - t}{1 - t + t^{2}} + \frac{3t}{1 + t + t^{2}} \right)dt \\
 & = - \frac{\sqrt{3}\pi}{6} - \frac{3}{2}\ln 3 + 2\ln 2 + 1.
\end{aligned}$$

例9.13 解方程组

$$\left\{ \begin{matrix}
x_{1} + x_{2} = 8, \\
x_{1}y_{1} + x_{2}y_{2} = - 11, \\
x_{1}y_{1}^{2} + x_{2}y_{2}^{2} = 17, \\
x_{1}y_{1}^{3} + x_{2}y_{2}^{3} = - 29.
\end{matrix} \right.\ $$

解设

$$f(t) = \frac{x_{1}}{1 - ty_{1}} + \frac{x_{2}}{1 - ty_{2}},$$

其中， $t$ 为参数，那么

$$f(t) = \sum_{n = 0}^{\infty}\left( x_{1}y_{1}^{n} + x_{2}y_{2}^{n} \right)t^{n} = 8 - 11t + 17t^{2} - 29t^{3} + \ldots.$$

另一方面， $f(t)$ 可以表示为

$$\frac{A_{0} + A_{1}t}{1 + B_{1}t + B_{2}t^{2}}$$

的形式. 由

$$\frac{A_{0} + A_{1}t}{1 + B_{1}t + B_{2}t^{2}} = 8 - 11t + 17t^{2} - 29t^{3} + \ldots$$

可知， $A_{0} = 8,A_{1} = 8B_{1} - 11, - 11B_{1} + 8B_{2} = - 17,17B_{1} - 11B_{2} = 29.$ 解得

$$A_{0} = 8, \cdot A_{1} = 13,B_{1} = 3,B_{2} = 2,$$

因而

$$f(t) = \frac{8 + 13t}{1 + 3t + 2t^{2}} = \frac{5}{1 + 3t} + \frac{3}{1 + 2t},$$

故原方程组的解为

$$(x_{1},x_{2},y_{1},y_{2}) = (5, - 1,3, - 2)\quad\text{或}\quad(x_{1},x_{2},y_{1},y_{2}) = (3, - 2,5, - 1).$$

注 此题的原创属于天才的印度数学家拉马努金(Ramanujan)(1887---1920).

例 9.14 试问 $\alpha$ 取哪些正值时, 级数 $\sum_{n = 1}^{\infty}(2 - e^{\frac{\alpha}{1}})(2 - e^{\frac{\alpha}{2}})\cdots(2 - e^{\frac{\alpha}{n}})$ 收敛?

解 若 $\alpha = k\ln 2,k = 1,2,\cdots$ ，则 $n \geq k$ 时，一般项为 0，故级数收敛；若 $\alpha \neq k\ln 2$ ，设

$$\varphi(x) = 2 - e^{\frac{\alpha}{x}} = 1 - \frac{\alpha}{x} - \frac{1}{2!}\left( \frac{\alpha}{x} \right)^{2} - \ldots,$$

记

$$\ln|\varphi(x)| = - \frac{\alpha}{x} + \psi(x),$$

显然，当 $x \rightarrow \infty$ 时， $\psi(x)$ 与 $x^{- 2}$ 为同级无穷小，于是 $\sum_{k = 1}^{\infty}\psi(k)$ 收敛。又

$$\ln|\varphi(n)| = - \frac{\alpha}{n} + \psi(n),$$

于是有

$$\begin{aligned}
\ln|\varphi(1)\varphi(2)\ldots\varphi(n)| & = - \alpha\left( 1 + \frac{1}{2} + \ldots + \frac{1}{n} \right) + \sum_{k = 1}^{\infty}\psi(k) \\
 & = - \alpha(\ln n + \gamma) + b + \varepsilon_{n},
\end{aligned}$$

这里， $\gamma = \lim_{n \rightarrow \infty}\left( 1 + \frac{1}{2} + \ldots + \frac{1}{n} - \ln n \right)$ 为欧拉常数， $b = \sum_{k = 1}^{\infty}\psi(k),\varepsilon_{n} \rightarrow 0$ ，于是$\ln|\varphi(1)\varphi(2)\cdots\varphi(n)| = - \alpha\ln n + b_{1} + \varepsilon_{n} \Rightarrow |\varphi(1)\varphi(2)\cdots\varphi(n)| = e^{b_{1}}e^{\varepsilon_{n}}n^{- \alpha},$ 从而有， $\alpha > 1$ 时级数收敛， $\alpha \leq 1$ 时级数发散.

例9.15 试证明：级数 $\sum_{n = 2}^{\infty}\frac{\cos(\ln\ln n)}{\ln n}$ 发散.

证 设 $n_{k} = \lbrack e^{e^{2k\pi}}\rbrack$ ，则

$$n_{k} = e^{e^{2k\pi}} - r_{k},\quad 0 \leq r_{k} < 1,$$

$$\ln n_{k} = {lne}^{e^{2k\pi}} + \ln(1 - r_{k}e^{- e^{2k\pi}}) = e^{2k\pi} + \ln(1 - r_{k}e^{- e^{2k\pi}}),$$

$$\ln\ln n_{k} = 2k\pi + \varepsilon_{k},\varepsilon_{k} \rightarrow 0,\quad k \rightarrow \infty,$$

于是存在 $k_{0}$ ，使得 $k \geq k_{0}$ 时有 $\left| \varepsilon_{k} \right| < \frac{\pi}{6}$ ，知 $\cos\ln\ln n_{k} > \frac{\sqrt{3}}{2}$ .对 $0 \leq m \leq n_{k}$

$$\begin{aligned}
\ln\ln(n_{k} + m) & = \ln\left( \ln n_{k} + \ln\left( 1 + \frac{m}{n_{k}} \right) \right) = \dot{\ln\ln n_{k}}\left( 1 + \frac{1}{\ln n_{k}}\ln\left( 1 + \frac{m}{n_{k}} \right) \right) \\
 & = \ln\ln n_{k} + \ln\left( 1 + \frac{1}{\ln n_{k}}\ln\left( 1 + \frac{m}{n_{k}} \right) \right) = 2k\pi + \varepsilon_{k} + \eta_{k},
\end{aligned}$$

注意到 $\frac{m}{n_{k}} \leq 1$ ，于是有

$$\eta_{k} \leq \ln\left( 1 + \frac{\ln 2}{\ln n_{k}} \right) \rightarrow 0,\quad k \rightarrow \infty,$$

$\exists k_{1}$ ，使得 $k \geq k_{1}$ 时，有 $\left| \eta_{k} \right| < \frac{\pi}{6}$ ，

$$\ln\ln(n_{k} + m) > \cos\frac{\pi}{3} = \frac{1}{2},0 \leq m \leq n_{k},$$

$$\sum_{n = n_{k} + 1}^{2n_{k}}\frac{\cos\ln\ln n}{\ln n} \geq \frac{1}{2}\sum_{n = n_{k} + 1}^{2n_{k}}\frac{1}{\ln n} \geq \frac{1}{2}\frac{n_{k}}{\ln 2n_{k}} \rightarrow \infty,\quad k \rightarrow \infty,$$

故级数 $\sum_{n = 2}^{\infty}\frac{\cos(\ln\ln n)}{\ln n}$ 发散.

例9.16 设 $S_{n} = \sum_{k = 1}^{n}\frac{( - 1)^{k - 1}}{k},S_{n} \rightarrow S$ , 求 $\sum_{n = 1}^{\infty}(S - S_{n})$ 的值.

解 $S - S_{n} = \sum_{k = n + 1}^{\infty}\frac{( - 1)^{k - 1}}{k} = \int_{0}^{1}{\sum_{k = n + 1}^{\infty}(} - 1)^{k - 1}x^{k - 1}dx$ $= ( - 1)^{n}\int_{0}^{1}\frac{x^{n}}{1 + x}dx,$

$$\sum_{n = 1}^{m}(S - S_{n}) = \sum_{n = 1}^{m}( - 1)^{n}\int_{0}^{1}\frac{x^{n}}{1 + x}dx = \int_{0}^{1}\frac{- x(1 + ( - 1)^{m - 1}x^{m})}{(1 + x)^{2}}dx$$

$$= \int_{0}^{1}\frac{- x}{(1 + x)^{2}}dx + ( - 1)^{m}\int_{0}^{1}\frac{x^{m + 1}}{(1 + x)^{2}}dx,$$

于是有

$$\left| \sum_{n = 1}^{m}(S - S_{n}) + \int_{0}^{1}\frac{x}{(1 + x)^{2}}dx \right| \leq \frac{1}{m + 2},$$

故

$$\sum_{n = 1}^{\infty}(S - S_{n}) = \int_{0}^{1}\frac{x}{(1 + x)^{2}}dx = - \ln 2 + \frac{1}{2}.$$

例9.17 $n$ 为正整数，求级数 $\sum_{k = 1}^{\infty}{\sum_{m = 1}^{n}\frac{n(m - 1)}{(nk + m - 1)(nk + m)}}$ 的和.

解 设 $H_{k} = 1 + \frac{1}{2} + \ldots + \frac{1}{k} = \ln k + c + r_{k},$

$$\begin{aligned}
S_{N} & = \sum_{k = 1}^{N}{\sum_{m = 1}^{n}\frac{n(m - 1)}{(nk + m - 1)(nk + m)}} \\
 & = \sum_{k = 1}^{N}{\sum_{m = 1}^{n}\left( \frac{n(m - 1)}{nk + m - 1} - \frac{nm}{nk + m} + \frac{n}{nk + m} \right)} \\
 & = \sum_{k = 0}^{N}\left( \sum_{m = 1}^{n - 1}\frac{nm}{nk + m} - \sum_{m = 1}^{n - 1}\frac{nm}{nk + m} - \frac{n}{k + 1} + \sum_{m = 1}^{n}\frac{n}{nk + m} \right) - nH_{n} \\
 & = nH_{n(N + 1)} - nH_{N + 1} - nH_{n} \\
 & = n(\ln n - H_{n}) + nr_{n(N + 1)} - nr_{N} \rightarrow n(\ln n - H_{n}),\quad N \rightarrow \infty,
\end{aligned}$$

故，原式 $= n(\ln n - H_{n})$

例9.18 $n$ 为正整数，求积分 $\int_{0}^{1}\left( \left\lbrack \frac{n}{x} \right\rbrack - n\left\lbrack \frac{1}{x} \right\rbrack \right)dx.$

解

$$\begin{aligned}
\int_{0}^{1}\left( \left\lbrack \frac{n}{x} \right\rbrack - n\left\lbrack \frac{1}{x} \right\rbrack \right)dx & = \sum_{k = 1}^{\infty}{\int_{\frac{1}{k + 1}}^{\frac{1}{k}}\left( \left\lbrack \frac{n}{x} \right\rbrack - n\left\lbrack \frac{1}{x} \right\rbrack \right)}dx \\
 & = \sum_{k = 1}^{\infty}{\sum_{m = 1}^{n}{\int_{\frac{1}{k + \frac{m}{n}}}^{\frac{1}{k + \frac{m - 1}{n}}}\left( \left\lbrack \frac{n}{x} \right\rbrack - n\left\lbrack \frac{1}{x} \right\rbrack \right)}}dx \\
 & = \sum_{k = 1}^{\infty}{\sum_{m = 1}^{n}\frac{n(m - 1)}{(nk + m - 1)(nk + m)}} \\
 & = n(\ln n - H_{n}).
\end{aligned}$$

例9.19 利用函数 $\cos ax( - \pi \leq x \leq \pi)$ 的傅里叶展开式证明：

$\frac{1}{a^{2}} + \sum_{n = 1}^{\infty}\left\lbrack \frac{1}{(n - a)^{2}} + \frac{1}{(n + a)^{2}} \right\rbrack = \left( \frac{\pi}{\sin a\pi} \right)^{2}$ ，其中 $a$ 不是整数.

证 函数 $\cos ax( - \pi \leq x \leq \pi)$ 的傅里叶展开式为

$$\frac{\pi\cos ax}{2\sin a\pi} = \frac{1}{2a} + \sum_{n = 1}^{\infty}( - 1)^{n}\frac{a\cos nx}{a^{2} - n^{2}},\quad - \pi \leq x \leq \pi.$$

令 $x = \pi$ ，整理得

$$\pi\cot a\pi = \frac{1}{a} + \sum_{n = 1}^{\infty}\left\lbrack \frac{1}{a - n} + \frac{1}{a + n} \right\rbrack,\quad - \pi \leq x \leq \pi.$$

另一方面，由函数 $\cos ax( - \pi \leq x \leq \pi)$ 的傅里叶展开式对应的帕塞瓦尔方程可得

$$\frac{1}{\pi}\int_{- \pi}^{\pi}\left( \frac{\pi\cos ax}{2\sin a\pi} \right)^{2}dx = \frac{1}{2a^{2}} + \sum_{n = 1}^{\infty}\left( \frac{a}{a^{2} - n^{2}} \right)^{2},$$

整理后即得

$$\frac{1}{a^{2}} + \sum_{n = 1}^{\infty}\left\lbrack \frac{1}{(n - a)^{2}} + \frac{1}{(n + a)^{2}} \right\rbrack = \left( \frac{\pi}{\sin a\pi} \right)^{2}.$$

例 9.20 设 $f(x)$ 在 $( - \infty, + \infty)$ 上连续可导，且 $\sup_{- \infty < x < + \infty}|e^{- x^{2}}f'(x)| < + \infty$ . 证明： $\sup_{- \infty < x < + \infty}|xe^{- x^{2}}f(x)| < + \infty$ .

证 因为 $xe^{- x^{2}}f(x)$ 在 $\lbrack - 1,1\rbrack$ 上连续，所以在 $\lbrack - 1,1\rbrack$ 上有界. 只需证明其在 $(1, + \infty)$ 和 $( - \infty, - 1)$ 上有界. 以 $(1, + \infty)$ 为例证明， $( - \infty, - 1)$ 的情形是类似的. 设 $x > 1$ ，则
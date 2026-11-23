chars=11545 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 定积分与重积分 | part=2/4
解 记 $I = \sum_{n = 1}^{10^{9}}n^{- \frac{2}{3}}$ ，则一方面， $I > \int_{1}^{10^{9} + 1}x^{- \frac{2}{3}}dx = 3\lbrack\sqrt[3]{1 + 10^{9}} - 1\rbrack > 3(10^{3} - 1)$ . 另一方面， $I - 1 = \sum_{n = 2}^{10^{9}}n^{- \frac{2}{3}} < \int_{1}^{10^{9}}x^{- \frac{2}{3}}dx = 3x^{\frac{1}{3}}|_{1}^{10^{9}} = 3(10^{3} - 1)$ ，即有 $I < 3(10^{3} - 1) + 1$ .

综上所述， $\lbrack I\rbrack = 3(10^{3} - 1) = 2997.$

例2.16 计算极限 $\lim_{n \rightarrow \infty}\left( \frac{\sqrt{n - 1}}{n} + \frac{\sqrt{2n - 1}}{2n} + \ldots + \frac{\sqrt{n \cdot n - 1}}{n \cdot n} \right).$

解 记 $A_{n} = \sum_{k = 1}^{n}\frac{\sqrt{nk - 1}}{nk}$ . 一方面,

$$\frac{\sqrt{nk - 1}}{nk} < \frac{1}{\sqrt{nk}} = \frac{1}{n\sqrt{\frac{k}{n}}},$$

另一方面，

$$\frac{\sqrt{nk - 1}}{nk} > \frac{\sqrt{nk - k}}{nk} = \sqrt{\frac{n - 1}{n}}\frac{1}{n\sqrt{\frac{k}{n}}},$$

故有

$$\sqrt{\frac{n - 1}{n}}\sum_{k = 1}^{n}\frac{1}{\sqrt{\frac{k}{n}}} < A_{n} = \sum_{k = 1}^{n}\frac{\sqrt{nk - 1}}{nk} < \frac{1}{n}\sum_{k = 1}^{n}\frac{1}{\sqrt{\frac{k}{n}}}.$$

所以 $\lim_{n \rightarrow \infty}A_{n} = \int_{0}^{1}\frac{1}{\sqrt{x}}dx = 2.$

例2.17 求 $\lim_{n \rightarrow \infty}\sum_{j = 1}^{n^{2}}\frac{n}{n^{2} + j^{2}}.$

解 记 $I_{n} = \sum_{j = 1}^{n^{2}}\frac{n}{n^{2} + j^{2}}$ . 一方面,

$$I_{n} \leq \int_{0}^{n^{2}}\frac{dx}{1 + x^{2}} = \arctan n^{2} \rightarrow \frac{\pi}{2},\quad n \rightarrow \infty,$$

另一方面，考虑函数 $f(x) = \frac{1}{1 + x^{2}}$ 在 $\lbrack 0,k\rbrack(n > k)$ 上的积分和，得

$$\sum_{j = 1}^{nk}\frac{1}{1 + \left( \frac{k}{nk}j \right)^{2}}\frac{k}{nk} = \sum_{j = 1}^{nk}\frac{n}{n^{2} + j^{2}} < I_{n},$$

故 $\lim_{n \rightarrow \infty}I_{n} \geq \int_{0}^{k}\frac{dx}{1 + x^{2}} = \arctan k \rightarrow \frac{\pi}{2}(k \rightarrow \infty).$ 因此， $\lim_{n \rightarrow \infty}I_{n} = \frac{\pi}{2}.$

例2.18 设函数 $f(x)$ 在 $\lbrack 0, + \infty)$ 上连续，且 $f(x) = 1 + \frac{1}{x}\int_{1}^{x}f(t)dt,$ 求 $f(x)$ .

解 对等式 $xf(x) - x = \int_{1}^{x}f(t)dt$ 两边求导数，得

$$f(x) + xf'(x) - 1 = f(x),$$

即 $f'(x) = \frac{1}{x}$ ，且 $f(1) = 1$ ，因此有 $f(x) = \ln x + 1.$

例2.19 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上可导，且 $f(0) = 0$ ，又 $f(x)$ 满足关系

$$f'(x)\int_{0}^{1}f(x)dx = 25,$$

求 $f(x)$

解令

$$A = \int_{0}^{1}f(x)dx,$$

则 $f'(x) = \frac{25}{A}$ ，又 $f(0) = 0$ ，所以 $f(x) = \frac{25}{A}x.$ 于是，代入上式有

$$A = \int_{0}^{1}\frac{25}{A}xdx = \frac{25}{2}\frac{1}{A},$$

解得 $A = \pm \frac{5}{\sqrt{2}}$ 因此， $f(x) = \pm 5\sqrt{2}x.$

例2.20 求所有 $(0, + \infty)$ 上的正连续函数 $g(x)$ ，使 $\forall x > 0$ 有

$$\frac{1}{2}\int_{0}^{x}\lbrack g(t)\rbrack^{2}dt = \frac{1}{x}\left( \int_{0}^{x}g(t)dt \right)^{2}.$$

解 对题设等式两边求导并整理得

$$\left( \int_{0}^{x}g(t)dt \right)^{2} - 2xg(x)\int_{0}^{x}g(t)dt + \frac{x^{2}}{2}g^{2}(x) = 0,$$

解得

$$\int_{0}^{x}g(t)dt = \left( 1 \pm \frac{\sqrt{2}}{2} \right)xg(x).$$

再对上式两边求导数得

$$\frac{\mp \sqrt{2}}{2 \pm \sqrt{2}} \cdot \frac{1}{x} = \frac{g'(x)}{g(x)},$$

解得 $g(x) = Cx^{1 - \sqrt{2}}$ 或 $g(x) = Cx^{1 + \sqrt{2}}(x > 0)$ .

例2.21 问：是否存在区间\[0,1\]上连续的正函数 $f(x)$ ，使

$$\int_{0}^{1}f(x)dx = 1,\quad\int_{0}^{1}xf(x)dx = a,\quad\int_{0}^{1}x^{2}f(x)dx = a^{2}$$

成立,其中 a 为常数.

解 一方面，

$$\int_{0}^{1}(x - a)^{2}f(x)dx > 0.$$

另一方面，

$$\int_{0}^{1}(x - a)^{2}f(x)dx = \int_{0}^{1}x^{2}f(x)dx - 2a\int_{0}^{1}xf(x)dx + a^{2}\int_{0}^{1}f(x)dx = 0,$$

因此，满足题意的函数 $f(x)$ 不存在.

例2.22 证明：不等式 $0 < \frac{\pi}{2} - \int_{0}^{\frac{\pi}{2}}\frac{\sin x}{x}\, dx < \frac{\pi^{3}}{144}$ 成立.

证 当 $0 < x < \frac{\pi}{2}$ 时，成立不等式 $x - \frac{x^{3}}{6} < \sin x < x$ ，即 $1 - \frac{x^{2}}{6} < \frac{\sin x}{x} < 1$ ，在 $\left\lbrack 0,\frac{\pi}{2} \right\rbrack$ 上积分得 $\frac{\pi}{2} - \frac{\pi^{3}}{144} < \int_{0}^{\frac{\pi}{2}}\frac{\sin x}{x}dx < \frac{\pi}{2}$ ，整理该式得证.

例2.23 证明：不等式 $\frac{1}{2} - \frac{1}{2e} < \int_{0}^{\infty}e^{- x^{2}}dx < 1 + \frac{1}{2e}$ 成立.

证 $\int_{0}^{\infty}e^{- x^{2}}dx = \int_{0}^{1}e^{- x^{2}}dx + \int_{1}^{\infty}e^{- x^{2}}dx < \int_{0}^{1}dx + \int_{1}^{\infty}xe^{- x^{2}}dx = 1 + \frac{1}{2e}$ ，另外， $\int_{0}^{\infty}e^{- x^{2}}dx > \int_{0}^{1}e^{- x^{2}}dx > \int_{0}^{1}xe^{- x^{2}}dx = \frac{1}{2} - \frac{1}{2e}.$ 得证.

例2.24 设 $f(x)$ 在 $\lbrack 0, + \infty)$ 上连续，且 $\forall a,b > 0$ 满足

$$f\left( \frac{a + b}{2} \right) \leq \frac{1}{2}\lbrack f(a) + f(b)\rbrack.$$

记 $F(x) = \frac{1}{x}\int_{0}^{x}f(t)dt$ ，证明： $\forall a,b > 0$ ，有

$$F\left( \frac{a + b}{2} \right) \leq \frac{1}{2}\lbrack F(a) + F(b)\rbrack.$$

证

$$\begin{aligned}
F\left( \frac{a + b}{2} \right) & = \frac{2}{a + b}\int_{0}^{\frac{a + b}{2}}f(t)dt = \int_{0}^{1}f\left( \frac{a + b}{2}u \right)du \leq \frac{1}{2}\int_{0}^{1}\lbrack f(au) + f(bu)\rbrack du \\
 & = \frac{1}{2}\left\lbrack \frac{1}{a}\int_{0}^{a}f(x)dx + \frac{1}{b}\int_{0}^{b}f(x)dx \right\rbrack = \frac{1}{2}\lbrack F(a) + F(b)\rbrack.
\end{aligned}$$

例2.25 设 $f''(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，且 $f(0) = f(1) = 0$ ，求证：

$$\int_{0}^{1}f(x)dx = \frac{1}{2}\int_{0}^{1}x(x - 1)f^{''}(x)dx;$$

(2) $\left| \int_{0}^{1}f(x)dx \right| \leq \frac{1}{12}\max_{0 \leq x \leq 1}|f''(x)|.$

证 (1)

$$\begin{aligned}
 & \frac{1}{2}\int_{0}^{1}x(x - 1)f^{''}(x)dx = \frac{1}{2}\int_{0}^{1}x(x - 1)df'(x) \\
 & \quad\quad = \frac{1}{2}x(x - 1)f'(x)|_{0}^{1} - \frac{1}{2}\int_{0}^{1}f'(x)(2x - 1)dx \\
 & \quad\quad = - \frac{1}{2}\int_{0}^{1}(2x - 1)df(x) \\
 & \quad\quad = - \frac{1}{2}(2x - 1)f(x)|_{0}^{1} + \int_{0}^{1}f(x)dx.
\end{aligned}$$

由条件 $f(0) = f(1) = 0$ 知结论成立.

(2) 记 $M = \max_{0 \leq x \leq 1}|f''(x)|$ ，则由(1)有

$$\left| \int_{0}^{1}f(x)dx \right| \leq \frac{M}{2}\int_{0}^{1}x(1 - x)dx = \frac{M}{2}\left( \frac{1}{2} - \frac{1}{3} \right) = \frac{M}{12}.$$

例2.26 设 $f(x)$ 在 $\lbrack 0,2\pi\rbrack$ 上具有一阶连续导数，且 $f'(x) \geq 0$ ，求证：对任意自然数 $n$ 有

$$\left| \int_{0}^{2\pi}f(x)\sin nxdx \right| \leq \frac{2}{n}\lbrack f(2\pi) - f(0)\rbrack.$$

证

$$\begin{aligned}
\text{不等式左端} = \left| \frac{1}{n}\int_{0}^{2\pi}f(x)d\cos nx \right| = \left| \frac{1}{n}f(x)\cos nx \right|_{0}^{2\pi} - \frac{1}{n}\int_{0}^{2\pi}f'(x)\cos nxdx| \\
 & \leq \frac{1}{n}\lbrack f(2\pi) - f(0)\rbrack + \frac{1}{n}\int_{0}^{2\pi}f'(x)dx \\
 & = \frac{2}{n}\lbrack f(2\pi) - f(0)\rbrack = \text{右端}.
\end{aligned}$$

例2.27 设 $f(x)$ 为 $\lbrack 0,1\rbrack$ 上的非负连续函数，且 $f^{2}(x) \leq 1 +$ $2\int_{0}^{x}f(t)dt$ ，证明：

$$f(x) \leq 1 + x,\quad x \in \lbrack 0,1\rbrack.$$

证 令 $F(x) = 1 + 2\int_{0}^{x}f(t)dt$ ，则 $f^{2}(x) \leq F(x)$ ，且 $F'(x) = 2f(x) \leq$ $2\sqrt{F(x)}$ ，于是

$$\sqrt{F(x)} - 1 = \int_{0}^{x}\frac{d}{dt}\sqrt{F(t)}dt = \int_{0}^{x}\frac{F'(t)}{2\sqrt{F(t)}}dt \leq \int_{0}^{x}dt = x,$$

因此 $f(x) \leq \sqrt{F(x)} \leq 1 + x.$

例2.28 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上可导， $0 \leq f'(x) \leq 1$ 且 $f(0) = 0$ ，证明：

$$\left( \int_{0}^{1}f(x)dx \right)^{2} \geq \int_{0}^{1}f^{3}(x)dx.$$

证 只需证明一般情形

$$\left( \int_{0}^{x}f(t)dt \right)^{2} \geq \int_{0}^{x}f^{3}(t)dt.$$

令 $F(x) = \left( \int_{0}^{x}f(t)dt \right)^{2} - \int_{0}^{x}f^{3}(t)dt$ ，则

$$F'(x) = 2f(x)\int_{0}^{x}f(t)dt - f^{3}(x) = f(x)\left\lbrack 2\int_{0}^{x}f(t)dt - f^{2}(x) \right\rbrack,$$

再令 $G(x) = 2\int_{0}^{x}f(t)dt - f^{2}(x)$ ，则

$$G'(x) = 2f(x) - 2f(x)f'(x) = 2f(x)\left\lbrack 1 - f'(x) \right\rbrack,$$

由已知条件知 $G(x) \geq 0$ ，从而 $F(x) \geq 0$ .

例2.29 设 $f:\lbrack 0,1\rbrack \rightarrow \mathbb{R}$ 具有二阶连续导数，又设 $f(0) = f(1) = 0$ ，且对一切 $x \in (0,1)$ 有 $f(x) > 0$ ，证明：

$$\int_{0}^{1}\left| \frac{f^{''}(x)}{f(x)} \right|dx > 4.$$

证 记 $M = \max_{0 \leq x \leq 1}f(x)$ , 则存在 $x_{0} \in (0,1)$ 使得 $f(x_{0}) = M$ , 且 $f'(x_{0}) = 0$ . 由微分中值定理, $\exists a,b(a < b)$ 使

$$f'(a) = \frac{f(x_{0}) - f(0)}{x_{0}},\quad f'(b) = \frac{f(1) - f(x_{0})}{1 - x_{0}},$$

于是

$$\begin{aligned}
 & \int_{0}^{1}\left| \frac{f^{''}(x)}{f(x)} \right|dx \geq \int_{a}^{b}\left| \frac{f^{''}(x)}{f(x)} \right|dx \geq \frac{1}{f(x_{0})}|f'(b) - f'(a)| \\
 & \quad\quad = \frac{1}{f(x_{0})}\left| - \frac{f(x_{0})}{1 - x_{0}} - \frac{f(x_{0})}{x_{0}} \right| = \frac{1}{x_{0}(1 - x_{0})} \geq 4.
\end{aligned}$$

例2.30 设 $f(x)$ 在 $\lbrack a,b\rbrack$ 上连续可导， $f(a) = 0$ ，证明：

$$\int_{a}^{b}f^{2}(x)dx \leq \frac{(b - a)^{2}}{2}\int_{a}^{b}|f'(x)|^{2}dx.$$

证 因 $f(a) = 0$ ，则 $f(x) = \int_{a}^{x}f'(x)dx$ . 故

$$\mid f(x) \mid^{2} \leq (x - a)\int_{a}^{b} \mid f'(x) \mid^{2}dx,$$

积分得

$$\int_{a}^{b}|f(x)|^{2}dx \leq \frac{(b - a)^{2}}{2}\int_{a}^{b}|f'(x)|^{2}dx.$$

得证.

例2.31 试证： $2\int_{a}^{b}|\sin x|dx\int_{a}^{b}|\cos x|dx \leq (b - a)^{2}.$

证 左端 $\leq \left\lbrack \int_{a}^{b}|\sin x|dx \right\rbrack^{2} + \left\lbrack \int_{a}^{b}|\cos x|dx \right\rbrack^{2} \leq (b - a)\int_{a}^{b}(\sin^{2}x +$ $\cos^{2}x)dx = (b - a)^{2}.$

例2.32 设 $f$ 为 $\lbrack 0,1\rbrack$ 上的正连续函数，证明：

$$1 \leq \int_{0}^{1}\frac{dx}{f(x)}\int_{0}^{1}f(x)dx \leq \frac{(m + M)^{2}}{4mM},$$

其中 M 和 m 为 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上的最大值和最小值.

证 一方面，

$$1 = \left\lbrack \int_{0}^{1}\frac{1}{\sqrt{f(x)}}\sqrt{f(x)}dx \right\rbrack^{2} \leq \int_{0}^{1}\frac{dx}{f(x)}\int_{0}^{1}f(x)dx.$$

另一方面，由

$$\int_{0}^{1}\left\lbrack f(x) - m \right\rbrack\left\lbrack \frac{1}{f(x)} - \frac{1}{M} \right\rbrack dx \geq 0,$$

有

$$\int_{0}^{1}\left\lbrack \frac{f(x)}{M} + \frac{m}{f(x)} \right\rbrack dx \leq 1 + \frac{m}{M},$$

即

$$\frac{1}{M}\int_{0}^{1}f(x)dx + m\int_{0}^{1}\frac{dx}{f(x)} \leq \frac{m + M}{M}.$$

而上式左端 $\geq 2\sqrt{\frac{m}{M}\int_{0}^{1}f(x)dx\int_{0}^{1}\frac{dx}{f(x)}}$ ，因此有

$$\frac{m}{M}\int_{0}^{1}f(x)dx\int_{0}^{1}\frac{dx}{f(x)} \leq \frac{(m + M)^{2}}{4M^{2}}.$$

例2.33 设 $|a| \leq 1$ ，求 $I(a) = \int_{- 1}^{1}|x - a|e^{x}dx$ 的最大值.

$$\begin{aligned}
I(a) & = \int_{- 1}^{a}(a - x)e^{x}dx + \int_{a}^{1}(x - a)e^{x}dx \\
 & = e^{x}(a - x)|_{- 1}^{a} + \int_{- 1}^{a}e^{x}dx + e^{x}(x - a)|_{a}^{1} - \int_{a}^{1}e^{x}dx \\
 & = - a(e + e^{- 1}) + 2e^{a} - 2e^{- 1},
\end{aligned}$$

$I'(a) = - (e + e^{- 1}) + 2e^{a},I^{''}(a) = 2e^{a} > 0.$ 因此， $I(a)$ 只能在 $a = \pm 1$ 处取得最大值，而

$$I(1) = e - 3e^{- 1},\quad I( - 1) = e + e^{- 1},$$

所以 $I(a)$ 在 $\lbrack - 1,1\rbrack$ 上的最大值为 $I( - 1) = e + e^{- 1}$ .

例2.34 设 $f(x)$ 在 $\lbrack - L,L\rbrack$ 上连续，在 $x = 0$ 处可导，且 $f'(0) \neq 0$ .

(1) 求证： $\forall x \in \lbrack 0,L\rbrack,\exists\theta \in (0,1)$ 使

$$\int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt = x\lbrack f(\theta x) - f( - \theta x)\rbrack;$$

(2) 求 $\lim_{x \rightarrow 0^{\pm}}\theta.$

证 (1) $\int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt = \int_{0}^{x}\lbrack f(t) - f( - t)\rbrack dt = \lbrack f(\theta x)f( - \theta x)\rbrack x.$

$$\frac{1}{x^{2}}\int_{0}^{x}\lbrack f(t) - f( - t)\rbrack dt = \theta\frac{f(\theta x) - f( - \theta x)}{\theta x},$$

$$\lim_{x \rightarrow 0^{+}}\theta \cdot \lim_{x \rightarrow 0^{+}}\frac{f(\theta x) - f( - \theta x)}{\theta x} = \lim_{x \rightarrow 0^{+}}\frac{1}{x^{2}}\int_{0}^{x}\lbrack f(t) - f( - t)\rbrack dt$$

$$= \lim_{x \rightarrow 0^{+}}\frac{f(x) - f( - x)}{2x},$$

由此得 $\lim_{x \rightarrow 0^{+}}\theta = \frac{1}{2}$

例2.35 设 $a(x),b(x),c(x),d(x)$ 为 $n$ 次多项式，证明：

$$\int_{1}^{x}a(x)c(x)dx\int_{1}^{x}b(x)d(x)dx - \int_{1}^{x}a(x)d(x)dx\int_{1}^{x}b(x)c(x)dx$$

可以被 $(x - 1)^{4}$ 整除.

证 记上述多项式为 $F(x)$ ，只需验证 $F(1) = F'(1) = F''(1) = F'''(1) = 0$ .

例2.36 求曲线 $|\ln x| + |\ln y| = 1$ 所围成的平面图形的面积.

解 方法 1 上述曲线方程去掉绝对值后为

$$\left\{ \begin{matrix}
xy = e, & x \geq 1\text{且}y \geq 1, \\
y = \frac{1}{e}x, & x \geq 1\text{且}0 < y < 1, \\
y = ex, & 0 < x < 1\text{且}y \geq 1, \\
xy = \frac{1}{e}, & 0 < x < 1\text{且}0 < y < 1,
\end{matrix} \right.\ $$

其对应的图形如图 2.1 所示. 所以,

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId34.jpg){width="6.0in" height="5.192726377952756in"}

$$\begin{aligned}
A & = \int_{\frac{1}{e}}^{1}\left( ex - \frac{1}{ex} \right)dx + \int_{1}^{e}\left( \frac{e}{x} - \frac{x}{e} \right)dx \\
 & = e - \frac{1}{e}.
\end{aligned}$$

图2.1

方法2 令 $\ln x = u,\ln y = v$ ，则
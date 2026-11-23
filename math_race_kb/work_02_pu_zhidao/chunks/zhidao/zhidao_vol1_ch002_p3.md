chars=11685 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 高等数学 | part=3/5
$$\begin{aligned}
 & \left| \int_{0}^{1}f(x)dx \right| \leq \int_{0}^{1}|f(x)|dx = \int_{0}^{\frac{1}{2}}|f(x)|dx + \int_{\frac{1}{2}}^{1}|f(x)|dx \\
 & \quad \leq \int_{0}^{\frac{1}{2}}kxdx + \int_{\frac{1}{2}}^{1}k(1 - x)dx = \frac{k}{4} = \frac{1}{4}\max_{x \in \lbrack 0,1\rbrack}\{|f'(x)|\}.
\end{aligned}$$

注（1）在本题中，区间 $\lbrack 0,1\rbrack$ 是非本质的，如果将区间 $\lbrack 0,1\rbrack$ 改为 $\lbrack a,b\rbrack$ 的话，问题可重新表述为：函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上有连续的导数，且 $f(a) = f(b) = 0$ 则有

$$\left| \int_{a}^{b}f(x)dx \right| \leq \frac{(b - a)^{2}}{4}\max_{x \in \lbrack a,b\rbrack}\{|f'(x)|\}.$$

(2) 若 $F'(x) = f(x)$ ，上述结论又可表示为

$$\mid F(b) - F(a) \mid \leq \frac{(b - a)^{2}}{4}\max_{x \in \lfloor a,b\rfloor}\{ \mid f'(x) \mid \}.$$

也即

$$\max_{x \in \lbrack a,b\rbrack}\{ \mid f'(x) \mid \} \geq \frac{4}{(b - a)^{2}} \mid F(b) - F(a) \mid .$$

(3) 由上面的讨论,问题又可表述为: 设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上二阶可导,且有

$$f'(a) = f'(b) = 0,$$

则在 $\lbrack a,b\rbrack$ 内必存在一点 $c(a < c < b)$ ，使得

$$f^{''}(c) \geq \frac{4}{(b - a)^{2}}|f(b) - f(a)|.$$

下面用泰勒公式证明此问题.

令 $x \in (a,b)$ , 由题设知 $f(x)$ 在点 $a,b$ 的泰勒公式分别为

$$f(x) = f(a) + \frac{f^{''}(\xi_{1})}{2!}(x - a)^{2},\quad a < \xi_{1} < x,$$

$$f(x) = f(\dot{b}) + \frac{f^{''}(\xi_{2})}{2!}(x - b)^{2},\quad x < \xi_{2} < b.$$

令 $x = \frac{a + b}{2}$ ，有

$$f\left( \frac{a + b}{2} \right) = f(a) + \frac{f^{''}(\xi_{1})}{2!}\left( \frac{b - a}{2} \right)^{2},a < \xi_{1} < \frac{a + b}{2},$$

$$f\left( \frac{a + b}{2} \right) = f(b) + \frac{f^{''}(\xi_{2})}{2!}\left( \frac{a - b}{2} \right)^{2},\frac{a + b}{2} < \xi_{2} < b.$$

将两式相减，得

$$0 = f(a) - f(b) + \frac{1}{2!}\left( \frac{b - a}{2} \right)^{2}\left\lbrack f^{''}(\xi_{1}) - f^{''}(\xi_{2}) \right\rbrack,$$

即

$$\frac{2! \times 2^{2}}{(b - a)^{2}}|f(b) - f(a)| = |f^{''}(\xi_{1}) - f^{''}(\xi_{2})| \leq |f^{''}(\xi_{1})| + |f^{''}(\xi_{2})|$$

$$\leq 2\max\left\{ \mid f^{''}(\xi_{1}) \mid , \mid f^{''}(\xi_{2}) \mid \right\} = 2 \mid f^{''}(c) \mid .$$

其中， $c$ 为 $\xi_{1}$ 或 $\xi_{2}$ . 上式即为

$$f^{''}(c) \geq \frac{4}{(b - a)^{2}}|f(b) - f(a)|,\quad a < c < b.$$

(4) 通过观察该命题, 并审视其证明过程, 不难将该命题推广到更一般的情况, 即设函数 $f(x)$ 在 $\lbrack a,b\rbrack$ 上存在直到 $n$ 阶导数, 且有

$$f^{(k)}(a) = f^{(k)}(b) = 0,\quad k = 1,2,\ldots,n - 1,$$

则在 $\lbrack a,b\rbrack$ 内必存在一点 $c(a < c < b)$ ，使得

$$f^{(n)}(c) \geq \frac{2^{n - 1} \cdot n!}{(b - a)^{n}}|f(b) - f(a)|.$$

例1.20 设函数 $f(x)$ 在 $(0, + \infty)$ 内可微，且 $\lim_{x \rightarrow + \infty}\lbrack f(x) + f'(x)\rbrack = 0$ ，证明： $\lim_{x \rightarrow + \infty}f(x) = 0$ 。

证 记 $g(x) = f(x) + f'(x)$ ，则有

$$\left\lbrack e^{x}f(x) \right\rbrack' = g(x)e^{x},$$

由此得

$$e^{x}f(x) = \int_{a}^{x}g(x)e^{x}dx + C.$$

依题意， $\lim_{x \rightarrow + \infty}g(x) = 0$ ，则 $\forall\varepsilon > 0$ ，取上述正数 $a$ ，使得当 $x > a$ 时，恒有

$|g(x)| < \varepsilon$ ，于是

$$\mid f(x) \mid \leq \varepsilon(1 - e^{a - x}) + \mid C \mid e^{- x}.$$

再取 $X > a$ ，使当 $x > X$ 时，恒有 $|f(x)| < 2\varepsilon$ ，因此 $\lim_{x \rightarrow + \infty}f(x) = 0.$

例1.21 设 $n$ 为自然数，试证：

$$\left( 1 + \frac{1}{2n + 1} \right)\left( 1 + \frac{1}{n} \right)^{n} < e < \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n}.$$

证 方法 1 欲证右端不等式, 即证

$$1 = \ln e < \ln\left\lbrack \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n} \right\rbrack = \ln\left( 1 + \frac{1}{2n} \right) + n\ln\left( 1 + \frac{1}{n} \right),$$

即 $\ln\left( \frac{2n + 1}{2n} \right) + n\ln\left( \frac{n + 1}{n} \right) - 1 > 0.$

设辅助函数

$$f(x) = \ln\left( \frac{2x + 1}{2x} \right) + x\ln\left( \frac{x + 1}{x} \right) - 1,\quad x > 0,$$

易见 $\lim_{x \rightarrow + \infty}f(x) = \ln 1 + \ln e - 1 = 0.$ 又因为

$$f'(x) = - \frac{1}{(2x + 1)x} + \ln\left( \frac{x + 1}{x} \right) - \frac{1}{x + 1},$$

故有 $\lim_{x \rightarrow + \infty}f'(x) = 0.$ 当 $x > 0$ 时，有

$$f^{''}(x) = \frac{4x + 1}{(2x^{2} + x)^{2}} - \frac{1}{x^{2} + x} + \frac{1}{(x + 1)^{2}} = \frac{5x^{2} + 5x + 1}{(2x^{2} + x)^{2}(x + 1)^{2}} > 0,$$

从而知当 $x > 0$ 时， $f'(x)$ 单调增，且当 $x \rightarrow + \infty$ 时， $f'(x)$ 趋于零，所以，当 $x > 0$ 时， $f'(x) < 0$ 。进而知当 $x > 0$ 时， $f(x)$ 单调减，且当 $x \rightarrow + \infty$ 时， $f(x)$ 趋于零，于是，当 $x > 0$ 时， $f(x) > 0$ 。所以，对一切自然数 $n$ ，恒有 $f(n) > 0$ ，故有

$$\ln\left( \frac{2n + 1}{2n} \right) + n\ln\left( \frac{n + 1}{n} \right) - 1 > 0,$$

从而右端不等式成立.

类似地，引入辅助函数

$$g(x) = \ln\left( \frac{2x + 2}{2x + 1} \right) + x\ln\left( \frac{x + 1}{x} \right) - 1,\quad x > 0.$$

类似可证明：当 $x > 0$ 时， $g(x) < 0$ ，从而对一切自然数 $n$ ，左端不等式成立。

方法 2 欲证题中不等式, 只需证

$$\ln\left\lbrack \left( 1 + \frac{1}{2n + 1} \right)\left( 1 + \frac{1}{n} \right)^{n} \right\rbrack < 1 < \ln\left\lbrack \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n} \right\rbrack.$$

因为

$$\ln(1 + x) = x - \frac{x^{2}}{2} + \frac{x^{3}}{3} - \frac{x^{4}}{4} + \ldots,\quad - 1 < x \leq 1,$$

$$\ln(1 - x) = - x - \frac{x^{2}}{2} - \frac{x^{3}}{3} - \frac{x^{4}}{4} - \ldots,\quad - 1 \leq x < 1,$$

所以

$$\ln\frac{1 + x}{1 - x} = 2\left( x + \frac{x^{3}}{3} + \frac{x^{5}}{5} + \ldots \right),\quad - 1 < x < 1.$$

由于

$$1 + \frac{1}{n} = \frac{n + 1}{n} = \frac{(2n + 1) + 1}{(2n + 1) - 1} = \frac{1 + \frac{1}{2n + 1}}{1 - \frac{1}{2n + 1}},$$

$$1 + \frac{1}{2n} = \frac{2n + 1}{2n} = \frac{(4n + 1) + 1}{(4n + 1) - 1} = \frac{1 + \frac{1}{4n + 1}}{1 - \frac{1}{4n + 1}},$$

利用上述泰勒展开式,得

$$\begin{aligned}
 & \ln\left\lbrack \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n} \right\rbrack = \ln\left( 1 + \frac{1}{2n} \right) + n\ln\left( 1 + \frac{1}{n} \right) \\
 & \quad\quad = \ln\frac{1 + \frac{1}{4n + 1}}{1 - \frac{1}{4n + 1}} + n\ln\frac{1 + \frac{1}{2n + 1}}{1 - \frac{1}{2n + 1}} \\
 & \quad\quad = 2\left\lbrack \frac{1}{4n + 1} + \frac{1}{3(4n + 1)^{3}} + \ldots \right\rbrack \\
 & \quad\quad + 2n\left\lbrack \frac{1}{2n + 1} + \frac{1}{3(2n + 1)^{3}} + \ldots \right\rbrack \\
 & \quad\quad > \frac{2}{4n + 1} + \frac{2n}{2n + 1} > \frac{2}{4n + 2} + \frac{4n}{4n + 2} = 1.
\end{aligned}$$

因此

$$e < \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n}.$$

类似地，有

$$\begin{aligned}
 & \ln\lbrack\left( 1 + \frac{1}{2n + 1} \right)\left( 1 + \frac{1}{n})^{n} \right\rbrack = \ln\left( 1 + \frac{1}{2n + 1} \right) + n\ln\left( 1 + \frac{1}{n} \right) \\
 & \quad\quad = \ln\left( 1 + \frac{1}{2n + 1} \right) + n\ln\frac{1 + \frac{1}{2n + 1}}{1 - \frac{1}{2n + 1}} \\
 & \quad\quad = (n + 1)\ln\left( 1 + \frac{1}{2n + 1} \right) - n\ln\left( 1 - \frac{1}{2n + 1} \right)
\end{aligned}$$

$$\begin{matrix}
 = (n + 1)\left\lbrack \frac{1}{2n + 1} - \frac{1}{2(2n + 1)^{2}} + \frac{1}{3(2n + 1)^{3}} - \frac{1}{4(2n + 1)^{4}} + \ldots \right\rbrack \\
\quad + n\left\lbrack \frac{1}{2n + 1} + \frac{1}{2(2n + 1)^{2}} + \frac{1}{3(2n + 1)^{3}} + \frac{1}{4(2n + 1)^{4}} + \ldots \right\rbrack \\
 = 1 - \frac{1}{2(2n + 1)^{2}} + \frac{1}{3(2n + 1)^{2}} - \frac{1}{4(2n + 1)^{4}} + \frac{1}{5(2n + 1)^{4}} - \ldots \\
\quad - \frac{1}{2k(2n + 1)^{2k}} + \frac{1}{(2k + 1)(2n + 1)^{2k}} - \ldots \\
 = 1 - \frac{1}{6(2n + 1)^{2}} - \frac{1}{20(2n + 1)^{4}} - \ldots - \frac{1}{2k(2k + 1)(2n + 1)^{2k}} - \ldots < 1.
\end{matrix}$$

所以

$$\left( 1 + \frac{1}{2n + 1} \right)\left( 1 + \frac{1}{n} \right)^{n} < e.$$

例1.22 设 $z = z(x,y)$ 二阶连续可微，并且满足方程

$$A\frac{\partial^{2}z}{\partial x^{2}} + 2B\frac{\partial^{2}z}{\partial x\partial y} + C\frac{\partial^{2}z}{\partial y^{2}} = 0,$$

其中， $B^{2} - AC > 0$ ，若令 $\left\{ \begin{aligned}
u & = x + \alpha y, \\
v & = x + \beta y,
\end{aligned} \right.\$ 试确定常数 $\alpha,\beta$ 的值，使原方程变为 $\frac{\partial^{2}z}{\partial u\partial v} = 0$ ，并求出 $z(x,y)$ .

解 将 $x,y$ 看成自变量， $u,v$ 看成中间变量，利用链式法则，得

$$\frac{\partial z}{\partial x} = \frac{\partial z}{\partial u}\frac{\partial u}{\partial x} + \frac{\partial z}{\partial v}\frac{\partial v}{\partial x} = \frac{\partial z}{\partial u} + \frac{\partial z}{\partial v} = \left( \frac{\partial}{\partial u} + \frac{\partial}{\partial v} \right)z,$$

$$\frac{\partial z}{\partial y} = \frac{\partial z}{\partial u}\frac{\partial u}{\partial y} + \frac{\partial z}{\partial v}\frac{\partial v}{\partial y} = \alpha\frac{\partial z}{\partial u} + \beta\frac{\partial z}{\partial v} = \left( \alpha\frac{\partial}{\partial u} + \beta\frac{\partial}{\partial v} \right)z,$$

$$\frac{\partial^{2}z}{\partial x^{2}} = \frac{\partial}{\partial x}\left( \frac{\partial}{\partial u} + \frac{\partial}{\partial v} \right)z = \frac{\partial^{2}z}{\partial u^{2}} + 2\frac{\partial^{2}z}{\partial u\partial v} + \frac{\partial^{2}z}{\partial v^{2}} = \left( \frac{\partial}{\partial u} + \frac{\partial}{\partial v} \right)^{2}z,$$

$$\begin{aligned}
 & \frac{\partial^{2}z}{\partial y^{2}} = \frac{\partial}{\partial y}\left( \alpha\frac{\partial}{\partial u} + \beta\frac{\partial}{\partial v} \right)z = \alpha^{2}\frac{\partial^{2}z}{\partial u^{2}} + 2\alpha\beta\frac{\partial^{2}z}{\partial u\partial v} + \beta^{2}\frac{\partial^{2}z}{\partial v^{2}} \\
 & \quad\quad = (\alpha\frac{\partial}{\partial u} + \beta\frac{\partial}{\partial v})^{2}z,
\end{aligned}$$

$$\begin{aligned}
\frac{\partial^{2}z}{\partial x\partial y} & = \frac{\partial}{\partial x}\left( \alpha\frac{\partial}{\partial u} + \beta\frac{\partial}{\partial v} \right)z = \alpha\frac{\partial^{2}z}{\partial u^{2}} + (\alpha + \beta)\frac{\partial^{2}z}{\partial u\partial v} + \beta\frac{\partial^{2}z}{\partial v^{2}} \\
 & = \left( \frac{\partial}{\partial u} + \frac{\partial}{\partial v} \right)\left( \alpha\frac{\partial}{\partial u} + \beta\frac{\partial}{\partial v} \right)z.
\end{aligned}$$

由此可得

$$0 = A\frac{\partial^{2}z}{\partial x^{2}} + 2B\frac{\partial^{2}z}{\partial x\partial y} + C\frac{\partial^{2}z}{\partial y^{2}}$$

$$\begin{aligned}
 & = (A + 2B\alpha + C\alpha^{2})\frac{\partial^{2}z}{\partial u^{2}} + 2\lbrack A + B(\alpha + \beta) + C\alpha\beta\rbrack\frac{\partial^{2}z}{\partial u\partial v} \\
 & \quad + (A + 2B\beta + C\beta^{2})\frac{\partial^{2}z}{\partial v^{2}}.
\end{aligned}$$

只要取 $\alpha,\beta$ 使得

$$\left\{ \begin{matrix}
A + 2B\alpha + C\alpha^{2} = 0, \\
A + 2B\beta + C\beta^{2} = 0,
\end{matrix} \right.\ $$

则可得 $\frac{\partial^{2}z}{\partial u\partial v} = 0.$ 由于 $B^{2} - AC > 0$ ，方程 $A + 2Bt + Ct^{2} = 0$ 有两个不同实根，分别为

$$\alpha = - B + \sqrt{B^{2} - AC},\quad\beta = - B - \sqrt{B^{2} - AC}.$$

又

$$\frac{\partial^{2}z}{\partial u\partial v} = 0 \Rightarrow \frac{\partial}{\partial u}\left( \frac{\partial z}{\partial v} \right) = 0 \Rightarrow \frac{\partial z}{\partial v} = \varphi(v) \Rightarrow z = \int\varphi(v)dv + f(u),$$

所以， $z = f(u) + g(v) = f(x + \alpha y) + g(x + \beta y).$

例1.23 在曲面 $(x^{2}y + y^{2}z + z^{2}x)^{2} + (x - y + z) = 0$ 上点 $(0,0,0)$ 处的切平面 $\pi$ 内求一点 $P$ ，使点 $P$ 到点 $A(2,1,2)$ 和点 $B( - 3,1, - 2)$ 的距离的平方和为最小值.

解 方法1 令 $G(x,y,z) = (x^{2}y + y^{2}z + z^{2}x)^{2} + (x - y + z)$ ，则其在点 $(0,0,0)$ 处的切平面的法向量为

$$\mathbf{n} = \left\{ G_{x}',G_{y}',G_{z}' \right\}_{(0,0,0)} = (1, - 1,1).$$

从而 $\pi$ 的方程为 $x - y + z = 0$ .

设所求点为 $P(x,y,z)$ ，于是问题就是在条件 $x - y + z = 0$ 下，求

$$u = (x - 2)^{2} + (y - 1)^{2} + (z - 2)^{2} + (x + 3)^{2} + (y - 1)^{2} + (z + 2)^{2}$$

的最小值. 采用拉格朗日乘数法, 设辅助函数

$$\begin{aligned}
F & = (x - 2)^{2} + (y - 1)^{2} + (z - 2)^{2} + (x + 3)^{2} \\
 & \quad + (y - 1)^{2} + (z + 2)^{2} + \lambda(x - y + z),
\end{aligned}$$

其中 $\lambda$ 为常数. $F$ 对 $x,y,z$ 求偏导数并令其为零，得

$$F_{x}' = 4x + 2 + \lambda = 0,\quad F_{y}' = 4y - 4 - \lambda = 0,\quad F_{z}' = 4z + \lambda = 0.$$

解以上3式与条件 $x - y + z = 0$ 联立的方程组，可得唯一驻点： $x = 0,y = \frac{1}{2}$ ， $z = \frac{1}{2}$ . 由问题本身知最小值必定存在，所以，唯一可能的极值点 $\left( 0,\frac{1}{2},\frac{1}{2} \right)$ 即为问题的最小值点. 此时，最小值 $u\left( 0,\frac{1}{2},\frac{1}{2} \right) = 22$ .

方法2 方法1所得的 $\pi$ 的方程写成 $z = y - x$ ，将其代入到 $u(x,y,z)$ 中得 $u(x,y) = (x - 2)^{2} + (x + 3)^{2} + 2(y - 1)^{2} + (y - x - 2)^{2} + (y - x + 2)^{2}$
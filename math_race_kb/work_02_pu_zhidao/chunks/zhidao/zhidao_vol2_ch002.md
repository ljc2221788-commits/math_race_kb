chars=10786 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 第14讲 | part=1/1
<!-- src_book=《大学数学竞赛指导》 | volume=vol2 | chapter=# 第14讲 -->
# 第14讲

例14.1 证明：非常数的一元多项式函数不是周期函数.

证 方法 1 假设 $\deg(f(x)) > 0$ ，若存在常数 $c \neq 0$ ，使得 $\forall x$ ，有 $f(x + c) = f(x)$ 。设 $\alpha$ 是 $f(x)$ 的一根，则 $\alpha + c,\alpha + 2c,\alpha + 3c,\cdots$ 都是其根，由于 $f(x)$ 只有有限个根，因此，存在不同的正整数 s,t，使得 $\alpha + sc = \alpha + tc$ ，故 $(s - t)c = 0,c = 0$ 。

方法2 假设 $f(x)$ 是周期函数，由于 $f(x)$ 是连续函数，从而 $f(x)$ 有界，但是 $\deg(f(x)) > 0,f(x)$ 一定是无界的.

方法3 假设 $f(x) = a_{n}x^{n} + a_{n - 1}x^{n - 1} + \ldots + a_{1}x + a_{0}(a_{n} \neq 0,n > 0),c$ 是其周期，那么， $f(x + c) = a_{n}(x + c)^{n} + a_{n - 1}(x + c)^{n - 1} + \ldots + a_{1}(x + c) + a_{0}.\forall x$ ，有 $f(x + c) = f(x)$ ，即

$$\begin{aligned}
 & a_{n}x^{n} + a_{n - 1}x^{n - 1} + \ldots + a_{1}x + a_{0} = a_{n}(x + c)^{n} + a_{n - 1}(x + \\
 & c)^{n - 1} + \ldots + a_{1}(x + c) + a_{0}.
\end{aligned}$$

等式两边对 $x$ 求导 $n - 1$ 次得 $n!a_{n}x + (n - 1)!a_{n - 1} = n!a_{n}(x + c) + (n - 1)!a_{n - 1}$ ，求得 $c = 0$

例14.2 在整系数范围分解多项式 $F(x) = x^{8} + 98x^{4} + 1$

解 $F(x)$ 没有线性因子，因为1和-1不是其根.

若 $F(x)$ 有不可约的二次因子 $Q(x) = x^{2} + Mx \pm 1$ ，显然， $M \neq 0$ ，因为 $\pm 1, \pm i$ 不是其根。由于 $F(x)$ 是偶函数，故 $Q( - x) = x^{2} - Mx \pm 1$ 是一个因子。令

$$P(x^{2}) = Q(x)Q( - x) = x^{4} - (M^{2} \mp 2)x^{2} + 1.$$

同样， $P( - x^{2}) = x^{4} + (M^{2} \mp 2)x^{2} + 1$ 也是其一个因子，但是

$$\begin{aligned}
 & P( - x^{2})Q(x)Q( - x) \\
 & = \lbrack x^{4} - (M^{2} \mp 2)x^{2} + 1\rbrack\lbrack x^{4} + (M^{2} \mp 2)x^{2} + 1\rbrack \\
 & = x^{8} + \lbrack 2 - (M^{2} \mp 2)^{2}\rbrack x^{4} + 1.
\end{aligned}$$

$2 - (M^{2} \mp 2)^{2} = 98$ 没有整数解，因此 $F(x)$ 没有不可约的二次因子.

$F(x)$ 没有不可约的三次因子. 否则, 设 $k(x)$ 是其一个不可约的三次因子, 则 $- k( - x)$ 是其另一个不可约的三次因子, 此时 $F(x)$ 必有不可约的一次或二次因子.

设 $F(x)$ 是两个不可约的四次因子的乘积， $G(x) = x^{4} + \cdots \pm 1,H(x) = x^{4} + \cdots \pm 1$ . 由对偶性有：(1) $G(x) = G( - x),H(x) = H( - x)$ ，或者(2) $G(x) = H( - x),H(x) = G( - x)$ .

在第一种情况中必有 $G(x) = x^{4} - Mx^{2} \pm 1,H(x) = x^{4} + Mx^{2} \pm 1$ ，由于 $- M^{2} \pm 2 = 98$ 不成立，因此 $F(x)$ 没有这种分解。

在第二种情况中， $(x^{4} + Ax^{3} + Bx^{2} + Cx \pm 1)(x^{4} - Ax^{3} + Bx^{2} - Cx \pm 1) = x^{8} + 98x^{4} + 1$ 。计算得 $F(x) = x^{8} + 98x^{4} + 1 = (x^{4} + 4x^{3} + 8x^{2} - 4x + 1)(x^{4} - 4x^{3} + 8x^{2} + 4x + 1)$ 。

例 14.3 设 $f(x)$ 是一个 n 次多项式, $k = 0,1,\cdots,n$ 时, 有 $f(k) = \frac{k}{k + 1}$ , 求 $f(n + 1)$ .

解令

$$g(x) = (x + 1)f(x) - x = cx(x - 1)(x - 2)\ldots(x - n),$$

在上式中取 $x = - 1$ ，解得 $c = \frac{( - 1)^{n + 1}}{(n + 1)!}$ 故 $f(n + 1) = \frac{1}{n + 2}\lbrack( - 1)^{n + 1} + n + 1\rbrack$

例14.4 设实系数多项式 $f(x)$ 的首项系数 $a_{0} > 0$ 且无实根. 证明：存在实系数多项式 $g(x),h(x)$ ，使得 $f(x) = g^{2}(x) + h^{2}(x)$ .

证 $f(x)$ 的复根成对出现, 所以 $f(x)$ 的次数为偶数. 设 $x_{1},x_{2},\cdots,x_{k}$ , ${\bar{x}}_{1},{\bar{x}}_{2},\cdots,{\bar{x}}_{k}$ 为根, 令

$$\varphi(x) = (x - x_{1})(x - x_{2})\ldots(x - x_{k}),$$

$$\bar{\varphi}(x) = (x - {\bar{x}}_{1})(x - {\bar{x}}_{2})\ldots(x - {\bar{x}}_{k}).$$

记 $\varphi(x) = g(x) + ih(x),\bar{\varphi}(x) = g(x) - ih(x)$ ，相乘得 $f(x) = \lbrack\sqrt{a_{0}}g(x)\rbrack^{2} + \lbrack\sqrt{a_{0}}h(x)\rbrack^{2}$ .

例 14.5 设 $a_{1},a_{2},\cdots,a_{n}$ 是互不相同的整数，

$$f(x) = \left( x - a_{1} \right)\left( x - a_{2} \right)\ldots\left( x - a_{n} \right) - 1.$$

证明： $f(x)$ 不能分解为两个次数大于零的整系数多项式的乘积.

证 假设 $f(x) = g(x)h(x)$ ，其中 $g(x)$ 与 $h(x)$ 都是次数大于或等于 1 的整系数多项式，那么 $g(a_{i})h(a_{i}) = - 1(i = 1,2,\cdots,n)$ ，因此， $|g(a_{i})| = |h(a_{i})| = 1$ 且 $g(a_{i})$ 与 $h(a_{i})$ 互为相反数，即

$$(x - a_{1})(x - a_{2})\ldots(x - a_{n})|(g(x) + 1)(h(x) + 1),$$

$$(f(x) + 1) \mid (g(x) + 1)(h(x) + 1).$$

由于 $f(x) = g(x)h(x)$ ，且 $f(x)$ 为首项系数为1的多项式，由此得 $f(x) + 1 = f(x) + g(x) + h(x) + 1,g(x) = - h(x),f(x) = - g^{2}(x)$ ，但是 $- g^{2}(x)$ 首项系数为负整数，矛盾.

例 14.6 假设实系数多项式 $f(x) = a_{0}x^{n} + a_{1}x^{n - 1} + \cdots + a_{n - 1}x + a_{n}$ 的根都是实根，则 $f'(x)$ 的一切根是实根，且在 $f(x)$ 的相邻两个实根之间 $f'(x)$ 有且仅有一个单根.

证 $f(x) = a_{0}(x - x_{1})^{m_{1}}(x - x_{2})^{m_{2}}\cdots(x - x_{k})^{m_{k}}$

$$x_{1} < x_{2} < \ldots < x_{k},m_{1} + m_{2} + \ldots + m_{k} = n.$$

在区间 $(x_{1},x_{2}),(x_{2},x_{3}),\cdots,(x_{k - 1},x_{k})$ ，由罗尔定理知， $f'(x)$ 有根，设为 $y_{1}$ ， $y_{2},\cdots,y_{k - 1}$ ，由于

$$(m_{1} - 1) + (m_{2} - 1) + \ldots + (m_{k} - 1) + k - 1 = n - 1,$$

结论得证.

例14.7 $f(x)$ 与 $g(x)$ 为数域 $P$ 上的多项式， $(f(x),g(x)) = 1,A$ 为数域 $P$ 上的 $n$ 阶方阵. 证明：

(1) 如果 $y_{0}$ 为齐次线性方程组 $f(A)y = 0$ 的解， $z_{0}$ 为齐次线性方程组 $g(A)z = 0$ 的解，那么 $x_{0} = y_{0} + z_{0}$ 是齐次线性方程组 $f(A)g(A)x = 0$ 的解.

(2) 齐次线性方程组 $f(A)g(A)x = 0$ 的解 $x_{0}$ 必可分解成 $x_{0} = y_{0} + z_{0}$ 的形式, 其中 $y_{0}$ 为 $f(A)y = 0$ 的解, $z_{0}$ 为 $g(A)z = 0$ 的解.

$$f(\mathbf{A})g(\mathbf{A})\mathbf{x}_{0} = g(\mathbf{A})(f(\mathbf{A})\mathbf{y}_{0}) + f(\mathbf{A})(g(\mathbf{A})\mathbf{z}_{0}) = \mathbf{0}.$$

(2) 由于 $(f(x),g(x)) = 1$ ，存在 $u(x),v(x) \in P\lbrack x\rbrack$ ，使得 $u(x)f(x) + v(x)g(x) = 1$ . 令 $y_{0} = x_{0} - u(A)f(A)x_{0},z_{0} = x_{0} - v(A)g(A)x_{0}$ .

例14.8 设复系数多项式 $f(x)$ 的根全部位于上半复平面，则 $f'(x)$ 的根也全部位于上半复平面.

证 不妨设 $f(x) = (x - a_{1})(x - a_{2})\cdots(x - a_{n}),Ima_{k} > 0(1 \leq k \leq n)$ . 计算得

$$\frac{f'(x)}{f(x)} = \sum_{k = 1}^{n}\frac{1}{x - a_{k}}.$$

若 $Imx \leq 0$ ，则 x 异于 $a_{1},a_{2},\cdots,a_{n}$ ，计算得

$$Im\left\lbrack \frac{f'(x)}{f(x)} \right\rbrack = \sum_{k = 1}^{n}{Im}\left\lbrack \frac{\bar{x} - {\bar{a}}_{k}}{|x - a_{k}|^{2}} \right\rbrack = \sum_{k = 1}^{n}\frac{Im\bar{x} - Im{\bar{a}}_{k}}{|x - a_{k}|^{2}} > 0.$$

因而 $f'(x) \neq 0.$

例 14.9 设实系数多项式 $f(x)$ 只有实根，且有 p 个正根（计重数），则 $f'(x)$ 有 p 个或 p-1 个正根.

证 不妨设 $f(x) = (x - a_{1})^{n_{1}}\cdots(x - a_{k})^{n_{k}}(x - a_{k + 1})^{n_{k + 1}}\cdots(x - a_{t})^{n_{t}}$ ,

其中

$$a_{1} > a_{2} > \ldots > a_{k} > 0,\quad a_{k + 1} > \ldots > a_{t},\quad a_{k + 1} \leq 0,\quad n_{1} + \ldots + n_{k} = p.$$

利用罗尔定理及 $f(x)$ 的 $s$ 重根是 $f'(x)$ 的 $s - 1$ 重根，即得证.

例14.10 设实系数多项式 $f(x)$ 只有实根， $a$ 是 $f'(x)$ 的重根，则 $a$ 是 $f(x)$ 的根.

证 不妨设 $f(x) = (x - a_{1})(x - a_{2})\cdots(x - a_{n})$ . 计算得

$$f'(x) = f(x)\sum_{k = 1}^{n}\frac{1}{x - a_{k}},$$

$$f^{''}(x) = f'(x)\sum_{k = 1}^{n}\frac{1}{x - a_{k}} - f(x)\sum_{k = 1}^{n}\frac{1}{(x - a_{k})^{2}}.$$

若 $f(a) \neq 0$ ，则 a 异于 $a_{1},a_{2},\cdots,a_{n}$ ，因此 $- f(a)\sum_{k = 1}^{n}\frac{1}{(a - a_{k})^{2}} = 0$ ，矛盾.

例 14.11 若 a 是实系数多项式 $f(x) = a_{0}x^{n} + a_{1}x^{n - 1} + \cdots + a_{n}(0 < a_{0} < a_{1} < \cdots < a_{n})$ 的根，且 $f(1) > 1$ ，则 $|a| > 1$ 。

证 令 $b_{0} = a_{0},b_{1} = a_{1} - a_{0},\cdots,b_{n} = a_{n} - a_{n - 1}$ ，则

$$\begin{aligned}
f(x) & = b_{0}x^{n} + (b_{0} + b_{1})x^{n - 1} + \ldots + (b_{0} + b_{1} + \ldots + b_{n}) \\
 & = \frac{b_{0}(x^{n + 1} - 1)}{x - 1} + \ldots + \frac{b_{n - 1}(x^{2} - 1)}{x - 1} + b_{n} \\
 & = (x - 1)^{- 1}\sum_{j = 0}^{n}b_{j}(x^{n + 1 - j} - 1).
\end{aligned}$$

由于 $f(1) > 1$ ，有 $a \neq 1$ ，因此， $\varphi(a) = \sum_{j = 0}^{n}b_{j}(a^{n + 1 - j} - 1) = 0.$

若 $|a| < 1$ ，则 $\left| \sum_{j = 0}^{n}b_{j}a^{n + 1 - j} \right| < \left| \sum_{j = 0}^{n}b_{j} \right|,\varphi(a) \neq 0.$

若 $|a| = 1$ ，则 $a = \cos\theta + i\sin\theta,Re\varphi(a) = \sum_{j = 0}^{n}b_{j}\lbrack\cos(n + 1 - j)\theta - 1\rbrack = 0,$ 因此得

$$\cos(n + 1 - j)\theta = 1,\quad 0 \leq j \leq n,$$

特别令 $j = n$ ，得 $\cos\theta = 1.$ 矛盾.问题得证

例14.12 求满足 $f(x^{2}) = f(x)f(x + 1)$ 的非常数的多项式.

解 设 $a$ 是其非零根, 于是 $a^{2}$ 也是其根, $f(x)$ 仅有有限个根, 则

$$a^{2^{m}} = a^{2^{k}},\quad k < m,\quad a = e^{i\theta},\quad|a| = 1,$$

$(a - 1)^{2},b = (a - 1)^{2} - 1$ 是其根，但是 $|b| = |2 - a| = 1$ ，故 $a = 1$ 因此， $f(x)$ 的

根只可能是0和1，代入得 $f(x) = x^{n}(x - 1)^{n}$

例14.13 设 $f(x)$ 是实系数多项式，求 $f(x^{3} + 1)$ 除以 $x^{2} - 1$ 的余式 $r(x)$ .

解 设 $f(x^{3} + 1) = (x^{2} - 1)q(x) + r(x),r(x) = ax + b$ ，把 $x = \pm 1$ 代入得

$$r(x) = \frac{f(2) - f(0)}{2}x + \frac{f(2) + f(0)}{2}.$$

例14.14 证明： $(x^{2} + x + 1)\left\lbrack (x + 1)^{2009} - x^{2009} - 1 \right\rbrack.$

证 $x^{2} + x + 1 = 0$ 的根是 $\varepsilon = e^{\pm \frac{2\pi i}{3}}$ ，满足 $\varepsilon^{2} + \varepsilon + 1 = 0,1 + \varepsilon = - \varepsilon^{- 1}$ 因此，

$$(\varepsilon + 1)^{2009} - \varepsilon^{2009} - 1 = ( - 1)^{2009}\varepsilon^{- 2009} - \varepsilon^{2009} - 1 = 2\cos\frac{10\pi}{3} - 1 = 0.$$

例 14.15 已知 $f(x) = 1 + \sum_{k = 1}^{n}( - 1)^{k}\frac{x(x - 1)\cdots(x - k + 1)}{k!}$ ，分解 $f(x)$ 为一次因子之积.

解 由于 $f(j) = (1 - 1)^{j}(1 \leq j \leq n)$ ，再考虑次数和最高次项系数，从而得到

$$f(x) = \frac{( - 1)^{n}}{n!}(x - 1)\ldots(x - n).$$

例 14.16 设 $f(x) = a_{0}x^{n} + a_{1}x^{n - 1} + \cdots + a_{n},g(x) = b_{0}x^{n} + b_{1}x^{n - 1} + \cdots + b_{n}$ 都是整系数多项式. 若存在整数 b，满足 $b > 2\max_{0 \leq i \leq n}\{|a_{i}|,|b_{i}|\},f(b) = g(b)$ ，则 $f(x) = g(x)$ .

证 $b$ 是整系数多项式 $f(x) - g(x)$ 的根，由有理根的形式有 $b \mid (a_{n} - b_{n})$ ，但是

$$b > 2\max\{ \mid a_{n} \mid , \mid b_{n} \mid \} \geq \mid a_{n} - b_{n} \mid ,$$

从而 $a_{n} = b_{n}$ .再令

$$f_{1}(x) = a_{0}x^{n - 1} + a_{1}x^{n - 2} + \ldots + a_{n - 1},g_{1}(x) = b_{0}x^{n - 1} + b_{1}x^{n - 2} + \ldots + b_{n - 1},$$

$b$ 是整系数多项式 $f_{1}(x) - g_{1}(x)$ 的根，由此得 $a_{n - 1} = b_{n - 1}$ . 其余类推.

例 14.17 设 $f(x_{1},x_{2},\cdots,x_{n})$ 是 $p(p \geq 2)$ 次齐次多元多项式，它的黑塞行列式为

$$H(f) = \left| \begin{matrix}
\frac{\partial^{2}f}{\partial x_{1}\partial x_{1}} & \frac{\partial^{2}f}{\partial x_{1}\partial x_{2}} & \ldots & \frac{\partial^{2}f}{\partial x_{1}\partial x_{n}} \\
\frac{\partial^{2}f}{\partial x_{2}\partial x_{1}} & \frac{\partial^{2}f}{\partial x_{2}\partial x_{2}} & \ldots & \frac{\partial^{2}f}{\partial x_{2}\partial x_{n}} \\
 \vdots & \vdots & & \vdots \\
\frac{\partial^{2}f}{\partial x_{n}\partial x_{1}} & \frac{\partial^{2}f}{\partial x_{n}\partial x_{2}} & \ldots & \frac{\partial^{2}f}{\partial x_{n}\partial x_{n}}
\end{matrix} \right|.$$

证明： $H(f^{m}) = \frac{m^{n}(mp - 1)}{p - 1}f^{n(m - 1)}H(f)$ .

$$H(f^{m}) = \left| \frac{\partial^{2}f^{m}}{\partial x_{i}\partial x_{j}} \right| = m^{n}\left| f^{m - 1}\frac{\partial^{2}f}{\partial x_{i}\partial x_{j}} + (m - 1)f^{m - 2}\frac{\partial f}{\partial x_{i}}\frac{\partial f}{\partial x_{j}} \right|.$$

上面的行列式可以分解为 $2^{n}$ 个行列式的和，只有 $n + 1$ 个可能不为0.用 $c_{ij}$ 表示 $H(f)$ 中 $\frac{\partial^{2}f}{\partial x_{i}\partial x_{j}}$ 的代数余子式，那么

$$H(f^{m}) = m^{n}\left\{ f^{n(m - 1)}H(f) + (m - 1)f^{n(m - 1) - 1}\sum_{i = 1,j = 1}^{n}\frac{\partial f}{\partial x_{i}}\frac{\partial f}{\partial x_{j}}c_{ij} \right\}.$$

化简上式时用到欧拉恒等式

$$\sum_{j}^{}x_{j}\frac{\partial f}{\partial x_{j}} = pf,\quad\sum_{i,k}^{}x_{k}\frac{\partial^{2}f}{\partial x_{k}\partial x_{i}} = (p - 1)\frac{\partial f}{\partial x_{i}}.$$

考虑到 $\frac{\partial f}{\partial x_{i}}$ 是 $p - 1$ 次齐次多项式，由于

$$\sum_{j}^{}\frac{\partial^{2}f}{\partial x_{i}\partial x_{k}}c_{ij} = \left\{ \begin{matrix}
0, & k \neq j, \\
H(f), & k = j,
\end{matrix} \right.\ $$

所以

$$\sum_{i}^{}\frac{\partial f}{\partial x_{i}}c_{ij} = \frac{1}{p - 1}\sum_{i,k}^{}x_{k}\frac{\partial^{2}f}{\partial x_{i}\partial x_{k}}c_{ij} = \frac{1}{p - 1}x_{j}H(f),$$

进而

$$\sum_{i,j}^{}\frac{\partial f}{\partial x_{i}}\frac{\partial f}{\partial x_{j}}c_{ij} = \frac{1}{p - 1}H(f)\sum_{j}^{}x_{j}\frac{\partial f}{\partial x_{j}} = \frac{p}{p - 1}fH(f).$$
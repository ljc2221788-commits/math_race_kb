chars=11692 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 级数与不等式 | part=1/3
<!-- src_book=《大学数学竞赛指导》 | volume=vol1 | chapter=# 级数与不等式 -->
# 级数与不等式

第9讲

大学数学竞赛指导

例 9.1 设 $(a_{1},a_{2},\cdots,a_{n})$ 与 $(b_{1},b_{2},\cdots,b_{n})$ 是两个不成比例的实数序列. $(x_{1},x_{2},\cdots,x_{n})$ 是满足 $\sum_{i = 1}^{n}a_{i}x_{i} = 0,\sum_{i = 1}^{n}b_{i}x_{i} = 1$ 的任一实数序列. 证明：

$$\left( \sum_{i = 1}^{n}x_{i}^{2} \right)\left\lbrack \sum_{i = 1}^{n}a_{i}^{2}\sum_{i = 1}^{n}b_{i}^{2} - \left( \sum_{i = 1}^{n}a_{i}b_{i} \right)^{2} \right\rbrack \geq \sum_{i = 1}^{n}a_{i}^{2}.$$

证 记 $a = \left\lbrack a_{1},a_{2},\cdots,a_{n} \right\rbrack,b = \left\lbrack b_{1},b_{2},\cdots,b_{n} \right\rbrack,x = \left\lbrack x_{1},x_{2},\cdots,x_{n} \right\rbrack$ . 由于 a,b 线性无关, 故存在着与 a,b 均垂直的 n 维矢量 y 以及实数 $\lambda,\mu$ 满足

$$\mathbf{x} = \lambda\mathbf{a} + \mu\mathbf{b} + \mathbf{y}.$$

上式两边分别点乘 $a,b$ 得方程组

$$\left\{ \begin{matrix}
\lambda\sum_{i = 1}^{n}a_{i}^{2} + \mu\sum_{i = 1}^{n}a_{i}b_{i} = 0, \\
\lambda\sum_{i = 1}^{n}a_{i}b_{i} + \mu\sum_{i = 1}^{n}b_{i}^{2} = 1,
\end{matrix} \right.\ $$

解之得

$$\lambda = - \frac{\sum_{i = 1}^{n}a_{i}b_{i}}{\sum_{i = 1}^{n}a_{i}^{2}\sum_{i = 1}^{n}b_{i}^{2} - \left( \sum_{i = 1}^{n}a_{i}b_{i} \right)^{2}},$$

$$\mu = \frac{\sum_{i = 1}^{n}a_{i}^{2}}{\sum_{i = 1}^{n}a_{i}^{2}\sum_{i = 1}^{n}b_{i}^{2} - \left( \sum_{i = 1}^{n}a_{i}b_{i} \right)^{2}}.$$

另一方面，由 $x = \lambda a + \mu b + y$ ，可得

$$\mathbf{x} \cdot \mathbf{x} = \lambda^{2}\mathbf{a} \cdot \mathbf{a} + \mu^{2}\mathbf{b} \cdot \mathbf{b} + \mathbf{y} \cdot \mathbf{y} + 2\lambda\mu\mathbf{a} \cdot \mathbf{b},$$

故 $x \cdot x \geq \lambda^{2}a \cdot a + \mu^{2}b \cdot b + 2\lambda\mu a \cdot b$ ，将 $\lambda,\mu$ 之值代入整理即得原不等式.

注 本题所采用的方法从几何上来看是不值一提的. 它与傅里叶级数理论中证明帕塞瓦尔 (Parseval) 方程的方法本质上是一致的.

例 9.2 设 n 是一自然数, $x_{i},\lambda_{i}(i = 1,2,\cdots,n)$ 是实数且满足

$$0 < x_{1} < x_{2} < \ldots < x_{n},\lambda_{i} \geq 0(i = 1,2,\ldots,n),\quad\sum_{i = 1}^{n}\lambda_{i} = 1.$$

证明： $(\lambda_{1}x_{1} + \lambda_{2}x_{2} + \ldots + \lambda_{n}x_{n})\left( \frac{\lambda_{1}}{x_{1}} + \frac{\lambda_{2}}{x_{2}} + \ldots + \frac{\lambda_{n}}{x_{n}} \right) \leq \frac{(x_{1} + x_{n})^{2}}{4x_{1}x_{n}}.$

证 注意到

$$\begin{aligned}
\frac{1}{x_{1}} + \frac{1}{x_{n}} - \sum_{i = 1}^{n}\frac{\lambda_{i}}{x_{i}} - \frac{1}{x_{1}x_{n}}\sum_{i = 1}^{n}\lambda_{i}x_{i} & = \sum_{i = 1}^{n}\lambda_{i}\left( \frac{1}{x_{1}} + \frac{1}{x_{n}} - \frac{1}{x_{i}} - \frac{x_{i}}{x_{1}x_{n}} \right) \\
 & = \sum_{i = 1}^{n}\lambda_{i}\frac{(x_{n} - x_{i})(x_{i} - x_{1})}{x_{1}x_{i}x_{n}},
\end{aligned}$$

于是由题设知

$$\frac{\lambda_{1}}{x_{1}} + \frac{\lambda_{2}}{x_{2}} + \ldots + \frac{\lambda_{n}}{x_{n}} + \frac{1}{x_{1}x_{n}}(\lambda_{1}x_{1} + \lambda_{2}x_{2} + \ldots + \lambda_{n}x_{n}) \leq \frac{1}{x_{1}} + \frac{1}{x_{n}}.$$

再利用 $2\sqrt{AB} \leq A + B$ ，可得

$$2\sqrt{\left( \frac{\lambda_{1}}{x_{1}} + \frac{\lambda_{2}}{x_{2}} + \ldots + \frac{\lambda_{n}}{x_{n}} \right)\frac{1}{x_{1}x_{n}}(\lambda_{1}x_{1} + \lambda_{2}x_{2} + \ldots + \lambda_{n}x_{n})} \leq \frac{1}{x_{1}} + \frac{1}{x_{n}}.$$

整理后即得

$$\left( \lambda_{1}x_{1} + \lambda_{2}x_{2} + \ldots + \lambda_{n}x_{n} \right)\left( \frac{\lambda_{1}}{x_{1}} + \frac{\lambda_{2}}{x_{2}} + \ldots + \frac{\lambda_{n}}{x_{n}} \right) \leq \frac{(x_{1} + x_{n})^{2}}{4x_{1}x_{n}}.$$

注 不等式 $\frac{\lambda_{1}}{x_{1}} + \frac{\lambda_{2}}{x_{2}} + \cdots + \frac{\lambda_{n}}{x_{n}} + \frac{1}{x_{1}x_{n}}(\lambda_{1}x_{1} + \lambda_{2}x_{2} + \cdots + \lambda_{n}x_{n}) \leq \frac{1}{x_{1}} + \frac{1}{x_{n}}$ 的几何意义为质点组 $\lambda_{i}\left( x_{i},\frac{1}{x_{i}} \right)(i = 1,2,\cdots,n)$ 的质心 $\left( \lambda_{1}x_{1} + \lambda_{2}x_{2} + \cdots + \lambda_{n}x_{n},\frac{\lambda_{1}}{x_{1}} + \frac{\lambda_{2}}{x_{2}} + \cdots + \frac{\lambda_{n}}{x_{n}} \right)$ 位于连接 $\lambda_{1}\left( x_{1},\frac{1}{x_{1}} \right),\lambda_{n}\left( x_{n},\frac{1}{x_{n}} \right)$ 两点的直线的下方.这一结论对一般的凸函数也成立.因此,本题的结论可以推广为:若 $f(x)$ 是 $(0, + \infty)$ 中正的单调递减的凸函数,n是一自然数, $x_{i},\lambda_{i}(i = 1,2,\cdots,n)$ 是实数,且满足

$$0 < x_{1} < x_{2} < \ldots < x_{n};\quad\lambda_{i} \geq 0(i = 1,2,\ldots,n),\quad\sum_{i = 1}^{n}\lambda_{i} = 1,$$

则

$$\begin{aligned}
 & (\lambda_{1}x_{1} + \lambda_{2}x_{2} + \ldots + \lambda_{n}x_{n})(\lambda_{1}f(x_{1}) + \lambda_{2}f(x_{2}) + \ldots + \lambda_{n}f(x_{n})) \\
 & \leq \frac{(x_{n}f(x_{1}) - x_{1}f(x_{n}))^{2}}{4(x_{n} - x_{1})(f(x_{1}) - f(x_{n}))}.
\end{aligned}$$

另外,由于离散情形下的求和对应于连续情形下的求积分,因而本题有一个积分型的版本:

设 $f(x)$ 是 $\lbrack a,b\rbrack$ 上的连续函数，且 $0 < m \leq f(x) \leq M$ ，则

$$\int_{a}^{b}f(x)dx\int_{a}^{b}\frac{1}{f(x)}dx \leq \frac{(M + m)^{2}}{4Mm}(a - b)^{2}.$$

例 9.3 设 $f(x_{1},x_{2},\cdots,x_{5}) = x_{1}x_{2} + x_{2}x_{3} + \cdots + x_{5}x_{1}$ . 证明： $\max\left\{ f(x_{1},x_{2},\cdots,x_{5}):x_{1} \geq 0,x_{2} \geq 0,x_{3} \geq 0,x_{4} \geq 0,x_{5} \geq 0,\sum_{i = 1}^{5}x_{i} = 1 \right\}$ $= \frac{1}{4}.$

证 方法1 设 $f(x_{1},x_{2},\cdots,x_{5})$ 在 $(\xi_{1},\xi_{2},\cdots,\xi_{5})$ 处达到最大. 若诸 $\xi_{i}$ 皆不为0，由

$$f\left( \frac{1}{5},\frac{1}{5},\ldots,\frac{1}{5} \right) < f\left( \frac{1}{2},\frac{1}{2},0,0,0 \right)$$

知，存在 $i \in \{ 1,2,3,4,5\}$ ，使得 $\xi_{i} \neq \xi_{i + 2}$ ，（否则，容易推出 $\xi_{1} = \xi_{2} = \cdots = \xi_{5} = \frac{1}{5}$ ）不妨设 $\xi_{1} < \xi_{3}$ 。那么，对任何绝对值足够小的实数 $\alpha$ ，由

$$f(\xi_{1} + \alpha,\xi_{2},\xi_{3} - \alpha,\xi_{4},\xi_{5}) \leq f(\xi_{1},\xi_{2},\xi_{3},\xi_{4},\xi_{5})$$

可得

$$\alpha\xi_{5} - \alpha\xi_{4} \leq 0.$$

由于实数 $\alpha$ 的符号可变，故只能是 $\xi_{4} = \xi_{5}$ 。再由

$$f(\xi_{1},\xi_{2},\xi_{3},\xi_{4} + \alpha,\xi_{5} - \alpha) \leq f(\xi_{1},\xi_{2},\xi_{3},\xi_{4},\xi_{5})$$

可得

$$\alpha\xi_{3} - \alpha\xi_{1} - \alpha^{2} \leq 0.$$

但是，当 $\alpha \in (0,\xi_{3} - \xi_{1})$ 时此式不可能成立。因此，只能有某 $\xi_{i}$ 为 0，不妨设 $\xi_{5} = 0$ 。这样

$$\begin{aligned}
f(\xi_{1},\xi_{2},\xi_{3},\xi_{4},\xi_{5}) & = \xi_{1}\xi_{2} + \xi_{2}\xi_{3} + \xi_{3}\xi_{4} \leq \xi_{1}\xi_{2} + \xi_{2}\xi_{3} + \xi_{3}\xi_{4} + \xi_{4}\xi_{1} \\
 & = (\xi_{1} + \xi_{3})(\xi_{2} + \xi_{4}) \\
 & \leq \frac{1}{4}(\xi_{1} + \xi_{2} + \xi_{3} + \xi_{4})^{2} = \frac{1}{4},
\end{aligned}$$

故 $f(x_{1},x_{2},\cdots,x_{5})$ 在 $\left( \frac{1}{2},\frac{1}{2},0,0,0 \right)$ 处达到最大值 $\frac{1}{4}$ .

方法 2 设 $f(x_{1},x_{2},\cdots,x_{5})$ 在 $(\xi_{1},\xi_{2},\cdots,\xi_{5})$ 处达到最大. 若诸 $\xi_{i}$ 皆不为 0, 那么对任何绝对值足够小的实数 $\alpha$ , 由

$$f(\xi_{1},\xi_{2},\xi_{3} + \alpha,\xi_{4},\xi_{5} - \alpha) \leq f(\xi_{1},\xi_{2},\xi_{3},\xi_{4},\xi_{5})$$

可得

$$\alpha\xi_{2} - \alpha\xi_{1} \leq 0,$$

由于实数 $\alpha$ 的符号可变，故只能是 $\xi_{1} = \xi_{2}$ 。类似地，可得 $\xi_{2} = \xi_{3} = \xi_{4} = \xi_{5}$ ，这与

$$f\left( \frac{1}{5},\frac{1}{5},\ldots,\frac{1}{5} \right) < f\left( \frac{1}{2},\frac{1}{2},0,0,0 \right)$$

矛盾. 此矛盾说明只能有某 $\xi_{i}$ 为0, 不妨设 $\xi_{5} = 0$ . 以下与方法1相同.

注 本题介绍的两种方法都可以推广到 $n > 5$ 的情形.

例9.4 证明： $\int_{0}^{\frac{\pi}{2}}\sqrt{1 + a\sin^{2}x}dx \geq \frac{\pi}{4}(1 + \sqrt{1 + a})(a > 0).$

证 方法1 $\int_{0}^{\frac{\pi}{2}}\sqrt{1 + a\sin^{2}x}dx = \int_{0}^{\frac{\pi}{2}}\sqrt{(1 + a)\sin^{2}x + \cos^{2}x}\sqrt{\sin^{2}x + \cos^{2}x}dx$ $\geq \int_{0}^{\frac{\pi}{2}}\left\lbrack \sqrt{1 + a}\sin^{2}x + \cos^{2}x \right\rbrack dx$ $= \frac{\pi}{4}(1 + \sqrt{1 + a}).$

注 证明中利用了不等式

$$(a_{1}b_{1} + a_{2}b_{2})^{2} \leq (a_{1}^{2} + a_{2}^{2})(b_{1}^{2} + b_{2}^{2}).$$

方法2 记

$$\varphi(a) = \int_{0}^{\frac{\pi}{2}}\sqrt{1 + a\sin^{2}x}dx - \frac{\pi}{4}(1 + \sqrt{1 + a}),\quad a \geq 0.$$

由

$$\varphi'(a) = \int_{0}^{\frac{\pi}{2}}\frac{\sin^{2}xdx}{2\sqrt{1 + a\sin^{2}x}} - \frac{\pi}{8\sqrt{1 + a}} \geq \int_{0}^{\frac{\pi}{2}}\frac{\sin^{2}xdx}{2\sqrt{1 + a}} - \frac{\pi}{8\sqrt{1 + a}} = 0$$

知 $\varphi(a)$ 单调递增，故 $\varphi(a) \geq \varphi(0) = 0(a \geq 0)$ ，即

$$\int_{0}^{\frac{\pi}{2}}\sqrt{1 + a\sin^{2}x}dx \geq \frac{\pi}{4}(1 + \sqrt{1 + a}),\quad a > 0.$$

例9.5 证明： $\sum_{k = 1}^{n}\frac{1}{2^{n + k}}C_{n + k}^{k} = 1.$

证 注意到 $\frac{1}{2^{n + k}}C_{n + k}^{k}$ 是多项式 $\left( \frac{1 + x}{2} \right)^{n + k}$ 中 $x^{n}$ 的系数. 又

$$\sum_{k = 0}^{n}\left( \frac{1 + x}{2} \right)^{n + k} = 2\left( \frac{1 + x}{2} \right)^{n}\left\lbrack 1 - \left( \frac{1 + x}{2} \right)^{n + 1} \right\rbrack\frac{1}{1 - x}$$

$$\begin{aligned}
 & = 2\left( \frac{1 + x}{2} \right)^{n}(1 + x + x^{2} + \ldots) \\
 & - 2\left( \frac{1 + x}{2} \right)^{2n + 1}(1 + x + x^{2} + \ldots),
\end{aligned}$$

因此， $\sum_{k = 0}^{n}\frac{1}{2^{n + k}}C_{n + k}^{n} = \sum_{k = 0}^{n}\frac{2}{2^{n}}C_{n}^{k} - \sum_{k = 0}^{n}\frac{2}{2^{2n + 1}}C_{2n + 1}^{k}$ $= 2 - \frac{1}{2^{2n + 1}}\sum_{k = 0}^{n}\lbrack C_{2n + 1}^{k} + C_{2n + 1}^{2n + 1 - k}\rbrack$ $= 2 - \frac{1}{2^{2n + 1}}\sum_{k = 0}^{2n + 1}C_{2n + 1}^{k} = 2 - 1 = 1.$

注 证明中利用了恒等式

$$\sum_{k = 0}^{\infty}a_{k}x^{k} \cdot \sum_{k = 0}^{\infty}b_{k}x^{k} = \sum_{n = 0}^{\infty}{\sum_{k = 0}^{n}a_{k}}b_{n - k}x^{n}.$$

例 9.6 证明：若正项级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，则级数 $\sum_{n = 1}^{\infty}\frac{a_{n}}{a_{n} + a_{n + 1} + \cdots}$ 发散.

证记

$$S_{n} = a_{1} + a_{2} + \ldots + a_{n},\quad n = 1,2,\ldots,\quad S_{0} = 0,$$

$$S = \sum_{n = 1}^{\infty}S_{n},\quad R_{n} = S - S_{n},\quad n = 0,1,2,\ldots.$$

于是

$$\begin{aligned}
\sum_{n = 1}^{N}\frac{a_{n}}{a_{n + 1} + a_{n + 2} + \cdots} & = \sum_{n = 1}^{N}\frac{R_{n - 1} - R_{n}}{R_{n}} \geq \sum_{n = 1}^{N}{\int_{R_{n}}^{R_{n - 1}}\frac{dx}{x}} \\
 & = \int_{R_{N}}^{R_{0}}\frac{dx}{x} = \ln\frac{R_{0}}{R_{N}} = \ln\frac{S}{S - S_{N}}.
\end{aligned}$$

由 $\lim_{N \rightarrow \infty}S_{N} = S$ 知级数

$$\sum\frac{a_{n}}{a_{n + 1} + a_{n + 2} + \cdots}$$

发散. 接下来, 若

$$\lim_{n \rightarrow \infty}\frac{R_{n}}{R_{n - 1}} = 1,$$

那么，级数 $\sum\frac{a_{n}}{R_{n - 1}}$ 与级数 $\sum\frac{a_{n}}{R_{n}}$ 的敛散性相同，因而，级数 $\sum\frac{a_{n}}{R_{n - 1}}$ 发散；若 $\lim_{n \rightarrow \infty}\frac{R_{n}}{R_{n - 1}} \neq 1$ ，那么 $\lim_{n \rightarrow \infty}\frac{a_{n}}{R_{n - 1}} \neq 0$ ，因而级数 $\sum\frac{a_{n}}{R_{n - 1}}$ 发散.

例9.7 证明：若 $\{ p_{n}\}_{n = 0}^{\infty}$ 是一严格单调递增的自然数列，则 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{p_{0}p_{1}\cdots p_{n}}$ 是无理数.

证 反设 $\frac{\alpha}{\beta} = \sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{p_{0}p_{1}\cdots p_{n}},\alpha,\beta$ 均是自然数.于是

$$\frac{1}{p_{0}} - \frac{1}{p_{0}p_{1}} < \frac{\alpha}{\beta} < \frac{1}{p_{0}}.$$

再由

$$\frac{1}{p_{0}} - \frac{1}{p_{0}p_{1}} - \frac{1}{p_{0} + 1} = \frac{p_{1} - p_{0} - 1}{p_{0}p_{1}(p_{0} + 1)} \geq 0$$

知

$$\frac{1}{p_{0} + 1} < \frac{\alpha}{\beta} < \frac{1}{p_{0}},$$

因而， $\beta - \alpha p_{0} < \alpha$ 。注意到

$$\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{p_{1}p_{2}\cdots p_{n}} = 1 - \frac{\alpha p_{0}}{\beta},$$

而

$$1 - \frac{\alpha p_{0}}{\beta} = \frac{\beta - \alpha p_{0}}{\beta}$$

是一个分子小于 $\alpha$ 的分数. 递推下去, 可知

$$\sum_{n = \alpha}^{\infty}\frac{( - 1)^{n - \alpha}}{p_{\alpha}p_{\alpha + 1}\cdots p_{n}} \leq 0.$$

但是，这与

$$\frac{1}{p_{\alpha} + 1} < \sum_{n = \alpha}^{\infty}\frac{( - 1)^{n - \alpha}}{p_{\alpha}p_{\alpha + 1}\cdots p_{n}} < \frac{1}{p_{\alpha}}$$

矛盾. 问题得证.

注 利用本题的结论可知,对任何自然数 q, $\sin\frac{1}{q}$ 是无理数.

例9.8 证明：球面上连接两定点的可微路径中以过这两点的大圆劣弧的长度最短.

证 不妨设单位球面上的两定点 $P_{1},P_{2}$ 位于同一经线 $\varphi = \varphi_{0}$ 上， $P_{1},P_{2}$ 的纬度分别为 $\psi_{1},\psi_{2}$ . 那么，连接 $P_{1},P_{2}$ 的曲线方程可以表示为

$$P(t) = (\cos\varphi\cos\psi,\sin\varphi\cos\psi,\sin\psi),\quad\varphi = \varphi(t),\psi = \psi(t),$$

其中， $t_{1} \leq t \leq t_{2}P(t_{1}) = P_{1},P(t_{2}) = P_{2}.$ 于是，连接 $P_{1},P_{2}$ 的曲线段之长 $l$ 满足

$$l = \int_{t_{1}}^{t_{2}}\sqrt{{\dot{\varphi}}^{2}\cos^{2}\psi + {\dot{\psi}}^{2}}dt \geq \int_{t_{1}}^{t_{2}}|\dot{\psi}|dt \geq \left| \int_{t_{1}}^{t_{2}}\dot{\psi}dt \right| = |\psi(t_{2}) - \psi(t_{1})|.$$

例9.9 若一条光滑曲线段将单位圆盘分成面积相等的两部分，则此曲线段之长不小于2.

证 任取该圆盘的一直径 $PQ$ . 若曲线段 $AD$ 与两半径 $OP,OQ$ 之交均非空, 则必有 $|AD| \geq 2$ . 事实上, 若记曲线段 $AD$ 与 $OP,OQ$ 的交点分别为 $B,C$ , 那么在 $\bigtriangleup ABO$ 中,

$$\mid AB \mid + \mid BO \mid \geq \mid AO \mid .$$

因此，
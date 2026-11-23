chars=11423 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 数学分析 | part=3/6
则令

$$b_{1} = \frac{a + b}{2},\quad a_{1} = a,$$

于是有

$$f(a_{1}) > a_{1},\quad f(b_{1}) < b_{1},$$

且

$$b_{1} - a_{1} = \frac{b - a}{2},$$

再将 $\lbrack a_{1},b_{1}\rbrack$ 两等分，若

$$f\left( \frac{a_{1} + b_{1}}{2} \right) = \frac{a_{1} + b_{1}}{2},$$

则命题得证. 若不然, 如果

$$f\left( \frac{a_{1} + b_{1}}{2} \right) > \frac{a_{1} + b_{1}}{2},$$

则令

$$a_{2} = \frac{a_{1} + b_{1}}{2},\quad b_{2} = b_{1},$$

如果

$$f\left( \frac{a_{1} + b_{1}}{2} \right) < \frac{a_{1} + b_{1}}{2},$$

则令

$$b_{2} = \frac{a_{1} + b_{1}}{2},a_{2} = a_{1};$$

以此类推,若有某个 n 使得

$$f\left( \frac{a_{n} + b_{n}}{2} \right) = \frac{a_{n} + b_{n}}{2},$$

则命题得证；否则，可得到数列 $\{ a_{n}\},\{ b_{n}\}$ 满足

(1) $\left\lbrack a_{n},b_{n} \right\rbrack \subset \lbrack a,b\rbrack$ 且单调下降；

(2) $b_{n} - a_{n} = \frac{b - a}{2^{n}} \rightarrow 0;$

(3) $f(a_{n}) > a_{n},f(b_{n}) < b_{n}$ .

由区间套定理有 $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}b_{n} = c \in \lbrack a,b\rbrack$ 又由于 $f(x)$ 的单调性，有

$$a_{n} < f(a_{n}) \leq f(c) \leq f(b_{n}) < b_{n},$$

在上式中令 $n \rightarrow \infty$ 得到 $f(c) = c$ .

注 区间套定理是数学分析中一个十分有用的定理,灵活地运用区间套定理常常能解决一些其他方法难以解决的问题,例如上题.

例7.17 设 $\lim_{x \rightarrow 0}f(x) = 0$ ，且 $f(x) - f\left( \frac{x}{2} \right) = o(x)$ ，证明： $f(x) = o(x)$

证 设 $f(x) - f\left( \frac{x}{2} \right) = \varepsilon(x)x$ ，则

$$\begin{aligned}
 & \lim_{x \rightarrow 0}\varepsilon(x) = 0, \\
 & f(x) = f\left( \frac{x}{2} \right) + \varepsilon(x)x = f\left( \frac{x}{4} \right) + \varepsilon\left( \frac{x}{2} \right)\frac{x}{2} + \varepsilon(x)x = \ldots \\
 & \quad\quad = x\varepsilon(x) + \frac{x}{2}\varepsilon\left( \frac{x}{2} \right) + \ldots + \frac{x}{2^{n}}\varepsilon\left( \frac{x}{2^{n}} \right) + f\left( \frac{x}{2^{n + 1}} \right), \\
 & \frac{f(x)}{x} = \varepsilon(x) + \frac{1}{2}\varepsilon\left( \frac{x}{2} \right) + \ldots + \frac{1}{2^{n}}\varepsilon\left( \frac{x}{2^{n}} \right) + \frac{1}{x}f\left( \frac{x}{2^{n + 1}} \right),
\end{aligned}$$

即

$$\frac{f(x)}{x} = \sum_{n = 1}^{\infty}\frac{1}{2^{n - 1}}\varepsilon\left( \frac{x}{2^{n - 1}} \right),$$

可得

$$\left| \frac{f(x)}{x} \right| \leq \sum_{n = 1}^{\infty}\frac{1}{2^{n - 1}}\left| \varepsilon\left( \frac{x}{2^{n - 1}} \right) \right|,$$

$$\overline{\lim_{x \rightarrow 0}}\left| \frac{f(x)}{x} \right| \leq \overline{\lim_{x \rightarrow 0}}\sum_{n = 1}^{\infty}\frac{1}{2^{n - 1}}\left| \epsilon\left( \frac{x}{2^{n - 1}} \right) \right|,$$

因 $\lim_{x \rightarrow 0}\varepsilon(x) = 0$ ，故有

\$\$ \\varlimsup\_ {x \\rightarrow 0} \\left\| \\frac {f (x)}{x} \\right\| = 0, \$\$

亦即 $f(x) = o(x)$ ，证毕。

例7.18 设 $f(x)$ 在 $(a, + \infty)$ 上定义且在每一有限区间上有界，证明：如果 $\lim_{x \rightarrow + \infty}(f(x + 1) - f(x)) = + \infty$ ，则 $\lim_{x \rightarrow + \infty}\frac{f(x)}{x} = + \infty$ .

证 任取 $M > 0,\exists x_{0},x \geq x_{0}$ 时有 $f(x + 1) - f(x) \geq M$ , 设

$f(x)$ 在 $\lbrack x_{0},x_{0} + 1\rbrack$ 上有界为 $A$ ，即 $|f(x)| \leq A,\forall x \in \lbrack x_{0},x_{0} + 1\rbrack$ . 又 $\forall n,f(x_{0} + n) - f(x_{0}) \geq nM.\forall y \geq x_{0}$ ，令 $y = x_{0} + n + r,0 \leq r < 1$ ，则

$$f(y) = f(x_{0} + n + r) - f(x_{0} + r) + f(x_{0} + r) \geq nM + f(x_{0} + r)$$

从而

$$\frac{f(y)}{y} \geq \frac{y - x_{0} - r}{y}M + \frac{f(x_{0} + r)}{y} \geq M - \frac{x_{0} + r}{y}M - \frac{A}{y},$$

于是有 $\lim_{y \rightarrow + \infty}\frac{f(y)}{y} \geq M$ ，即 $\lim_{y \rightarrow + \infty}\frac{f(y)}{y} = + \infty.$

例7.19 设 $f(x)$ 在 $\lbrack a,b\rbrack$ 上定义，对任意的 $\lbrack x_{1},x_{2}\rbrack \subset \lbrack a,b\rbrack$ ，对介于 $f(x_{1})$ 与 $f(x_{2})$ 之间的任意常数 $l$ ，方程 $f(x) = l$ 在 $\lbrack x_{1},x_{2}\rbrack$ 内有且仅有有限多个解，试证明： $f(x)$ 在 $\lbrack a,b\rbrack$ 上连续。

证 若不然, 设 $f(x)$ 在 $x_{0}$ 不连续, 则 $\exists\delta > 0$ 及点列 $\{ x_{n}\} \subset \lbrack a,b\rbrack$ , 使得 $x_{n} \rightarrow x_{0}$ , 但 $|f(x_{n}) - f(x_{0})| \geq \delta > 0$ . 不妨设 $\forall n,f(x_{n}) - f(x_{0}) \geq \delta$ . 否则, 考虑 $- f(x)$ 或取子列, 由于 $x_{n} \rightarrow x_{0}$ , 故可找到子列 $\{ x_{n_{k}}\}$ , 使得 $\{ x_{n_{k}}\}$ 单调上升到 $x_{0}$ , 或 $\{ x_{n_{k}}\}$ 单调下降到 $x_{0}$ . 不妨设 $\{ x_{n_{k}}\}$ 单调上升到 $x_{0}$ , 考虑 $\lbrack x_{n_{1}},x_{0}\rbrack \subset \lbrack a,b\rbrack$ , 设 $l = f(x_{0}) + \frac{\delta}{2},f(x) = l$ 在 $\lbrack x_{n_{1}},x_{0}\rbrack \subset \lbrack a,b\rbrack$ 中有且仅有有限多个解, 故必有 $y \in \lbrack x_{n_{1}},x_{0}\rbrack$ , 使得 $f(x) = l$ 在 $\lbrack y,x_{0}\rbrack$ 中无解. 但由于 $x_{n} \rightarrow x_{0}(n \rightarrow \infty)$ , 故必有 $k_{0}$ , 使得 $y < x_{n_{k_{0}}} < x_{0}$ , 于是 $f(x) = l$ 在 $\lbrack x_{n_{k_{0}}},x_{0}\rbrack$ 上无解. 但$f(x_{n_{k_{0}}}) - f(x_{0}) \geq \delta,f(x) = l$ 在 $\lbrack f(x_{0}),f(x_{n_{k_{0}}})\rbrack$ 中应有解，矛盾.问题得证

例7.20 证明： $f(x) = \cos^{2}x + \cos x^{2}$ 不是周期函数.

证 若不然, 设 $T$ 为其周期, 注意到 $f(x)$ 在 $\lbrack - T,T\rbrack$ 上一致连续, $\forall\varepsilon > 0$ , $\exists\delta > 0(\delta < T)$ , 使得 $x_{1},x_{2} \in \lbrack - T,T\rbrack,|x_{2} - x_{1}| < \delta$ 时, 有 $|f(x_{2}) - f(x_{1})| < \varepsilon$ . 我们有 $f(x)$ 在 $( - \infty, + \infty)$ 上一致连续, 任取 $y_{2},y_{1} \in ( - \infty, + \infty),|y_{2} - y_{1}| < \delta$ , 令 $y_{i} = m_{i}T + r_{i},0 \leq r_{i} < T$ , 不妨设 $y_{2} > y_{1}$ . 若 $m_{2} = m_{1},|r_{2} - r_{1}| < \delta$ , 则有

$$\mid f(y_{2}) - f(y_{1}) \mid = \mid f(r_{2}) - f(r_{1}) \mid < \varepsilon;$$

若 $m_{2} > m_{1}$ ，则有

$$\delta \geq y_{2} - y_{1} = (m_{2} - m_{1})T + r_{2} - r_{1} > (m_{2} - m_{1} - 1)T,$$

于是有

$$m_{2} = m_{1} + 1,\quad y_{2} - y_{1} = r_{2} - (r_{1} - T),$$

可得

$$\mid f(y_{2}) - f(y_{1}) \mid = \mid f(r_{2}) - f(r_{1} - T) \mid < \varepsilon,$$

故有 $f(x)$ 在 $( - \infty,\infty)$ 上一致连续.

但取 $x_{n} = \sqrt{2n\pi},y_{n} = \sqrt{2n\pi + \frac{\pi}{2}}$ ，则有

$$\mid x_{n} - y_{n} \mid \rightarrow 0,\quad \mid f(x_{n}) - f(y_{n}) \mid \rightarrow 1,$$

于是 f 不一致连续, 矛盾. 问题得证.

例 7.21 $f(x)$ 为闭区间 $\lbrack a,b\rbrack$ 上的连续函数，那么 $m(x) = \inf\{ f(t):t \in \lbrack a,x\rbrack\}$ 亦为闭区间 $\lbrack a,b\rbrack$ 上的连续函数.

证 由 $f(x)$ 为闭区间 $\lbrack a,b\rbrack$ 上的连续函数知， $f(x)$ 在 $\lbrack a,b\rbrack$ 上一致连续。因而对任何正数 $\varepsilon$ ，存在着正数 $\delta$ ，使得对任何 $\lbrack a,b\rbrack$ 中的 $x_{1},x_{2}$ ，只要 $|x_{1} - x_{2}| < \delta$ ，就有

$$\mid f(x_{1}) - f(x_{2}) \mid < \varepsilon.$$

再由连续函数的性质知

$$m(x) = \min\{ f(t):t \in \lbrack a,x\rbrack\},$$

因此，当 $|x_{1} - x_{2}| < \delta$ 时，不妨设 $x_{1} < x_{2}$ 。若 $m(x_{2}) = f(t_{2})(t_{2} \in \lbrack a,x_{1}\rbrack)$ ，那么 $m(x_{1}) = m(x_{2})$ ；若 $m(x_{2}) = f(t_{2})(t_{2} \in \lbrack x_{1},x_{2}\rbrack)$ ，那么 $0 \leq m(x_{1}) - m(x_{2}) \leq f(x_{1}) - f(t_{2}) < \varepsilon$ 。

例 7.22 设 $n_{1},n_{2},\cdots,n_{k},\cdots$ 是一单调不减的自然数列，则序列

$$\frac{n_{1}}{1 + n_{1}},\quad\frac{n_{2}}{2 + n_{2}},\quad\ldots,\quad\frac{n_{k}}{k + n_{k}},\quad\ldots$$

的所有极限点构成一个闭区间.

证 令 $x_{k} = \frac{n_{k}}{k + n_{k}}$ ，记 $m = \lim_{n \rightarrow \infty}x_{k},M = {\overline{\lim}}_{n \rightarrow \infty}x_{k}$ ，取子列 $\{ x_{m_{k}}\}$ 及 $\{ x_{l_{k}}\}$ 满足

$$\lim_{k \rightarrow \infty}x_{m_{k}} = M,\quad\lim_{k \rightarrow \infty}x_{l_{k}} = m,\quad m_{1} < l_{1} < m_{2} < l_{2} < \ldots,$$

$\alpha \in (m,M),\forall\varepsilon > 0,\exists k_{0}$ ，使得 $k \geq k_{0}$ 时，

$$\mid x_{m_{k}} - M \mid < \frac{\varepsilon}{2},\quad \mid x_{l_{k}} - m \mid < \frac{\varepsilon}{2},$$

当 $k \geq k_{0}$ 时，考虑数列 $x_{m_{k}},x_{m_{k} + 1},\cdots,x_{l_{k}}$ ，这个数列中必有 $p_{k}$ ，使得 $|x_{p_{k}} - \alpha| \leq \varepsilon$ 。若不然，设 $x_{m_{k}},x_{m_{k} + 1},\cdots,x_{l_{k}}$ 均在 $(\alpha - \varepsilon,\alpha + \varepsilon)$ 之外，注意到 $x_{m_{k}}$ 在 $(\alpha - \varepsilon,\alpha + \varepsilon)$ 的右边，而 $x_{l_{k}}$ 在 $(\alpha - \varepsilon,\alpha + \varepsilon)$ 的左边，从而有 $p_{k}$ 使得 $x_{p_{k}}$ 落在 $(\alpha - \varepsilon,\alpha + \varepsilon)$ 的右边，而 $x_{p_{k} + 1}$ 落在 $(\alpha - \varepsilon,\alpha + \varepsilon)$ 的左边，于是有 $\frac{1}{p_{k}} > x_{p_{k}} - x_{p_{k} + 1} \geq 2\varepsilon$ 。在上式中取 $k \rightarrow \infty$ 得 $\varepsilon \leq 0$ ，矛盾，从而证明了 $\alpha$ 为 $\{ x_{k}\}$ 的极限点。

## 微分与积分

例8.1 设 $f(x)(x \in \mathbb{R})$ 处处可导, $f(0) = 0$ 且 $|f'(x)| \leq \lambda|f(x)|$ 对所有 $x \in \mathbb{R}$ 均成立, 其中, $\lambda$ 是一正的常数. 证明: $f(x) \equiv 0(x \in \mathbb{R})$ .

证 方法1 设

$$\max\left\{ \mid f(x) \mid :0 \leq x \leq \frac{1}{2\lambda} \right\} = \mid f(x_{0}) \mid ,\quad 0 \leq x_{0} \leq \frac{1}{2\lambda}.$$

由拉格朗日中值定理可知

$$\begin{aligned}
|f(x_{0})| = & |f(x_{0}) - f(0)| = |f'(\xi)x_{0}| \leq |\lambda f(\xi)x_{0}| \\
 & \leq \left| \lambda f(x_{0})\frac{1}{2\lambda} \right| = \frac{|f(x_{0})|}{2},0 \leq \xi \leq x_{0},
\end{aligned}$$

因而 $f(x_{0}) = 0$ ，进而

$$f(x) \equiv 0,\quad 0 \leq x \leq \frac{1}{2\lambda}.$$

递推可知

$$f(x) \equiv 0,\quad x \in \mathbb{R}.$$

方法2 记

$$g(x) = f^{2}(x),\quad x \in \mathbb{R},\quad\mu = 2\lambda.$$

由 $2ff' = (f^{2})'$ 及 $|f'(x)| \leq \lambda|f(x)|$ ，可知

$$\mid g'(x) \mid \leq \mu g(x),\quad x \in \mathbb{R},$$

即

$$- \mu g(x) \leq g'(x) \leq \mu g(x),\quad x \in \mathbb{R}.$$

由

$$g'(x) \leq \mu g(x),\quad x \in \mathbb{R}$$

可得 $(e^{- \mu x}g(x))' \leq 0(x \in \mathbb{R})$ ，因而， $e^{- \mu x}g(x)(x \in \mathbb{R})$ 是单调递减的，故 $g(x) \geq 0(x \leq 0),g(x) \leq 0(x \geq 0)$ ；另一方面，由

大学数学竞赛指导

$$- \mu g(x) \leq g'(x),\quad x \in \mathbb{R},$$

可得 $(e^{\mu x}g(x))' \geq 0(x \in \mathbb{R})$ .

因而 $\mathbf{e}^{\mu x}g(x),(x \in \mathbb{R})$ 单调递增，故 $g(x) \leq 0(x \leq 0),g(x) \geq 0(x \geq 0)$ .综合两方面可得 $g(x) \equiv 0(x \in \mathbb{R})$ ，进而 $f(x) \equiv 0(x \in \mathbb{R})$

注 利用方法2中介绍的方法可以证明下面的结论：

设 $f(x)(x \in \mathbb{R})$ 处处可导, $f(0) = 0$ 且 $f'(x) \leq \lambda(x)|f(x)|(x \in \mathbb{R})$ , 其中 $\lambda(x)$ 是一非负的在任何有限区间上都可积的函数. 证明 $f(x) \equiv 0(x \in \mathbb{R})$ .

例 8.2 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，在 $(0,1)$ 中可微且 $f(0) = 0,f(1) = 1$ . 又 n 是一自然数， $k_{1},k_{2},\cdots,k_{n}$ 是 n 个任意的正数. 证明：在 $(0,1)$ 中存在着 n 个两两互不相同的 $x_{1},x_{2},\cdots,x_{n}$ ，满足方程

$$\sum_{i = 1}^{n}\frac{k_{i}}{f'(x_{i})} = \sum_{i = 1}^{n}k_{i}.$$

证 不妨设 $\sum_{i = 1}^{n}k_{i} = 1$ . 若 $f(x) = x(0 \leq x \leq 1)$ , 结论明显成立. 否则, 由 $f(0) = 0,f(1) = 1$ 知在 $(0,1)$ 中存在 $\xi,\eta$ 使得

$$f'(\xi) < 1,\quad f'(\eta) > 1.$$

于是，由达布(Darboux)定理知存在着正实数 $\delta$ ，使得

$$Imf' \supset \lbrack 1 - \delta,1 + \delta\rbrack,\quad 0 < \delta < 1.$$

注意到，当自然数 $p$ 充分大时，

$$\sum_{i = 2}^{n}\frac{k_{i}}{1 - \frac{\delta}{ip}} < 1.$$

令

$$u_{i} = 1 - \frac{\delta}{ip},\quad i = 2,3,\ldots,n,\quad u_{1} = \frac{k_{1}}{1 - \sum_{i = 2}^{n}\frac{k_{i}}{u_{i}}}.$$

那么由 $u_{1} > 1,u_{i} < 1(i = 2,3,\cdots,n)$ 知诸 $u_{i}$ 两两不相等；由诸 $u_{i}$ 的定义知

$$\sum_{i = 1}^{n}\frac{k_{i}}{u_{i}} = 1;$$

再由 $\lim_{p \rightarrow \infty}u_{i} = 1(i = 1,2,\cdots,n)$ 知当 p 充分大时，诸 $u_{i}$ 均位于 $\lbrack 1 - \delta,1 + \delta\rbrack$ 之中，从而位于 $Imf'$ 之中。故存在着 $x_{i} \in (0,1)$ ，使得 $f'(x_{i}) = u_{i}(i = 1,2,\cdots,n)$ 。当然这些 $x_{i}$ 是两两不同的。

例8.3 证明：球极投影是保角映射.

证 球极投影是一从 $\mathbb{R}^{3}$ 中的单位球面(去掉北极点)到 $\mathbb{R}^{3}$ 中的 $xy$ 平面的映射. 对单位球面上任意一不为北极的点, 球极投影将其映射到北极点与该点连线延长后与 $xy$ 平面的交点. 设 $\varphi:S^{2}\backslash\{(0,0,1)\} \rightarrow \mathbb{R}^{2}$ 为球极投影， $\psi:\mathbb{R}^{2} \rightarrow S^{2}\backslash\{(0,0,1)\}$ 为其逆映射. 那么，

$$\begin{matrix}
\varphi(\xi,\eta,\zeta) = \left( \frac{\xi}{1 - \zeta},\frac{\eta}{1 - \zeta},0 \right), \\
\psi(x,y,0) = \left( \frac{2x}{x^{2} + y^{2} + 1},\frac{2y}{x^{2} + y^{2} + 1},\frac{x^{2} + y^{2} - 1}{x^{2} + y^{2} + 1} \right).
\end{matrix}$$

若 $(x(t),y(t),0)(t \in I)$ 是 $\mathbb{R}^{2}$ 中过 $P_{0}(x(t_{0}),y(t_{0}),0)$ 的一条光滑曲线，那么 $\psi(x(t),y(t),0)(t \in I)$ 是 $S^{2}\backslash\{(0,0,1)\}$ 中过 $\psi(P_{0})$ 的一条光滑曲线.

记曲线 $(x(t),y(t),0)(t \in I)$ 在 $P_{0}$ 处的切向量为 $\mathbf{v}$ ，曲线 $\psi(x(t),y(t),0)(t \in I)$ 在 $\psi(P_{0})$ 处对应的切向量为 $\mathbf{w},\mathbf{u} = \lbrack x(t_{0}),y(t_{0}), - 1\rbrack$ . 于是
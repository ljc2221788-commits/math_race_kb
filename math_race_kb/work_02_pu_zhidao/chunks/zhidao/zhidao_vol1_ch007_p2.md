chars=11699 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 数学分析 | part=2/6
$$\lim_{n \rightarrow \infty}\frac{\varphi_{n}(0)}{n} = \lim_{n \rightarrow \infty}\frac{\varphi_{n}(x)}{n}.$$

注 施托尔茨定理：设 $\{ a_{n}\}$ 为任意单调数列，且 $a_{n} \rightarrow \infty(n \rightarrow \infty),\{ b_{n}\}$ 为任意数列。若 $\lim_{n \rightarrow \infty}\frac{b_{n} - b_{n - 1}}{a_{n} - a_{n - 1}}$ 存在，则有 $\lim_{n \rightarrow \infty}\frac{b_{n}}{a_{n}}$ 存在，且有 $\lim_{n \rightarrow \infty}\frac{b_{n}}{a_{n}} = \lim_{n \rightarrow \infty}\frac{b_{n} - b_{n - 1}}{a_{n} - a_{n - 1}}$ 。施托尔茨定理是在求极限或证明极限存在时的一个十分有用的工具，有些看起来似乎无从下手的问题正确地应用施托尔茨定理，就会变得非常简单。

例7.8 设 $f(x)$ 在 $\lbrack a,b\rbrack$ 上连续，在开区间 $(a,b)$ 可微且 $f(a)f(b) < 0$ . 若

$$f'(x) > 0,\quad x \in (a,b),$$

令

$$x_{1} = a - \frac{f(a)}{f(b) - f(a)}(b - a),$$

然后对于区间 $(a,x_{1})$ 或 $(x_{1},b)$ 中函数在其两端异号的那一个区间运用这种方法得到 $x_{2}$ ，依此类推得一序列 $\{ x_{n}\}$ ，则 $\{ x_{n}\}$ 收敛至 $f(x)$ 在 $\lbrack a,b\rbrack$ 的唯一零点。

证 不妨设 $f(a) < 0,f(b) > 0,f'(x) > 0,f(x)$ 在 $\lbrack a,b\rbrack$ 的唯一零点为 $r$ . 记 $(a_{0},b_{0}) = (a,b)$ . 若 $f(x_{1}) < 0$ , 则记 $(a_{1},b_{1}) = (x_{1},b)$ ; 若 $f(x_{1}) > 0$ , 则记 $(a_{1},b_{1}) = (a,x_{1})$ . 利用数学归纳法立即可以证明 $\{ a_{n}\}$ 递增, $\{ b_{n}\}$ 递减.

这样，由确界原理知

$$\lim_{n \rightarrow \infty}a_{n} = \alpha = \sup\{ a_{n}\},\quad\lim_{n \rightarrow \infty}b_{n} = \beta = \inf\{ b_{n}\},\quad\text{且}\quad\alpha \leq \beta.$$

若 $\alpha = \beta$ ，当然有 $\alpha = \beta = \gamma$ 。

假若 $\alpha < \beta$ ，则由于连接 $(a_{n},f(a_{n})),(b_{n},f(b_{n}))$ 的线段与 $Ox$ 轴的交点的横坐标为

$$x_{n + 1} = a_{n} - \frac{(b_{n} - a_{n})f(a_{n})}{f(b_{n}) - f(a_{n})},$$

故 $\lim_{n \rightarrow \infty}x_{n} = \alpha - \frac{(\beta - \alpha)f(\alpha)}{f(\beta) - f(\alpha)} \in (\alpha,\beta)$ ，由于 $\{ x_{n}\}$ 中的每一项皆为某 $a_{m}$ 或某 $b_{l}$ .由抽屉原理知 $\{ x_{n}\}$ 有一子数列收敛于 $\alpha$ （或 $\beta$ )，故

$$\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}x_{n}$$

从而有 $f(\alpha) = 0$ ，故结论成立。

例7.9 $a_{n} > 0$ ，且 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}a_{k}a_{n}^{2} = \frac{3}{2}$ ，试证明： $\lim_{n \rightarrow \infty}a_{n}\sqrt[3]{n} = 1.$

证 令 $S_{n} = \sum_{k = 1}^{n}a_{k}$ , 显然有 $\lim_{n \rightarrow \infty}S_{n} = \infty$ , $\lim_{n \rightarrow \infty}S_{n}^{\frac{1}{2}}(S_{n} - S_{n - 1}) = \sqrt{\frac{3}{2}}$ , 又不难看出 $\lim_{n \rightarrow \infty}a_{n} \rightarrow 0$ , 由微分中值定理有

$$S_{n}^{\frac{3}{2}} - S_{n - 1}^{\frac{3}{2}} = \frac{3}{2}(S_{n} - S_{n - 1})\sqrt{\xi_{n}},$$

这里

$$S_{n - 1} < \xi_{n} < S_{n},$$

故有

$$\lim_{n \rightarrow \infty}(S_{n}^{\frac{3}{2}} - S_{n - 1}^{\frac{3}{2}}) = \lim_{n \rightarrow \infty}\frac{3}{2}(S_{n} - S_{n - 1})\sqrt{\xi_{n}} = \sqrt[\frac{3}{2}]{\frac{3}{2}}.$$

由施托尔茨定理

$$\lim_{n \rightarrow \infty}\frac{S_{n}^{\frac{3}{2}}}{n} = \lim_{n \rightarrow \infty}\frac{S_{n}^{\frac{3}{2}} - S_{n - 1}^{\frac{3}{2}}}{n + 1 - 1} = \sqrt[\frac{3}{2}]{\frac{3}{2}},$$

于是有

$$\lim_{n \rightarrow \infty}\frac{S_{n}^{\frac{1}{2}}}{n^{\frac{1}{3}}} = \sqrt{\frac{3}{2}},$$

从而

$$\lim_{n \rightarrow \infty}a_{n}\sqrt[3]{n} = \lim_{n \rightarrow \infty}\frac{a_{n}\sqrt[3]{n}S_{n}^{\frac{1}{2}}}{S_{n}^{\frac{1}{2}}} = \lim_{n \rightarrow \infty}a_{n}S_{n}^{\frac{1}{2}} \cdot \lim_{n \rightarrow \infty}\frac{\sqrt[3]{n}}{S_{n}^{\frac{1}{2}}} = 1.$$

例 7.10 设 $0 < a_{1} < \frac{\pi}{2},a_{n} = \sin a_{n - 1},n = 2,3,\cdots$ ，求 $\lim_{n \rightarrow \infty}\sqrt{n}a_{n}$ .

解 显然 $\{ a_{n}\}$ 是单调下降的正数列，故有 $a_{n} \rightarrow 0(n \rightarrow \infty)$ ，注意到

$$\frac{1}{\sin^{2}x} - \frac{1}{x^{2}} = \frac{x^{2} - \sin^{2}x}{x^{2}\sin^{2}x} = \frac{1 - \left( 1 - \frac{1}{6}x^{2} + o(x^{2}) \right)^{2}}{\sin^{2}x} = \frac{1}{3} + o(1),$$

故有 $\lim_{n \rightarrow \infty}\left( \frac{1}{a_{n}^{2}} - \frac{1}{a_{n - 1}^{2}} \right) = \lim_{n \rightarrow \infty}\frac{1}{na_{n}^{2}} = \frac{1}{3}$ ，于是 $\lim_{n \rightarrow \infty}\sqrt{n}a_{n} = \sqrt{3}$

例7.11 设 $a_{n} > 0,b_{n} = \sqrt{a_{n} + b_{n - 1}},b_{0} = 0$ ，证明： $\lim_{n \rightarrow \infty}a_{n}$ 存在当且仅当 $\lim_{n \rightarrow \infty}b_{n}$ 存在。

证 充分性 显然成立.

必要性 设 $\lim_{n \rightarrow \infty}a_{n} = \alpha$ ，取 $\beta > 1$ ,s.t. $\beta(\beta - 1) = \alpha$ ，往证： $\lim_{n \rightarrow \infty}b_{n} = \beta.$

记 $\alpha_{n} = a_{n} - \alpha,\beta_{n} = b_{n} - \beta,\gamma_{n} = \beta + b_{n} > \beta$ ，则有 $b_{n}^{2} = a_{n} + b_{n - 1} = \alpha_{n} + \alpha + \beta + \beta_{n - 1}$ ，即有

$$(\beta + \beta_{n})^{2} = \alpha_{n} + \alpha + \beta + \beta_{n - 1},$$

得 $\beta_{n}(2\beta + \beta_{n}) = \alpha_{n} + \beta_{n - 1}$ .于是有

$$\beta_{n} = \frac{\alpha_{n}}{\gamma_{n}} + \frac{\beta_{n - 1}}{\gamma_{n}},$$

得 $|\beta_{n}| \leq \frac{|\alpha_{n}|}{\beta} + \frac{|\beta_{n - 1}|}{\beta}$ ,

$$\mid \beta_{n} \mid \leq \frac{\mid \alpha_{n} \mid}{\beta} + \frac{\mid \alpha_{n - 1} \mid}{\beta^{2}} + \ldots + \frac{\mid \alpha_{1} \mid}{\beta^{n - 1}} + \frac{\mid \beta_{1} \mid}{\beta^{n - 1}},$$

注意到 $\lim_{n \rightarrow \infty}\alpha_{n} = 0$ ，结合上式，有 $\lim_{n \rightarrow \infty}\beta_{n} = 0$ ，即 $\lim_{n \rightarrow \infty}b_{n} = \beta.$

例 7.12 证明：数列 $2,2 + \frac{1}{2},2 + \frac{1}{2 + \frac{1}{2}},\cdots$ 收敛，并求其极限.

证 方法1 考虑数列 $\{ a_{n}\}:a_{1} = 2,a_{n} = \frac{1}{a_{n - 1}} + 2(n = 1,2,\cdots)$ ，如果极限存在且为 $\alpha$ ，则必有

$$\alpha = 2 + \frac{1}{\alpha} \Rightarrow \alpha = 1 + \sqrt{2}.$$

设 $a_{n} = \sqrt{2} + 1 + \delta_{n}$ ，则有

$$a_{n + 1} = 2 + \frac{1}{a_{n}} = 2 + \frac{1}{\sqrt{2} + 1 + \delta_{n}} = \sqrt{2} + 1 + \delta_{n + 1},$$

于是

$$\delta_{n + 1} = 1 - \sqrt{2} + \frac{1}{\sqrt{2} + 1 + \delta_{n}} = \frac{(1 - \sqrt{2})\delta_{n}}{\sqrt{2} + 1 + \delta_{n}},$$

若 $|\delta_{n}| < 1$ ，则必有

$$\mid \delta_{n + 1} \mid \leq \mid \delta_{n} \mid \left| \frac{1 - \sqrt{2}}{2} \right| \leq \frac{1}{2} \mid \delta_{n} \mid ,$$

但 $|\delta_{1}| = \sqrt{2} - 1 < \frac{1}{2}$ , 得 $|\delta_{n}| \leq \frac{1}{2^{n}},\delta_{n} \rightarrow 0$ , 即 $a_{n} \rightarrow \sqrt{2} + 1$ .

方法2 $a_{n} - a_{n - 1} = \frac{a_{n - 1} - a_{n - 2}}{a_{n - 1}a_{n - 2}}$ ，注意到 $|a_{n}| \geq 2$ ，故有

$$\mid a_{n} - a_{n - 1} \mid \leq \ldots \leq \frac{1}{4^{n - 2}} \mid a_{2} - a_{1} \mid ,$$

令 $b_{1} = a_{1},\cdots,b_{n} = a_{n} - a_{n - 1}$ ，则 $\sum_{n}^{}b_{n}$ 为一绝对收敛级数，故一定是收敛的，于是部分和 $\sum_{k = 1}^{n}b_{k} = a_{n}$ 收敛.

例 7.13 将上述数列改为 $a_{1} = n_{1},a_{2} = n_{1} + \frac{1}{n_{2}},\cdots,a_{k} = n_{1} + \frac{1}{n_{2} + \cdots + \frac{1}{n_{k - 1} + \frac{1}{n_{k}}}},\cdots$ 其中 $n_{1},n_{2},\cdots,n_{k},\cdots$ ，是一列自然数，试证明：数列

$\{ a_{n}\}$ 收敛,且收敛到一个无理数.

证 令 $a_{k} = \frac{p_{k}}{q_{k}},p_{0} = 1,q_{0} = 0,k = 1,2,\cdots$ ，则

$$p_{1} = n_{1},\quad q_{1} = 1,\quad a_{2} = n_{1} + \frac{1}{n_{2}} = \frac{n_{1}n_{2} + 1}{n_{2}},\quad a_{3} = \frac{n_{1}n_{2}n_{3} + n_{1} + n_{3}}{n_{2}n_{3} + 1}.$$

一般地，我们有 $p_{k} = n_{k}p_{k - 1} + p_{k - 2},q_{k} = n_{k}q_{k - 1} + q_{k - 2}$ ，此式对自然数 2,3 显然成立，设对 $k$ 成立，则。

$$a_{k + 1} = n_{1} + \frac{1}{n_{2} + \cdots + \frac{1}{n_{k} + \frac{1}{n_{k + 1}}}},$$

记 $m_{k} = n_{k} + \frac{1}{n_{k + 1}}$ ，由归纳假定 $a_{k + 1} = \frac{p_{k}'}{q_{k}'}$ ，这里

$$\begin{aligned}
 & p_{k}' = m_{k}p_{k - 1} + p_{k - 2},\quad q_{k}' = m_{k}q_{k - 1} + q_{k - 2}, \\
 & q_{k}' = \left( n_{k} + \frac{1}{n_{k + 1}} \right)q_{k - 1} + q_{k - 2} = \frac{n_{k + 1}n_{k}q_{k - 1} + q_{k - 1} + n_{k + 1}q_{k - 2}}{n_{k + 1}} \\
 & \quad\quad = \frac{n_{k + 1}q_{k} + q_{k - 1}}{n_{k + 1}}, \\
 & p_{k}' = \left( n_{k} + \frac{1}{n_{k + 1}} \right)p_{k - 1} + p_{k - 2} = \frac{n_{k + 1}n_{k}p_{k - 1} + p_{k - 1} + n_{k + 1}p_{k - 2}}{n_{k + 1}} \\
 & \quad\quad = \frac{n_{k + 1}p_{k} + p_{k - 1}}{n_{k + 1}},
\end{aligned}$$

故有

$$a_{k + 1} = \frac{p_{k + 1}}{q_{k + 1}},$$

注意到

$$\begin{aligned}
p_{k}q_{k - 1} - q_{k}p_{k - 1} & = (n_{k}p_{k - 1} + p_{k - 2})q_{k - 1} - (n_{k}q_{k - 1} + q_{k - 2})p_{k - 1} \\
 & = \ldots = ( - 1)^{k - 1},
\end{aligned}$$

于是有

$$a_{k} - a_{k - 1} = \frac{( - 1)^{k - 1}}{q_{k}q_{k - 1}},$$

注意到级数 $\sum_{k}^{}\frac{( - 1)^{k - 1}}{q_{k}q_{k - 1}}$ 收敛, 故有数列 $\{ a_{n}\}$ 收敛, 设其极限为 $\alpha$ , 则有 $|a_{n} - \alpha| \leq \frac{1}{q_{n}q_{n - 1}}$ , 且 $\alpha$ 一定是无理数. 若不然, 设 $\alpha = \frac{p}{q}$ , 则对任意的 $n$ , 有

$$\left| a_{n} - \frac{p}{q} \right| = \left| \frac{p_{n}}{q_{n}} - \frac{p}{q} \right| \leq \frac{q}{q_{n}q_{n - 1}},$$

得

$$\left| p_{n} - \frac{q_{n}p}{q} \right| \leq \frac{1}{q_{n - 1}} \rightarrow 0,$$

但

$$\left| a_{n} - \frac{p}{q} \right| \geq \frac{1}{q},$$

矛盾. 问题得证.

例7.14 设 $a_{0} = 3,a_{n} = a_{n - 1}^{2} - 2$ ，证明：

(1) $\lim_{n \rightarrow \infty}\frac{a_{n}}{a_{0}a_{1}\cdots a_{n - 1}} = \sqrt{5};$

(2) $\frac{3 - \sqrt{5}}{2} = \frac{1}{a_{0}} + \frac{1}{a_{0}a_{1}} + \cdots + \frac{1}{a_{0}a_{1}\cdots a_{n}} + \cdots.$

证 (1) $a_{n}^{2} - 4 = (a_{n} - 2)(a_{n} + 2) = a_{n - 1}^{2}(a_{n - 1}^{2} - 4)$ ，故有

$a_{n}^{2} - 4 = a_{0}^{2}a_{1}^{2}\ldots a_{n - 1}^{2}(a_{0}^{2} - 4) = 5a_{0}^{2}a_{1}^{2}\ldots a_{n - 1}^{2},$ 注意到， $\lim_{n \rightarrow \infty}a_{n} = \infty.$

从而有

$$\lim_{n \rightarrow \infty}\frac{a_{n}}{a_{0}a_{1}\cdots a_{n - 1}}\lim_{n \rightarrow \infty}\frac{\sqrt{a_{n}^{2} - 4}}{a_{0}a_{1}\cdots a_{n}} \cdot \sqrt{\frac{1}{1 - \frac{4}{a_{n}^{2}}}} = \sqrt{5}.$$

(2) 注意到级数 $\frac{1}{a_{0}} + \frac{1}{a_{0}a_{1}} + \cdots + \frac{1}{a_{0}a_{1}\cdots a_{n}} + \cdots$ 收敛, 不妨设

$$\frac{1}{a_{0}} + \frac{1}{a_{0}a_{1}} + \ldots + \frac{1}{a_{0}a_{1}\cdots a_{n}} + \ldots = \frac{a_{0} - \lambda}{2},$$

则有

$$\begin{aligned}
\frac{a_{1} - \lambda a_{0}}{2} & = \frac{a_{0}^{2} - 2 - \lambda a_{0}}{2} = \frac{a_{0}(a_{0} - \lambda)}{2} - 1 \\
 & = \frac{1}{a_{1}} + \frac{1}{a_{1}a_{2}} + \ldots + \frac{1}{a_{1}a_{2}\cdots a_{n}} + \ldots,
\end{aligned}$$

$$\begin{aligned}
\frac{a_{2} - \lambda a_{0}a_{1}}{2} & = \frac{a_{1}^{2} - 2 - \lambda a_{0}a_{1}}{2} = \frac{a_{1}(a_{1} - \lambda a_{0})}{2} - 1 \\
 & = \frac{1}{a_{2}} + \frac{1}{a_{2}a_{3}} + \ldots + \frac{1}{a_{2}a_{3}\cdots a_{n}} + \ldots,
\end{aligned}$$

同理有

$$\frac{a_{n} - \lambda a_{0}a_{1}\cdots a_{n - 1}}{2} = \frac{1}{a_{n}} + \frac{1}{a_{n}a_{n + 1}} + \ldots \Rightarrow \lim_{n \rightarrow \infty}\frac{a_{n} - \lambda a_{0}a_{1}\cdots a_{n - 1}}{2} = 0,$$

故由(1)知 $\lambda = \sqrt{5}$ ，从而结论成立.

例7.15 设数列 $\{ a_{n}\}$ 有界，且 $\lim_{n \rightarrow \infty}(a_{n + 1} - a_{n}) = 0,m = \lim_{n \rightarrow \infty}a_{n},M = {\overline{\lim}}_{n \rightarrow \infty}a_{n}$ 则 $\forall\alpha \in \lbrack m,M\rbrack$ ，存在 $\{ a_{n}\}$ 的子列 $\{ a_{n_{k}}\}$ ，使得 $\lim_{k \rightarrow \infty}a_{n_{k}} = \alpha$ ，亦即 $\{ a_{n}\}$ 的极限点填

满区间 $\lbrack m,M\rbrack$ .

证 不妨设 $m < \alpha < M$ ，往证对任意的 $\varepsilon > 0$ ，存在无穷多个 $a_{n}$ 使得 $|a_{n} - \alpha| < \varepsilon$ 。若不然，设对某 $\varepsilon > 0$ ，只有有限多个 $a_{n}$ 使得 $|a_{n} - \alpha| < \varepsilon$ ，则有 $n_{0}$ ，使得 $n \geq n_{0}$ 时有 $|a_{n} - \alpha| \geq \varepsilon$ 。由于 $\lim_{n \rightarrow \infty}(a_{n + 1} - a_{n}) = 0$ ，亦即 $a_{n}$ 不落在 $(\alpha - \varepsilon,\alpha + \varepsilon)$ 之内；又因 $m = \lim_{n \rightarrow \infty}a_{n} < \alpha$ ，故不可能所有的 $\{ a_{n},n \geq n_{0}\}$ 都落在 $(\alpha - \varepsilon,\alpha + \varepsilon)$ 的右边，否则 $m = \lim_{n \rightarrow \infty}a_{n} \geq \alpha + \varepsilon > \alpha$ ；同理，由于 $M = \lim_{n \rightarrow \infty}a_{n} > \alpha$ ，不可能所有的 $\{ a_{n},n \geq n_{1}\}$ 都落在 $(\alpha - \varepsilon,\alpha + \varepsilon)$ 的左边，从而必可找到 $n_{1} \geq n_{0}$ ，使得 $a_{n_{1}} < \alpha - \varepsilon,a_{n_{1} + 1} > \alpha + \varepsilon$ 或 $a_{n_{1}} > \alpha - \varepsilon,a_{n_{1} + 1} < \alpha + \varepsilon$ ，总之有 $|a_{n_{1}} - a_{n_{1} + 1}| \geq 2\varepsilon$ ，得出矛盾，命题得证。

例7.16 设 $f(x)$ 在有限闭区间 $\lbrack a,b\rbrack$ 上单调上升，且 $f(a) > a,f(b) < b$ ，则存在 $c \in \lbrack a,b\rbrack$ ，使得 $f(c) = c$ 。

证 将区间 $\lbrack a,b\rbrack$ 两等分，若

$$f\left( \frac{a + b}{2} \right) = \frac{a + b}{2},$$

则命题得证. 若不然, 如果

$$f\left( \frac{a + b}{2} \right) > \frac{a + b}{2},$$

则令

$$a_{1} = \frac{a + b}{2},\quad b_{1}^{\cdot} = b;$$

如果

$$f\left( \frac{a + b}{2} \right) < \frac{a + b}{2},$$
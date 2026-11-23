chars=11485 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 2 章 一元函数微分学 | part=6/10
限制 $x \in \left\lbrack 0,\frac{1}{2p} \right\rbrack$ ，有 $|f(x)| \leq \frac{1}{2}|f(\xi_{1})|$

重复使用该方法，可得

$$\left| f(x) \right| \leq \frac{1}{2}\left| f\left( \xi_{1} \right) \right| \leq \frac{1}{4}\left| f\left( \xi_{2} \right) \right| \leq \ldots \leq \frac{1}{2^{n}}\left| f\left( \xi_{n} \right) \right| \rightarrow 0(n \rightarrow \infty)$$

其中 $0 < \xi_{n} < \xi_{n - 1} < \cdots < \xi_{1} < x \leq \frac{1}{2p}$

从而f( )x 在区间 $\left\lbrack 0,\frac{1}{2p} \right\rbrack$ 上恒等于 0. 类似可得到f( )x 在区间 $\left\lbrack \frac{i}{2p},\frac{i + 1}{2p} \right\rbrack(i = \pm 1, \pm 2,\cdots)$ 上恒等于0，所以 f ( ) x 在区间 $( - \infty, + \infty)$ 恒等于 0.

方法 3 记 $g(x) = f^{2}(x),x \in ( - \infty, + \infty),k = 2p$ . 由 $2f(x)f'(x) = (f^{2}(x))'$ 及 $|f'(x)| \leq p|f(x)|$ ，可得$|g'(x)| \leq kg(x),\forall\lbrack\rbrack - kg(x) \leq g'(x) \leq kg(x),x \in ( - \infty, + \infty)$

由 $g'(x) \leq kg(x)$ 可得 $\left( e^{- kx}g(x) \right)' \leq 0$ ，所以 \$ { } \^ { - k x } g ( x )\$ 是单调递减的，故当 $x \leq 0$ 时， $g(x) \geq g(0) = 0$ ；当 $x \geq 0$ 时， $g(x) \leq g(0) = 0$

另一方面，由 $- kg(x) \leq g'(x)$ ，可得 $\left( e^{- kx}g(x) \right)' \geq 0$ ，所以 $e^{kx}g(x)$ 是单调递增的，故当 $x \leq 0$ 时， $g(x) \leq 0$ ；当 $x \geq 0$ 时， $g(x) \geq 0$

综合可得 $g(x) = f^{2}(x) \equiv 0,x \in ( - \infty, + \infty)$

方法4 用反证法.

若 $\exists x_{0} \in ( - \infty, + \infty)$ ，使 $f(x_{0}) \neq 0$ ，不妨设 $f(x_{0}) > 0$ . 记 $x_{1} = \inf\{ x \mid (x,x_{0}) \nVDash \} f(x_{0}) > 0\}$ ，由连续函数的局部保号性知 $f(x_{1}) = 0$ ，在 $(x,x_{0})$ 内 $f(x) > 0$

令 $g(x) = \ln f(x)\ ,x \in (x,x_{0})$ ，则 $\left| g'(x) \right| = \left| \frac{f'(x)}{f(x)} \right| < p$ ，由拉格朗日中值定理知g( )x 在 $(x_{1},x_{0})$ 内有界. 但 $\lim_{x \rightarrow x_{1}^{+}}f(x) = f(x_{1}) = 0$ ，从而 $\lim_{x \rightarrow x_{1}^{+}}g(x) = - \infty$ ，这是矛盾的. 所以f( )x 在区间 $( - \infty, + \infty)$ 恒等于0.

评注 从后面几种解法可看出，该题结论与正常数p的大小无关.

在方法1的证明中，记 $\max\left\{ \left| f(x) \right|:0 \leq x \leq \frac{1}{2p} \right\} = \left| f(x_{0}) \right|,0 \leq x_{0} \leq \frac{1}{2p}$

则 $\left| f(x_{0}) \right| = \left| f(x_{0}) - f(0) \right| = \left| f'(\xi)x_{0} \right| \leq \left| pf(\xi)x_{0} \right| \leq \left| pf(x_{0})\frac{1}{2p} \right| = \frac{1}{2}|f(x_{0})|$ ， 故 $f(x_{0}) = 0$ . 进 而$f(x) \equiv 0,x \in \left\lbrack 0,\frac{1}{2p} \right\rbrack$ . 递推可得 $f(x) \equiv 0,x \in ( - \infty, + \infty)$ . 同样与 $p$ 的大小无关

例21 若函数f x( )对于一切 $u \neq \nu$ 均有 $\frac{f(u) - f(\nu)}{u - \nu} = \alpha f'(u) + \beta f'(\nu)$ ，其中， $\alpha,\beta > 0,\alpha + \beta = 1$ 试求 f x( ) 的表达式.

分析 从所给等式可知f x( )具有任意阶导数. 若能由所给等式确定出f x′( )或更高阶导数的表达式或f x( )所满足的微分方程，那么f x( )也就确定了.

解 方法 1 因为

$$\frac{f(u) - f(v)}{u - v} = \alpha f'(u) + \beta f'(v)$$

交换 $u,\nu$ 可得

$$\frac{f(v) - f(u)}{v - u} = \alpha f'(v) + \beta f'(u)$$

当 $\alpha \neq \beta$ 时，①式-②式有 $(\alpha - \beta)(f'(u) - f'(\nu)) = 0$ ，即知f x′( )为常数. 所以f x( )是线性函数.另一方面，对于任意线性函数 $f(x) = ax + b$ ，有

$$\frac{f(u) - f(v)}{u - v} = \frac{(au + b) - (av + b)}{u - v} = a = \frac{1}{3}a + \frac{2}{3}a = \frac{1}{3}f'(u) + \frac{2}{3}f'(v)\left( \alpha = \frac{1}{3},\beta = \frac{2}{3} \right)$$

满足题意.

当 $\alpha = \beta = \frac{1}{2}$ 时，对于 $\forall x,h \in \mathbf{R}(h \neq 0)$ ，取 $u = x + h,\nu = x - h$ ，有

$$\begin{aligned}
\frac{f(u) - f(v)}{u - v} & = \frac{f(x + h) - f(x - h)}{(x + h) - (x - h)} = \frac{1}{2}f'(x + h) + \frac{1}{2}f'(x - h) \\
 & \Rightarrow f(x + h) - f(x - h) = \lbrack f'(x + h) + f'(x - h)\rbrack h
\end{aligned}$$

两边对h求导，整理得 $\lbrack f^{''}(x + h) - f^{''}(x - h)\rbrack h = 0$ . 由x与h的任意性知 $f^{''}(x)$ 为常数. 所以 $f(x)$ 是二次函数.

另一方面，对于任意二次函数 $f(x) = ax^{2} + bx + c$ ，有

$$\begin{aligned}
\frac{f(u) - f(v)}{u - v} & = \frac{(au^{2} + bu + c) - (av^{2} + bv + c)}{u - v} = a(u + v) + b \\
 & = \left( av + \frac{b}{2} \right) + \left( av + \frac{b}{2} \right) = \frac{1}{2}(2au + b) + \frac{1}{2}(2au + b)
\end{aligned}$$

满足题意.

方法 2 取 $u = x,\nu = 0$ ，则有

$$f(x) - f(0) = x\left( \alpha f'(x) + \beta f'(0) \right),\text{即}f'(x) - \frac{1}{\alpha x}f(x) = \frac{1}{\alpha x}f(0) - \frac{\beta}{\alpha}f'(0)$$

这是一阶线性微分方程，其通解为 $f(x) = f(0) + f'(0)x + Cx^{\overline{\alpha}}$

另一方面，对于函数 $f(x) = f(0) + f'(0)x + Cx^{\alpha}$ ，有

$$\begin{matrix}
\frac{f(u) - f(v)}{u - v} = \frac{f'(0)(u - v) + C\left( u^{\frac{1}{\alpha}} - u^{\frac{1}{\alpha}} \right)}{u - v} = f'(0) + \frac{C}{u - v}\left( u^{\frac{1}{\alpha}} - u^{\frac{1}{\alpha}} \right) \\
\alpha f'(u) + \beta f'(v) = f'(0) + C\left( u^{\frac{1}{\alpha} - 1} + \frac{\beta}{\alpha}v^{\frac{1}{\alpha} - 1} \right)
\end{matrix}$$

可得 $\frac{f(u) - f(\nu)}{u - \nu} = \alpha f'(u) + \beta f'(\nu) \Leftrightarrow \alpha = \beta = \frac{1}{2}$ 或 $C = 0(\alpha \neq \beta)$

例 22 对 每 一 个 正 整 数 n ， 令 $p_{n} = (1 + 1/n)^{n},q_{n} = (1 + 1/n)^{n + 1}$ $h_{n} = \frac{2p_{n}q_{n}}{p_{n} + q_{n}}$ . 证 明 ：$h_{1} < h_{2} < \cdots < h_{n} < \cdots$

分析 数列的单调性可通过对应函数的单调性去刻画，函数的单调性可通过其导数的符号作判断，所以只需先求得 $h_{n}$ 的表达式，找到对应的函数.

证明 容易得出 $h_{n} = 2(n + 1)^{n + 1}n^{- n}(2n + 1)^{- 1}$ ，作函数

$$g(x) = \ln 2 + (x + 1)\ln(x + 1) - x\ln x - \ln(2x + 1),(x \geq 1).$$

因为

$$g'(x) = \ln(x + 1) - \ln x - \frac{2}{2x + 1},$$

$$g^{''}(x) = \frac{1}{x + 1} - \frac{1}{x} + \frac{4}{(2x + 1)^{2}} = - \frac{1}{x(x + 1)(2x + 1)^{2}} < 0$$

因此 $g'$ 在 $x \geq 1$ 时严格单调减少，由于

$$\lim_{x \rightarrow + \infty}g'(x) = \lim_{x \rightarrow + \infty}\ln\left( \frac{x + 1}{x} \right) - \lim_{x \rightarrow + \infty}\frac{2}{2x + 1} = 0,$$

所以 $g'(x) > 0$ ，因而 $g(x)$ 在 $x \geq 1$ 时严格单调增加，故 $h_{n} = \exp g(n)$ 是一严格增序列.

例 23 当 $x \geq 0$ 时，证明： $\sqrt{x + 1} - \sqrt{x} = \frac{1}{2\sqrt{x + \theta(x)}}$ ，且有 $\frac{1}{4} \leq \theta(x) < \frac{1}{2}$

分析 等式左边是一函数的增量，容易想到拉格朗日中值公式. 为得到对应的不等式，只需解出$\theta(x)$ 的表达式，再用单调性来证明对应的不等式.

证明 设 $f(t) = \sqrt{t}$ ，当 $x \geq 0$ 时，在区间 $\lbrack x,x + 1\rbrack$ 上函数满足拉格朗日中值定理的条件，因此有

$$f(x + 1) - f(x) = f'\lbrack x + (x + 1 - x)\theta(x)\rbrack(x + 1 - x)$$

即

$$\sqrt{x + 1} - \sqrt{x} = \frac{1}{2\sqrt{x + \theta(x)}}\quad(0 < \theta(x) < 1),$$

解得

$$\theta(x) = \frac{1}{4} + \frac{1}{2}(\sqrt{x(x + 1)} - x)\quad(x \geq 0)$$

因为

$$\theta'(x) = \frac{1}{2}\left( \frac{2x + 1}{2\sqrt{x(x + 1)}} - 1 \right) = \frac{1}{2}\left( \frac{x + \frac{1}{2}}{\sqrt{\left( x + \frac{1}{2} \right)^{2} - \frac{1}{4}}} - 1 \right) > 0$$

所以 $\theta(x)$ 在\[0, )+∞ 内严格单增. 由于 $\theta(0) = \frac{1}{4}$

$$\lim_{x \rightarrow + \infty}\theta(x) = \lim_{x \rightarrow + \infty}\left\lbrack \frac{1}{4} + \frac{1}{2}(\sqrt{x(x + 1)} - x) \right\rbrack = \lim_{x \rightarrow + \infty}\left\lbrack \frac{1}{4} + \frac{1}{2}\left( \frac{x}{\sqrt{x(x + 1)} + x} \right) \right\rbrack = \frac{1}{2},$$

故 $\frac{1}{4} \leq \theta(x) < \frac{1}{2}$

例 24 设 $f(x)$ 是 x 轴上具有连续三阶导数的一个实函数，证明：存在一个点 a 使得$f(a) \cdot f'(a) \cdot f^{''}(a) \cdot f^{'''}(a) \geq 0$

分析 如果结论不成立，则 $f(x) \cdot f'(x) \cdot f^{''}(x) \cdot f^{'''}(x) < 0$ 对所有的 x 成立. 根据连续性，$f,f',f^{''},f^{''}$ 中的每一个都具有不变的符号. 必要时用 $f( - x), - f(x)$ 或者 $- f( - x)$ 代替 $f(x)$ ，我们可以假设 $f(x) > 0$ 和 $f'(x) > 0$ 对一切x成立. 这样适当选择 $g = f$ 或者 $g = f'$ ，若 $g(x) > 0,g'(x) > 0$ ，则必有 $g^{''}(x) < 0$ 成立. 另一方面，因为g是单调增加而且下有界的，必有一个常数 $C \geq 0$ ，使得当 $x \rightarrow - \infty$ 时，$g(x)C$ . 这一水平渐近性质迫使 $g$ 在某些点x处是向下凸的，就会有 $g^{''}(x) > 0$ ，这就会产生矛盾.

证明 方法 1 若存在a 使得 $f(a),f'(a),f^{''}(a),f^{'''}(a)$ 之一为0，则结论成立. 若在任一点均不为0，不妨设 $f(x) > 0$ 和 $f'(x) > 0$ 对一切x成立.

适当选择 $g = f$ 或者 $g = f'$ ，如果对所有的 x 均有 $g(x) > 0,g'(x) > 0$ 和 $g^{''}(x) < 0$ 成 \$\\begin{array} { r } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot { \\overline { { \\mathbf { \\Gamma } } } } \\dot \\overline { { \\mathbf { \\Gamma } } } \\overline { { \\mathbf { \\Gamma } } } \\overline { { \\mathbf { \\Gamma } } } \\dot \\overline { { \\mathbf { \\Gamma } } } \\dot \\overline { { \\mathbf { \\Gamma } } } \\dot \\overline { \\mathbf { \\Gamma } } \\overline { \\overline { \\mathbf { \\Gamma } } } \\overline { \\overline { \\mathbf { \\Gamma } } } \\overline \\overline { \\mathbf { \\Gamma } } \\overline { \\overline { \\mathbf { \\Gamma } } \\overline } \\overline { } \\overline \\overline { \\mathbf { \\mathbf } } \\overline { \\overline { \\mathbf } } \\overline { \\overline { \\mathbf } \\overline { \\mathbf { \\Gamma } } \\overline } \\overline \\overline { \\mathbf } \\overline { \\mathbf } \\overline { \\mathbf } \\overline { \\mathbf } \\overline \\mathbf { \\mathbf } \\mathbf { \\mathbf } \\mathbf { \\mathbf } \\mathbf { \\mathbf } \\mathbf \\end{array}\$ . 固定 $x_{1}$ ，并令 $m = g'(x_{1}) > 0$ . 因为 $\lim_{x_{2} - \infty}\frac{g(x_{1}) - g(x_{2})}{x_{1} - x_{2}} = 0$ ，则必存在一个 $x_{2} < x_{1}$ ，使得

$$0 < \frac{g(x_{1}) - g(x_{2})}{x_{1} - x_{2}} < \frac{m}{2},$$

根据中值定理，必存在一个介于 $x_{2}$ 与 $x_{1}$ 之间的 $x_{3}$ 使得

$$g'(x_{3}) = \frac{g(x_{1}) - g(x_{2})}{x_{1} - x_{2}} < \frac{m}{2},$$

进而存在一个介于 $x_{3}$ 与 $x_{1}$ 之间的 $x_{4}$ 使得

$$g^{''}(x_{4}) = \frac{g'(x_{1}) - g'(x_{3})}{x_{1} - x_{3}} > \frac{m - \frac{m}{2}}{x_{1} - x_{3}} > 0,\text{矛盾}.$$

故必有 $g^{''}(x) > 0$ . 所以 $f^{''}(x),f^{''}(x)$ 均大 $\mp 0.$

方法 2 若 $f(x),f'(x),f^{''}(x),f^{'''}(x)$ 在任一点均不为0，不妨设对一切x有 $f(x) > 0,f'(x) > 0$

若 $f^{''}(x) < 0$ ，由于 $f( - x)$ 单减且大于0，则 $x \rightarrow + \infty$ 必有极限，即

$$\lim_{x \rightarrow + \infty}f( - x) = \lim_{x \rightarrow - \infty}f(x) = C \geq 0$$

取 $t < 0$ ，则

$$f(0) = \int_{t}^{0}f'(x)dx + f(t) > \int_{t}^{0}f'(0)dx + f(t) = - f'(0)t + f(t) \rightarrow + \infty(t \rightarrow - \infty),\text{矛盾}$$

故必有 $f^{''}(x) > 0$

类似可证，必有 $f^{''}(x) > 0$

例25 证明： $\cos\sqrt{2}x < - x^{2} + \sqrt{1 + x^{4}},x \in \left( 0,\frac{\sqrt{2}}{4}\pi \right)$

分析 只需证明 $\sqrt{1 + x^{4}} - x^{2} - \cos\sqrt{2}x > 0$ ，也可将不等式变形为 $\cos\sqrt{2}x \cdot (x^{2} + \sqrt{1 + x^{4}}) < 1$ 或$2x^{2} < \tan\sqrt{2}x \cdot \sin\sqrt{2}x$ ，利用函数的单调性都能完成其证明.

证明 方法1 令 $f(x) = \sqrt{1 + x^{4}} - x^{2} - \cos\sqrt{2}x,x \in \left( 0,\frac{\sqrt{2}}{4}\pi \right)$ . 则

$$f'(x) = 2x\left( \frac{x^{2}}{\sqrt{1 + x^{4}}} - 1 \right) + \sqrt{2}\sin\sqrt{2}x$$

由泰勒展开式，易得

$$\sin x > x - \frac{1}{3!}x^{3}(x > 0)$$

所以

$$f'(x) > 2x\left( \frac{x^{2}}{\sqrt{1 + x^{4}}} - 1 \right) + 2x - \frac{2x^{3}}{3} = \frac{2x^{3}}{\sqrt{1 + x^{4}}} - \frac{2x^{3}}{3} > 0$$

因此，当 $x \in \left( 0,\frac{\sqrt{2}\pi}{4} \right)$ 时，f( )x 单调增加，又 $f(0) = 0$ ，所以 $f(x) > 0$

方法2 所证不等式变形为 $\frac{\cos\sqrt{2}x}{\sqrt{1 + x^{4}} - x^{2}} < 1$ ，即 $\cos\sqrt{2}x \cdot (x^{2} + \sqrt{1 + x^{4}}) < 1$

$g(x) = \cos\sqrt{2}x \cdot (x^{2} + \sqrt{1 + x^{4}})$ $x \in \left( 0,\frac{\sqrt{2}\pi}{4} \right)$ ，则 $f(0) = 1$
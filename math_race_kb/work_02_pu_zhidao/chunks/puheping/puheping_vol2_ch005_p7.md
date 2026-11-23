chars=11650 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=7/14
$$\begin{matrix}
\lim_{x \rightarrow 0^{+}}\frac{\int_{0}^{u(x)}f(t)dt}{\int_{0}^{x}f(t)dt} = \lim_{x \rightarrow 0^{+}}\frac{f\lbrack u(x)\rbrack \cdot u'(x)}{f(x)} = \lim_{x \rightarrow 0^{+}}\left( \frac{\left\lbrack \frac{1}{2}f^{''}(0)u^{2}(x) + o(x^{2}) \right\rbrack}{f(x)} \cdot \frac{f(x)f^{''}(x)}{\left\lbrack f'(x) \right\rbrack^{2}} \right) \\
 = \lim_{x \rightarrow 0^{+}}\frac{\left\lbrack \frac{1}{2}f^{''}(0)u^{2}(x) + o(x^{2}) \right\rbrack f^{''}(x)}{\left\lbrack f^{''}(0)x + o(x) \right\rbrack^{2}} = \lim_{x \rightarrow 0^{+}}\frac{\left\lbrack \frac{1}{2}f^{''}(0)\left( \frac{x}{2} \right)^{2} + o(x^{2}) \right\rbrack f^{''}(x)}{\left\lbrack f^{''}(0)x + o(x) \right\rbrack^{2}} = \frac{1}{8}
\end{matrix}$$

9.  证明 假设 $\int e^{- x^{2}}dx$ 是初等函数，则由刘维尔定理知，存在有理函数 $h(x)$ 使得 $\int e^{- x^{2}}dx = h(x)e^{- x^{2}}$ ，因此 $\frac{d}{dx}(h(x)e^{- x^{2}}) = e^{- x^{2}}$ ，即

$$h'(x) - 2xh(x) = 1.$$

设

$$h(x) = \frac{p(x)}{q(x)}$$

其中 $p(x)$ 、 $q(x)$ 是多项式，且无非常数公因式，于是

$$h'(x) = \frac{p'(x)q(x) - p(x)q'(x)}{q(x)^{2}}$$

将②式，③式代入①式，得 $p'(x)q(x) - p(x)q'(x) - 2xp(x)q(x) = q(x)^{2}$

④

如果 $q(x)$ 是常值多项式，例如， $q(x) \equiv k$ ，则④式变为 $p'(x) - 2xp(x) = k$ ，这显然不可能，因为等式左边的多项式次数至少为 1，所以 $q(x)$ 不恒为常数。令 $c$ 为它的一个 $m(m \geq 1)$ 重（复）根，则表达式为 $(x - c)^{m} \mid q(x),(x - c)^{m - 1} \mid q'(x)$ 。

把④式改写为 $p(x)q'(x) = \lbrack p'(x) - 2xp(x) - q(x)\rbrack q(x)$ ，容易看出 $(x - c)|p(x)$ ，此与 $p(x)$ 、 $q(x)$ 无非常数公因式相矛盾.

10. 证明 n 等分区间 $\lbrack a,b\rbrack$ ，分点为 $a = x_{0} < x_{1} < \cdots < x_{n - 1} < x_{n} = b$ ;

记 $h = \frac{b - a}{n}$ ，则 $x_{k} = a + kh$

$$\begin{aligned}
 & \lim_{n \rightarrow \infty}\left\lbrack \int_{a}^{b}f(x)dx - \frac{b - a}{n}\sum_{k = 1}^{n}f\left( a + \frac{k(b - a)}{n} \right) \right\rbrack = \lim_{n \rightarrow \infty}\left\lbrack \sum_{k = 1}^{n}{\int_{x_{k - 1}}^{x_{k}}f}(x)dx - \sum_{k = 1}^{n}hf(x_{k}) \right\rbrack \\
 & \quad = \lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}{\int_{x_{k - 1}}^{x_{k}}\lbrack}f(x) - f(x_{k})\rbrack dx = \lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}{\int_{x_{k - 1}}^{x_{k}}\frac{f(x) - f(x_{k})}{x - x_{k}}} \cdot (x - x_{k})dx \\
 & \quad\frac{\text{积分第一中值定理}}{\xi_{k} \in (x_{k - 1},x_{k})}\lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}\frac{f(\xi_{k}) - f(x_{k})}{\xi_{k} - x_{k}}\int_{x_{k - 1}}^{x_{k}}(x - x_{k})dx \\
 & \quad\frac{\text{拉格朗日中值定理}}{\eta_{k}\text{在}\xi_{k}\text{与}x_{k}\text{之}}\lim_{n \rightarrow \infty}n\sum_{k = 1}^{n}f'(\eta_{k})\left( - \frac{1}{2} \right)(x_{k} - x_{k - 1})^{2} \\
 & \quad = - \frac{1}{2}\lim_{n \rightarrow \infty}(b - a)\sum_{k = 1}^{n}f'(\eta_{k})h = - \frac{b - a}{2}\int_{a}^{b}f'(x)dx = \frac{b - a}{2}\lbrack f(a) - f(b)\rbrack
\end{aligned}$$

11. 证明 由于 $a,b,c,d$ 都是多项式，则所考察的积分式也是一个多项式，设为 $F(x)$ 。为明确起见，我们把积分变量换写为 $t$ ，所以，有

$$F(x) = \int_{1}^{x}acdt \cdot \int_{1}^{x}bddt - \int_{1}^{x}addt \cdot \int_{1}^{x}bcdt$$

显然 $F(1) = 0$ ，由此知 $F(x)$ 可被 $(x - 1)$ 除尽，而且

$$F'(x) = ac\int_{1}^{x}bddt + bd\int_{1}^{x}acdt - ad\int_{1}^{x}bcdt - bc\int_{1}^{x}addt$$

于是有 $F'(1) = 0$ ，又

$$F^{''}(x) = (ac)'\int_{1}^{x}bddt + (bd)'\int_{1}^{x}acdt - (ad)'\int_{1}^{x}bcdt - (bc)'\int_{1}^{x}addt$$

于是又有 $F''(1) = 0$ ，最后得

$$\begin{aligned}
F^{'''}(x) & = (ac)^{''}\int_{1}^{x}bddt + (bd)^{''}\int_{1}^{x}acdt - (ad)^{''}\int_{1}^{x}bcdt - (bc)^{''}\int_{1}^{x}addt + \\
 & (ac)'bd + (bd)'ac - (ad)'bc - (bc)'ad
\end{aligned}$$

可以看出，其中不包含积分的四项等式为 $((ac) \cdot (bd))' - ((ad) \cdot (bc))' = 0$ ，于是还有 $F''(1) = 0$ 。因此 $F(x)$ 可被 $(x - 1)^{4}$ 除尽。

12. 证明 上式右边等于 $\sum_{m = 0}^{n - 1}f\left( \frac{m}{n} \right)\frac{1}{n}\int_{0}^{1}g(x)dx$ 当 $n \rightarrow \infty$ 时的极限.

而

$$\int_{0}^{1}g(x)dx\overset{x = nt}{=}n\int_{0}^{\frac{1}{n}}g(nt)dt = n\int_{\frac{m}{n}}^{\frac{m + 1}{n}}g(nx)dx\quad(g(x)\text{以}1\text{为周期})$$

所以

$$\sum_{m = 0}^{n - 1}f\left( \frac{m}{n} \right)\frac{1}{n}\int_{0}^{1}g(x)dx = \sum_{m = 0}^{n - 1}f\left( \frac{m}{n} \right)\int_{\frac{m}{n}}^{\frac{m + 1}{n}}g(nx)dx$$

$$\left| \int_{0}^{1}f(x)g(nx)dx - \sum_{m = 0}^{n - 1}f\left( \frac{m}{n} \right)\frac{1}{n}\int_{0}^{1}g(x)dx \right| = \left| \sum_{m = 0}^{n - 1}{\int_{\frac{m}{n}}^{\frac{m + 1}{n}}f}(x)g(nx)dx - \sum_{m = 0}^{n - 1}f\left( \frac{m}{n} \right)\int_{\frac{m}{n}}^{\frac{m + 1}{n}}g(nx)dx \right|$$

$$\leq \sum_{m = 0}^{n - 1}{\int_{\frac{m}{n}}^{\frac{m + 1}{n}}\left| f(x) - f\left( \frac{m}{n} \right) \right|}|g(nx)|dx.$$

因为 $f$ 连续，对 $\forall\varepsilon > 0$ ，当 $n$ 充分大时，有

$$\sum_{m = 0}^{n - 1}{\int_{\frac{m}{n}}^{\frac{m + 1}{n}}\left| f(x) - f\left( \frac{m}{n} \right) \right|}|g(nx)|dx < \sum_{m = 0}^{n - 1}{\int_{\frac{m}{n}}^{\frac{m + 1}{n}}\varepsilon}|g(nx)|dx = \varepsilon\int_{0}^{1}|g(x)|dx$$

所以

$$\lim_{n \rightarrow \infty}\int_{0}^{1}f(x)g(nx)dx = \left( \int_{0}^{1}f(x)dx \right)\left( \int_{0}^{1}g(x)dx \right)$$

13. 证明 对于 $0 \leq x \leq 1$ ，有

\$\$ f (x) = \\int\_ {0} \^ {1} g (t) K (x, t) \\mathrm{d} t = \\int\_ {0} \^ {1} \\int\_ {0} \^ {1} f (y) K (t, y) K (x, t) \\mathrm{d} y \\mathrm{d} t = \\int\_ {0} \^ {1} f (y) L (x, y) \\mathrm{d} y\\tag{①} \$\$

其中 $L(x,y) = \int_{0}^{1}K(x,t)K(t,y)dt$ ，（ $0 \leq x \leq 1,0 \leq y \leq 1$ ）

类似地

\$\$ g (x) = \\int\_ {0} \^ {1} g (y) L (x, y) d y\\tag{②} \$\$

由①式可得

$$\int_{0}^{1}\frac{L(x,y)f(y)}{f(x)}dy = 1$$

由②式可得

$$\int_{0}^{1}\left( \frac{L(x,y)f(y)}{f(x)} \right)\frac{g(y)}{f(y)}dy = \frac{g(x)}{f(x)}$$

由③式，④式可得

$$\int_{0}^{1}\left( \frac{L(x,y)f(y)}{f(x)} \right)\left( \frac{g(y)}{f(y)} - \frac{g(x)}{f(x)} \right)dy = 0$$

由于 $\frac{L(x,y)f(y)}{f(x)} > 0$ ，由积分第一中值定理知， $\exists y_{0} \in (0,1)$ ，使

$$\int_{0}^{1}\left( \frac{L(x,y)f(y)}{f(x)} \right)\left( \frac{g(y)}{f(y)} - \frac{g(x)}{f(x)} \right)dy = \left( \frac{g\left( y_{0} \right)}{f\left( y_{0} \right)} - \frac{g(x)}{f(x)} \right)\int_{0}^{1}\left( \frac{L(x,y)f(y)}{f(x)} \right)dy = 0$$

所以 $g(x)/f(x) = C$ 为一常数. 这样, 有

$$g(x) = Cf(x) = C\int_{0}^{1}g(y)K(x,y)dy = C^{2}\int_{0}^{1}f(y)K(x,y)dy = C^{2}g(x)$$

因而， $C = 1$ ，所以 $f(x) = g(x)$

14. 证明 （1）首先证明 $f(\theta)$ 在 $(0,\pi)$ 内必有零点.

因为在 $(0,\pi)$ 内 $f(x)$ 连续，且 $\sin\theta > 0$ ，所以，若 $f(\theta)$ 无零点，则恒有 $f(\theta) > 0$ 或 $f(\theta) < 0$

从而有 $\int_{0}^{\pi}f(\theta)\sin\theta d\theta > 0$ 或 $\int_{0}^{\pi}f(\theta)\sin\theta d\theta < 0$ ，与题设矛盾.所以， $f(\theta)$ 在 $(0,\pi)$ 内必有零点

下面证明 $f(\theta)$ 在 $(0,\pi)$ 内零点不唯一，即至少有两个零点.

方法 1 用反证法. 假设 $f(\theta)$ 在 $(0,\pi)$ 内只有一个零点 $\theta_{0}$ ，则 $f(\theta)$ 在 $(0,\theta_{0})$ 和 $(\theta_{0},\pi)$ 上取不同的符号（且不等于零），否则与 $\int_{0}^{\pi}f(\theta)\sin\theta\, d\theta = 0$ 矛盾. 这样，函数 $\sin(\theta - \theta_{0})f(\theta)$ 在 $(0,\theta_{0})$ 和 $(\theta_{0},\pi)$ 上取相同的符号，即恒正或恒负. 那么有： $\int_{0}^{\pi}f(\theta)\sin(\theta - \theta_{0})\, d\theta \neq 0$ ，但是

$$\begin{aligned}
\int_{0}^{\pi}f(\theta)\sin(\theta - \theta_{0})d\theta & = \int_{0}^{\pi}f(\theta)\lbrack\sin\theta\cos\theta_{0} - \cos\theta\sin\theta_{0}\rbrack d\theta \\
 & = \cos\theta_{0}\int_{0}^{\pi}f(\theta)\sin\theta d\theta - \sin\theta_{0}\int_{0}^{\pi}f(\theta)\cos\theta d\theta = 0
\end{aligned}$$

矛盾，所以 $f(\theta)$ 在 $(0,\pi)$ 至少有两个零点. 即 $\exists\alpha,\beta \in (0,\pi),\alpha \neq \beta$ ，使 $f(\alpha) = f(\beta) = 0$ .

方法2 令 $F(x) = \int_{0}^{x}f(\theta)\sin\theta d\theta$ ，则 $F(0) = F(\pi) = 0$ ．由已知条件，有

$$\begin{matrix}
0 = \int_{0}^{\pi}f(\theta)\cos\theta d\theta = \int_{0}^{\pi}f(\theta)\sin\theta\frac{\cos\theta}{\sin\theta}d\theta = \int_{0}^{\pi}\cot\theta dF(\theta) \\
 = F(\theta)\cot\theta|_{0}^{\pi} + \int_{0}^{\pi}F(\theta)\csc^{2}\theta d\theta = \int_{0}^{\pi}F(\theta)\csc^{2}\theta d\theta \\
\left( \because\lim_{\theta \rightarrow 0^{+}}F(\theta)\cot\theta = \lim_{\theta \rightarrow 0^{+}}\frac{F(\theta)}{\sin\theta} = \lim_{\theta \rightarrow 0^{+}}\frac{f(\theta)\sin\theta}{\cos\theta} = 0 = \lim_{\theta \rightarrow \pi^{-}}F(\theta)\cot\theta \right)
\end{matrix}$$

由积分中值定理知， $\exists\xi \in (0,\pi)$ ，使 $F(\xi)\csc^{2}\xi = 0 \Rightarrow F(\xi) = 0$ 。对 $F(x)$ 在区间 $\lbrack 0,\xi\rbrack$ 与 $\lbrack\xi,\pi\rbrack$ 上应用罗尔定理，则可得 $f(\theta)$ 在 $(0,\pi)$ 至少有两个零点。

(2) 取以 $D$ 的形心 $P$ 为极点建立极坐标系. 记 $D$ 的边界曲线 $\Gamma$ 为 $\rho = g(\theta)$ . 由 $D$ 的有界性、连通性及凸性可知, 过极点 $o$ 的任一射线与 $\Gamma$ 有且仅有一个交点, 故 $g$ 是 $\theta$ 的单值连续函数.

区域 D 关于直线 $\theta = 0$ 及 $\theta = \frac{\pi}{2}$ 的力矩分别是 $\iint_{D}^{}(\rho\cos\theta)\rho\, d\rho\, d\theta$ 及 $\iint_{D}^{}(\rho\sin\theta)\rho\, d\rho\, d\theta$ 。由于 D 以其形心 P 作为极点，因此上面两个二重积分都等于零，由此可得

$$\frac{1}{3}\int_{0}^{2\pi}g^{3}(\theta)\cos\theta d\theta = 0 = \frac{1}{3}\int_{0}^{2\pi}g^{3}(\theta)\sin\theta d\theta$$

而 $\int_{0}^{2\pi}g^{3}(\theta)\sin\theta d\theta = 0 = \int_{0}^{\pi}g^{3}(\theta)\sin\theta d\theta + \int_{0}^{2\pi}g^{3}(\theta)\sin\theta d\theta$ ，对第二项积分令 $\theta = \pi + \varphi$

注意到 $\cos(\theta + \pi) = - \cos\theta,\quad\sin(\theta + \pi) = - \sin\theta$ ，由①式可得

$$\int_{0}^{\pi}\left\lbrack g^{3}(\theta) - g^{3}(\theta + \pi) \right\rbrack\cos\theta d\theta = 0,\int_{0}^{\pi}\left\lbrack g^{3}(\theta) - g^{3}(\theta + \pi) \right\rbrack\sin\theta d\theta = 0$$

应用(1)证得的结论即知 $f(\theta) = g^{3}(\theta) - g^{3}(\theta + \pi)$ 在 $(0,\pi)$ 内至少有两个零点，即方程 $g(\theta) = g(\theta + \pi)$ 在 $(0,\pi)$ 内至少有两个根.

这表明 $D$ 内至少有两条不与极轴重合的弦被形心 $P$ 所平分. 我们若取其中一条弦所在的直线作为新的极轴, 则由已经证明的事实可知, $D$ 内至少存在三条被其形心所平分的弦.

15. 证明 若 $\int_{a}^{b}f(x)dx < 0$ ，则 $|f'(\xi)| > \frac{1}{(b - a)^{2}}\int_{a}^{b}f(x)dx$ 已经成立， $\xi$ 可在 $\lbrack a,b\rbrack$ 内随意选取。若 $\int_{a}^{b}f(x)dx = 0$ ，因为 $f(x)$ 在 $\lbrack a,b\rbrack$ 上不恒为零且连续，又有 $f(a) = f(b) = 0$ ，所以曲线 $y = f(x)$ 在 $\lbrack a,b\rbrack$ 上必有上升、下降处，即必有 $f'(x) > 0$ 、 $f'(x) < 0$ 处，于是， $|f'(\xi)| > \frac{1}{(b - a)^{2}}\int_{a}^{b}f(x)dx$ 也成立， $\xi$ 可在 $f'(x) \neq 0$ 处随意选取。

若 $\int_{a}^{b}f(x)dx > 0$ ，因为 $f'(x)$ 在 $\lbrack a,b\rbrack$ 上连续，可设 $M = \max_{a \leq x \leq b}|f'(x)|$ .由拉格朗日中值定理知：

当 $a \leq x \leq \frac{a + b}{2}$ 时，有 $f(x) - f(a) = f'(t)(x - a) \leq M(x - a)(a < t < x)$

当 $\frac{a + b}{2} \leq x \leq b$ 时，有 $f(x) - f(b) = f'(s)(x - b) \leq M(b - x)$ （x\<s\<b）且知 $f(a) = f(b) = 0$ ．所以

$$\int_{a}^{b}f(x)dx = \int_{a}^{\frac{a + b}{2}}f(x)dx + \int_{\frac{a + b}{2}}^{b}f(x)dx \leq M\int_{a}^{\frac{a + b}{2}}(x - a)dx + M\int_{\frac{a + b}{2}}^{b}(b - x)dx = \frac{M(b - a)^{2}}{4}$$

所以

$$M \geq \frac{4}{(b - a)^{2}}\int_{a}^{b}f(x)dx > \frac{2}{(b - a)^{2}}\int_{a}^{b}f(x)dx$$

由最大值定义，又 $f'(x)$ 在 $\lbrack a,b\rbrack$ 上连续知，对 $\varepsilon = \frac{1}{(b - a)^{2}}\int_{a}^{b}f(x)dx > 0$ ，存在点 $\xi \in \lbrack a,b\rbrack$ ，使 $|f'(\xi)| > M - \varepsilon = \frac{1}{(b - a)^{2}}\int_{a}^{b}f(x)dx.$

16. 证明 取 $c \in \lbrack 0,T\rbrack$ ，使 $|f(c)| = \max|f(x)|$ ，则

$$\begin{aligned}
|f(x)| \leq |f(c)| = & \frac{1}{T}\int_{0}^{T}f(c)dx = \frac{1}{T}\int_{0}^{T}\lbrack f(c) - f(x)dx\rbrack \leq \frac{1}{T}\int_{0}^{T}|f(c) - f(x)|dx \\
 & \leq \frac{L}{T}\int_{0}^{T}|c - x|dx = \frac{L}{T}\left\lbrack \int_{0}^{c}(c - x)dx + \int_{c}^{T}(x - c)dx \right\rbrack = \frac{L}{2T}\lbrack c^{2} + (T - c)^{2}\rbrack \leq LT/2
\end{aligned}$$

17. 证明 取 N \> 10000 (b - a)，则有 $\int_{a}^{b}\left\lbrack f_{1}^{2}(x) + f_{2}^{2}(x) + \cdots + f_{N}^{2}(x) \right\rbrack dx = N$ 。由积分中值定理知， $\exists x_{0} \in (a,b)$ 使 $f_{1}^{2}(x_{0}) + f_{2}^{2}(x_{0}) + \cdots + f_{N}^{2}(x_{0}) = \frac{N}{b - a}$ ，取 $c_{k} = \frac{f_{k}(x_{0})}{\sqrt{f_{1}^{2}(x_{0}) + f_{2}^{2}(x_{0}) + \cdots + f_{N}^{2}(x_{0})}}$ ，则 $\sum_{k = 1}^{N}c_{k}^{2} = 1$ ，并且，有

$$\begin{matrix}
\left| \sum_{k = 1}^{n}c_{k}f_{k}(x_{0}) \right| = \left| \sum_{k = 1}^{n}\frac{f_{k}^{2}(x_{0})}{\sqrt{f_{1}^{2}(x_{0}) + f_{2}^{2}(x_{0}) + \cdots + f_{N}^{2}(x_{0})}} \right| \\
 = \sqrt{f_{1}^{2}(x_{0}) + f_{2}^{2}(x_{0}) + \cdots + f_{N}^{2}(x_{0})} = \sqrt{\frac{N}{a - b}} > 100
\end{matrix}$$

所以 $\max_{x \in \lbrack a,b\rbrack}\left| \sum_{k = 1}^{N}c_{k}f_{k}(x) \right| > 100$ .
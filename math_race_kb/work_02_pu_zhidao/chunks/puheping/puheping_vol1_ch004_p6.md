chars=11551 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 3 章 一元函数积分学 | part=6/12
$$I'(t) = \frac{\pi}{t} - \frac{2\left( 1 - t^{2} \right)}{t}\int_{0}^{+ \infty}\frac{du}{(1 - t)^{2} + (1 + t)^{2}u^{2}} = \frac{\pi}{t} - \frac{2}{t}\arctan\left( \frac{1 + t}{1 - t}u \right)|_{0}^{+ \infty} = \frac{\pi}{t} - \frac{2}{t} \cdot \frac{\pi}{2} = 0.$$

则 $I(t) \equiv C$ （常数），又 $I(0) = 0$ ，所以 $I(t) \equiv 0,( - a \leq t \leq a)$

特别

$$\int_{0}^{\pi}\ln(1 - 2a\cos x + a^{2})dx = I(a) = 0.$$

（2）当 $|a| > 1$ 时，则 $\frac{1}{|a|} < 1$ ，因为

$$\begin{aligned}
\int_{0}^{\pi}\ln(1 - 2a\cos x + a^{2})dx & = \int_{0}^{\pi}\left\lbrack 2\ln|a| + \ln\left( \frac{1}{a^{2}} - 2\frac{1}{a}\cos x + 1 \right) \right\rbrack dx \\
 & = 2\pi\ln|a| + \int_{0}^{\pi}\ln\left( \frac{1}{a^{2}} - 2\frac{1}{a}\cos x + 1 \right)dx
\end{aligned}$$

利用（1）的结论，有

$$\int_{0}^{\pi}\ln\left( \frac{1}{a^{2}} - 2\frac{1}{a}\cos x + 1 \right)dx = 0,\text{所以}\int_{0}^{\pi}\ln\left( 1 - 2a\cos x + a^{2} \right)dx = 2\pi\ln|a|.$$

## 3.积分等式的证明

利用定积分的定义、性质、计算法以及积分变限函数等，可以得到各种形式的积分等式. 在题解中要针对等式的特点，选择适当的方法. 很多题目都有多种证明方法，学习中要勤于总结、归纳，找到解决问题的突破口.

例29 若f (x)在\[a, b\]上连续，证明：对于任意选定的连续函数 $\phi(x)$ ，均有 $\int_{a}^{b}f(x)\phi(x)dx = 0$ 则 $f(x) \equiv 0$

分析 若命题不成立，必 $\exists x_{0} \in \lbrack a,b\rbrack$ 使 $f(x_{0}) \neq 0$ ，由 $f(x)$ 的连续性与函数 ${\mathit{Φ}}(x)$ 的任意性可得到对某些特殊的 ${\mathit{Φ}}(x)$ 必有 $\int_{a}^{b}f(x)\phi(x)dx \neq 0$

证明 假设 $\exists x_{0} \in \lbrack a,b\rbrack$ ，使 $f(x_{0}) \neq 0$ ，不妨设 $f(x_{0}) > 0$

当 $x_{0} \neq a,b$ 时，因为f(x)在\[a, b\]上连续，所以存在 $\delta > 0$ ，使得在 $\lbrack x_{0} - \delta,x_{0} + \delta\rbrack$ 上 $f(x) > 0$ . 令$m = \min_{x_{0} - \delta \leq x \leq x_{0} + \delta}f(x)$ . 按以下方法定义\[a, b\]上的函数 ${\mathit{Φ}}(x)$

在 $\lbrack x_{0} - \delta,x_{0} + \delta\rbrack$ 上 $\phi(x) = \sqrt{\delta^{2} - (x - x_{0})^{2}}$ （以 $(x_{0},0)$ 为中心， $\delta$ 为半径的上半圆弧），其他地方 ${\mathit{Φ}}(x) = 0$ . 所以

( ) ( ) db f x x x =∫ ∫ 0x + 2 π 0x + 2 π( ) ( ) d f x x x m ≥ 0＞ ，（ ( ) d x x = 半圆面积）x - 2 x - 2这与 $\int_{a}^{b}f(x)\phi(x)dx = 0$ 矛盾，所以 $f(x) \equiv 0$

当 $x_{0} = a$ 或b时，只需将区间 $\begin{bmatrix}
x_{0} - \delta,x_{0} + \delta
\end{bmatrix}$ 换为 $\lbrack a,\ a + \delta\rbrack$ 或 $\lbrack b - \delta,b\rbrack$ 即可.

评注 上面证明中 $EF_{1}.$ 数 ${\mathit{Φ}}(x)$ 的构造有多种不同的方法，取 $\phi(x) = f(x)$ 也是一种简洁有效的方法.例 30 设函数f( )x 是闭区间 $\lbrack a,b\rbrack$ 上的非负连续函数，M 是f( )x 在 $\lbrack a,b\rbrack$ 上的最大值，求证：$\lim_{n \rightarrow + \infty}\sqrt[n]{\int_{a}^{b}f^{n}(x)dx} = M$

分析 只需将被积函数在其最大值附近作适当的放大与缩小，利用积分的单调性与极限的夹逼原理就可得到所需的证明.

证明 设 $M = \max_{a \leq x \leq b}f(x)$ . 若 $M = 0$ ，则 $f(x) \equiv 0$ ，等式显然成立.

若 $M > 0$ ，由连续函数的保号性知， $\forall\varepsilon > 0$ ，∃ $\lbrack\alpha,\beta\rbrack \subseteq \lbrack a,b\rbrack$ ，使 $0 < M - \varepsilon \leq f(x) \leq M,x \in \lbrack\alpha,\beta\rbrack$

于是

$$(M - \varepsilon)^{n} \leq f^{n}(x) \leq M^{n},x \in \lbrack\alpha,\beta\rbrack$$

$$(M - \varepsilon)^{n}(\beta - \alpha) \leq \int_{\alpha}^{\beta}f^{n}(x)dx \leq \int_{a}^{b}f^{n}(x)dx \leq M^{n}(b - a)$$

即

$$(M - \varepsilon)\sqrt[n]{\beta - \alpha} \leq \sqrt[n]{\int_{a}^{b}f^{n}(x)dx} \leq M\sqrt[n]{b - a}$$

而 $\lim_{n \rightarrow \infty}\sqrt[n]{\beta - \alpha} = \lim_{n \rightarrow \infty}\sqrt[n]{b - a} = 1$ ，由ε的任意性，有

$$\lim_{n \rightarrow \infty}\sqrt[n]{\int_{a}^{b}f^{n}(x)dx} = M = \max_{a \leq x \leq b}f(x)$$

评注 可类似证明 $\lim_{n - \infty}\lceil\int_{a}^{b}f^{n}(x)dx\rceil^{\frac{1}{n}} = \min_{a \leq x \leq b}f(x)$

例31 设函数 $f(x)\# E\lbrack a,b\rbrack.$ 上连续，且 $f(x) > 0$ ，证明： $\exists\zeta \in (a,b)$ 使得

$$\int_{a}^{\xi}f(x)dx = \int_{\xi}^{b}f(x)dx = \frac{1}{2}\int_{a}^{b}f(x)dx.$$

分 析 若 前 一 等 式 成 立 则 后 一 等 式 自 然 成 立 . 而 前 一 等 式 中 的 $\xi$ 即 为 方 程$\int_{a}^{x}f(t)dx - \int_{x}^{b}f(t)dt = 0$ 的根.

证明 令 $F(x) = \int_{a}^{x}f(t)dx - \int_{x}^{b}f(t)dx(a \leq x \leq b)$ ，由 $f(x)\# E\lbrack a,b\rbrack.$ 上连续，知 $F(x)$ 在 $\lbrack a,b\rbrack.$ 上连续.

又 ( ) ( )d 0, ( ) ( )d 0b bF a f t t F b f t t = - ＜ = ＞ ∫ ∫ ，（∵ f x( ) 0 ＞ ）

由连续函数的介值定理知 $\exists\xi \in (a,b)$ 使得 $F(\mathbf{\xi}) = 0.$ . 即有 $\int_{a}^{\xi}f(x)dx = \int_{\xi}^{b}f(x)dx$

又

$$\int_{a}^{b}f(x)dx = \int_{a}^{\xi}f(x)dx + \int_{\xi}^{b}f(x)dx = 2\int_{a}^{\xi}f(x)dx = 2\int_{\xi}^{b}f(x)dx$$

故

$$\int_{a}^{\xi}f(x)dx = \int_{\xi}^{b}f(x)dx = \frac{1}{2}\int_{a}^{b}f(x)dx.$$

评注 对积分等式中含有中值 $\xi$ 的命题，常用构造辅助函数的方法，在对应区间上应用介值定理或微分（积分）中值定理.

例 32 $f(x) \in C\lbrack - a,a\rbrack(a > 0)$ ，且 $f'(0) \neq 0$

（1）求证： $\forall x \in (0,a),\theta \in (0,1)$ ，等式 $\int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt = x\lbrack f(\theta\mathbf{x}) - f( - \theta\mathbf{x})\rbrack$ 成立.

（2）求极限 $\lim_{x \rightarrow 0^{+}}\theta$

分析 （1）中所证等式的右边含有中值θ，可对左边函数用微分（或积分）中值定理；（2）中的极限可利用（1）中的等式来计算.

证明 令 $F(x) = \int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt,\ x \in (0,a)$ . 由微分中值定理得

$$F(x) - F(0) = F'(\theta x)(x - 0),\theta \in (0,1),$$

因 $F(0) = 0$ ，则

$$\int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt = x\lbrack f(\theta x) - f( - \theta x)\rbrack.$$

（2）由上式变形得 $\frac{\int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt}{2x^{2}} = \frac{f(\theta x) - f( - \theta x)}{2x\theta}\theta$

两边取极限 $x \rightarrow 0^{+}$ 有， $\underset{x0^{+}}{\mathcal{Z}} = \lim_{x0^{+}}\frac{f(x) - f( - x)}{4x} = \frac{1}{2}f'(0)$ ，右 $= f'(0)\lim_{x \rightarrow 0^{+}}\theta$

因 $f'(0) \neq 0$ . 所以 $\lim_{x0^{+}}\theta = \frac{1}{2}$

评注 由于（1）中等式的右边 $\int_{0}^{x}f(t)dt + \int_{0}^{- x}f(t)dt = \int_{0}^{x}\left\lbrack f(t) - f( - t) \right\rbrack dt$ ，所以也可由积分中值定理得到所证的等式.

例 33 设 f( )x 在\[ , \]a b 上连续，且 $\int_{a}^{b}f(x)dx = \int_{a}^{b}xf(x)dx = \int_{a}^{b}x^{2}f(x)dx = 0$ . 求证：f ( ) x 在 ( , ) a b内至少有三个零点.

分析 判断函数的零点，常用介值定理或罗尔定理. 由于该题难以确定f( )x 的符号变化，所以可考虑对其原函数使用罗尔定理.

解 方法1 如果f( )x 在\[ , \]a b 的某个区间上恒为零，则结论成立. 排除这种情况进行以下讨论.

因 f( )x 在\[ , \]a b 上连续，令 $F(x) = \int_{a}^{x}f(t)dt$ ，则 $F(a) = F(b) = 0$ ，且 $F'(x) = f(x)$ ，应用积分中值定理， $\exists c \in (a,b)$ ，使得

$$\int_{a}^{b}xf(x)dx = xF(x)|_{a}^{b} - \int_{a}^{b}F(x)dx = - F(c)(b - a) = 0$$

所以 $F(c) = 0$ 对 F( ) x 在 $\lbrack a,c\rbrack$ 与 $\lbrack c,b\rbrack$ 上分别应用罗尔定理， $\exists c_{1} \in (a,c),\exists c_{2} \in (c,b)$ , 使得

$$F'(c_{1}) = f(c_{1}) = 0,F'(c_{2}) = f(c_{2}) = 0$$

则f( )x 在(a,b)内至少有两个零点 $c_{1},c_{2}(a < c_{1} < c_{2} < b)$

下证f( )x 在(a,b)内至少还有另外的零点. 否则，f( )x 在三个区间 $(a,c_{1}),(c_{1},c_{2}),(c_{2},b)$ )内恒不为零，且依次符号相异. 构造多项式

$$p(x) = (x - c_{1})(x - c_{2}),$$

则在(a,b)内除 $c_{1},c_{2}$ 外，恒有 $p(x)f(x) > 0$ 或 $p(x)f(x) < 0$ ，因此 $\int_{a}^{b}p(x)f(x)dx \neq 0$

将 p x( ) 展开，设 $p(x) = x^{2} + b_{1}x + b_{2}$ ，于是

$$\int_{a}^{b}p(x)f(x)dx = \int_{a}^{b}\left( x^{2} + b_{1}x + b_{2} \right)f(x)dx = 0.$$

矛盾！所以f( )x 在(a,b)内至少有三个零点.

方法2 令 $F(x) = \int_{a}^{x}f(t)dt,G(x) = \int_{a}^{x}F(t)dt,\mathbb{M}F(a) = F(b) = 0,G(a) = 0,$ 应用分部积分法，有

\$\$ 0 = \\int\_ {a} \^ {b} x f (x) \\mathrm{d} x = x F (x) \\big \| \_ {a} \^ {b} - \\int\_ {a} \^ {b} F (x) \\mathrm{d} x = - \\int\_ {a} \^ {b} F (x) \\mathrm{d} x\\tag{①} \$\$

从而 $G(b) = 0$

再作分部积分，有

$$0 = \int_{a}^{b}x^{2}f(x)dx = x^{2}F(x)|_{a}^{b} - 2\int_{a}^{b}xF(x)dx = - 2xG(x)|_{a}^{b} + 2\int_{a}^{b}G(x)dx$$

$$= 2\int_{a}^{b}G(x)dx = 2(b - a)G(c)(a < c < b),(\text{积分中值定理})$$

即有

$$G(c) = \int_{a}^{c}F(t)dt = 0.$$

再由①式可得

$$\int_{c}^{b}F(t)dt = 0$$

对②、③两式，利用积分中值定理知，存在 $\xi_{1} \in (a,c),\xi_{2} \in (c,b)$ ，使得 $F(\xi_{1}) = F(\xi_{2}) = 0$ ，由罗尔定理知f( )x 在 $(a,\xi_{1}),(\xi_{1},\xi_{2}),(\xi_{2},b)$ 内各至少有一个零点.

评注 该题的结论可作如下推广：设 $f(x) \in C\lbrack a,b\rbrack$ ，如果对 $k = 0,1,2,\cdots n$ ，总有 $\int_{a}^{b}x^{k}f(x)dx = 0$ 则 f( )x 在 $(a,b)$ 内至少有n+1个零点.

例 34 函数f(x)在\[a,b\]上连续，且f (x)关于 $x = \frac{a + b}{2}$ 对称. 试证：

$$\int_{a}^{b}f(x)dx = 2\int_{a}^{\frac{a + b}{2}}f(x)dx.$$

分析 先找出f(x)关于 $x = \frac{a + b}{2}$ 对称的函数关系式，再利用该关系式根据等式两边积分限及被积函数的差异找到适当的代换

证明 由 f (x)关于 $x = \frac{a + b}{2}$ 对称. 得

$$f(x) = f\left( \frac{a + b}{2} - \left( \frac{a + b}{2} - x \right) \right) = f\left( \frac{a + b}{2} + \left( \frac{a + b}{2} - x \right) \right) = f(a + b - x)$$

则

$$\int_{a}^{b}f(x)dx = \int_{a}^{\frac{a + b}{2}}f(x)dx + \int_{\frac{a + b}{2}}^{b}f(x)dx,$$

由于

$$\int_{\frac{a + b}{2}}^{b}f(x)dx = \int_{\frac{a + b}{2}}^{b}f(a + b - x)dx\overset{u = a + b - x}{=} - \int_{\frac{a + b}{2}}^{a}f(u)dx = \int_{a}^{\frac{a + b}{2}}f(x)dx$$

所以 $\int_{a}^{b}f(x)dx = 2\int_{a}^{\frac{a + b}{2}}f(x)dx$

评注 若需证明的等式两边均为积分形式，且被积函数或其主要部分类型相同，可采用换元积分法. 要根据等式两边被积函数或积分限的差异找到适当的代换.

例35 设φ( )x 为可微函数 $y = f(x)$ 的反函数，且 $f(1) = 0$ ，证明：

$$\int_{0}^{1}\left\lbrack \int_{0}^{f(x)}\varphi(t)dt \right\rbrack dx = 2\int_{0}^{1}xf(x)dx$$

分析 右边积分的被积函数为积分上限函数，作分部积分可得到化简

证明

$$\begin{matrix}
\int_{0}^{1}\left\lbrack \int_{0}^{f(x)}\varphi(t)dt \right\rbrack dx = x\int_{0}^{f(x)}\varphi(t)dt|_{0}^{1} - \int_{0}^{1}x\varphi\lbrack f(x)\rbrack \cdot f'(x)dx. \\
 = 0 - \int_{0}^{1}x^{2}f'(x)dx = - \int_{0}^{1}x^{2}df(x) = - x^{2}f(x)|_{0}^{1} + 2\int_{0}^{1}xf(x)dx = 2\int_{0}^{1}xf(x)dx.
\end{matrix}$$

评注 若被积函数中含有抽象函数的导数、反函数或积分上限函数等，则适宜于用分部积分来化简.

例 36 设 $f'(x)$ 是连续函数， $F(x) = \int_{0}^{x}f(t)f'(2a - t)dt$ . 证明：

$$F(2a) - 2F(a) = f^{2}(a) - f(0)f(2a).$$

分析 等式右边被积式中含有抽象函数的导数，作分部积分化简.

证明

$$\begin{aligned}
F(2a) - 2F(a) & = \int_{0}^{2a}f(t)f'(2a - t)dt - 2\int_{0}^{a}f(t)f'(2a - t)dt \\
 & = \int_{a}^{2a}f(t)f'(2a - t)dt - \int_{0}^{a}f(t)f'(2a - t)dt
\end{aligned}$$

又

$$\int_{a}^{2a}f(t)f'(2a - t)dt = - f(t)f(2a - t)|_{a}^{2a} + \int_{a}^{2a}f'(t)f(2a - t)dt$$

\$\$ = f \^ {2} (a) - f (0) f (2 a) + \\int\_ {a} \^ {2 a} f \^ {\\prime} (t) f (2 a - t) d t\\tag{②} \$\$

而

\$\$ \\int\_ {a} \^ {2 a} f \^ {\\prime} (t) f (2 a - t) \\mathrm{d} t = - \\int\_ {a} \^ {0} f (u) f \^ {\\prime} (2 a - u) \\mathrm{d} u = \\int\_ {0} \^ {a} f (t) f \^ {\\prime} (2 a - t) \\mathrm{d} t\\tag{③} \$\$

将②，③式代入①式可得 $F(2a) - 2F(a) = f^{2}(a) - f(0)f(2a)$

例37 令P t( )是一个不为常数的实系数多项式. 证明：联立方程组 $0 = \int_{0}^{x}P(t)\sin tdt = \int_{0}^{x}P(t)\cos tdt$ 只有有限多个实数解.

分析 被积函数是多项式与正、余弦函数的乘积，需多次用分部积分计算. 算出积分后再讨论方程组解的个数.

解 令 $\mathcal{Q} = P - P' + P^{(4)} - \cdots$ ，反复应用分部积分法，所给出的方程组变为

$$\begin{matrix}
\int_{0}^{x}P(t)\sin tdt = - Q(x)\cos x + Q'(x)\sin x + Q(0) = 0 \\
\int_{0}^{x}P(t)\cos tdt = Q(x)\sin x + Q'(x)\cos x - Q'(0) = 0
\end{matrix}$$

由上面两式可推出

\$\$ Q (x) = Q \^ {\\prime} (0) \\sin x + Q (0) \\cos x\\tag{①} \$\$

因为P与Q是次数为正数的多项式，因此①式的右边有是界的. 方程①所具有的全部解在某个区间 $|x| \leq M$ 中. 在这样一个区间中， $P(x)\sin x$ 只有有限多个零点，由罗尔定理知 $\int_{0}^{x}P(x)\sin tdt = 0$ 至多还有另外的一个零点.

例 38 设 $f(x) \in C^{(2)}\lbrack a,b\rbrack$ ，试证： $\exists\xi \in (a,b)$ ，使

$$\int_{a}^{b}f(x)dx = f\left( \frac{a + b}{2} \right)(b - a) + \frac{1}{24}f^{''}(\xi)(b - a)^{3}$$

分析 由等式右边的形式可看出应将f(x)在点 $x_{0} = \frac{a + b}{2}$ 处展开为一阶泰勒公式，再作积分即可.证明 将f(x)在点 $x_{0} = \frac{a + b}{2}$ 处展开为一阶泰勒公式.

$$f(x) = f\left( \frac{a + b}{2} \right) + f'\left( \frac{a + b}{2} \right)\left( x - \frac{a + b}{2} \right) + \frac{1}{2!}f^{''}(\eta)\left( x - \frac{a + b}{2} \right)^{2}\text{(其中}\eta\text{间于}x\text{与}\frac{a + b}{2}\text{之间)}$$

积分得

$$\int_{a}^{b}f(x)dx = f\left( \frac{a + b}{2} \right)(b - a) + \frac{1}{2}\int_{a}^{b}f^{''}(\eta)\left( x - \frac{a + b}{2} \right)^{2}dx$$

由积分第一中值定理知 $\exists\xi \in (a,b)$ ，使

$$\int_{a}^{b}f^{''}(\eta)\left( x - \frac{a + b}{2} \right)^{2}dx = f^{''}(\xi)\int_{a}^{b}\left( x - \frac{a + b}{2} \right)^{2}dx = f^{''}(\xi)\frac{1}{12}(b - a)^{3}.$$

所以

$$\int_{a}^{b}f(x)dx = f\left( \frac{a + b}{2} \right)(b - a) + \frac{1}{24}f^{''}(\xi)(b - a)^{3}.$$

评注 当所证明的等式的一边为积分形式，另一边为导数形式时，可将被积函数在所需点（一般根据导数形式端确定展开点）展开成泰勒公式，再作积分,并对泰勒公式余项做适当的处理（一般利用介值定理或积分中值定理）.

## 4.积分不等式的证明

含有积分形式的不等式是一类常见的不等式，证明这类不等式的主要途径有四种：一是对被积函数作适当的放大或缩小，再利用定积分的单调性（积分估值定理与绝对值不等式均是其特例）作证明；二是利用积分变限函数将积分不等式转化为函数不等式，再利用微分学的方法（如有界性、单调性、极值、凸凹性等）完成不等式的证明；三是利用积分中值定理或通过积分的计算取掉积分号再作估计；四是利用一些已知不等式（如柯西不等式，三角不等式等）.

例 39 证明 $\int_{0}^{\sqrt{2\pi}}\sin x^{2}dx > 0$

分析 被积函数的原函数不是初等函数，积分不能算出，将积分作适当的变形，能判断被积函数在积分区域内大于零即可.

证明 令 $x = \sqrt{t}$ ，则
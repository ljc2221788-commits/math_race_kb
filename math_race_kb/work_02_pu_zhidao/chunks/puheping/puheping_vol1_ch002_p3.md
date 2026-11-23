chars=11442 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第1章 函数、极限、连续 | part=3/8
$$1 \geq \frac{x}{\lbrack x\rbrack} \geq \frac{x}{x - 1}$$

而 $\lim_{x \rightarrow \infty}\frac{x}{x - 1} = 1,$ , 由夹逼原理知 $\lim_{x \rightarrow \infty}\frac{x}{\lbrack x\rbrack} = 1$

方法 2 因为 $x = \lbrack x\rbrack + r,(0 \leq r < 1)$ ，所以

$$\lim_{x \rightarrow \infty}\frac{x}{\lbrack x\rbrack} = \lim_{x \rightarrow \infty}\frac{\lbrack x\rbrack + r}{\lbrack x\rbrack} = 1$$

例 17 求 $\lim_{n \rightarrow \infty}\left( \frac{1}{n^{2} + n + 1} + \frac{2}{n^{2} + n + 2} + \cdots + \frac{n}{n^{2} + n + n} \right)$

分析 这是无穷和形式的极限. 为化简数列，可将各分式的分母作适当的放大与缩小（形成公分母）达到通分化简的效果，再用夹逼原理求极限.

解 记 $x_{n} = \frac{1}{n^{2} + n + 1} + \frac{2}{n^{2} + n + 2} + \cdots + \frac{n}{n^{2} + n + n}$ ，则

$$\frac{1 + 2 + \cdots + n}{n^{2} + n + n} < x_{n} < \frac{1 + 2 + \cdots + n}{n^{2} + n + 1}$$

因为 $\lim_{n \rightarrow \infty}\frac{1 + 2 + \cdots + n}{n^{2} + n + n} = \lim_{n \rightarrow \infty}\frac{1}{2}\frac{n(n + 1)}{n^{2} + 2n} = \frac{1}{2},\lim_{n \rightarrow \infty}\frac{1 + 2 + \cdots + n}{n^{2} + n + 1} = \lim_{n \rightarrow \infty}\frac{1}{2}\frac{n(n + 1)}{n^{2} + n + 1} = \frac{1}{2}.$

所以 $\lim_{n \rightarrow \infty}x_{n} = \frac{1}{2}$

评注 （1）用夹逼原理求极限 $\lim_{n \rightarrow \infty}c_{n}$ 的关键是将数列 $c_{n}$ 作适当的缩小与放大来得到 $a_{n}$ 与 $b_{n}$ ，即 $a_{n} \leq c_{n} \leq b_{n}$ , 且 $a_{n}$ 与 $b_{n}$ 有相同的极限.

（2）夹逼原理常用于求（数列极限中）无穷和的极限问题. 若和的各项为分式，且各分母不同（但为等价无穷大），则可通过各项分母的放缩（保持等价性）以形成公分母，达到通分化简的效果，再用夹逼原理求极限.

例18 求极限 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}(n + 1 - k)\lbrack nC_{n}^{k}\rbrack^{- 1}$

分析 这是无穷和形式的极限，将通项写成分式后作适当的放大与缩小，再用夹逼原理

解 $C_{n}^{k} = \frac{n(n - 1)\cdots(n - k + 1)}{k!}$

当 $k < n$ 时 ，有

$$(n + 1 - k)\left( nC_{n}^{k} \right)^{- 1} = n^{- 2}\frac{k!}{(n - 1)\cdots(n - k + 2)} \leq 2n^{- 2}$$

因此

$$0 < \sum_{k = 1}^{n}(n + 1 - k)\left( nC_{n}^{k} \right)^{- 1} \leq 2\sum_{k = 1}^{n - 1}n^{- 2} + \frac{1}{n} < \frac{2}{n} + \frac{1}{n} = \frac{3}{n} \rightarrow 0(n \rightarrow \infty)$$

所以 $\lim_{n\infty}\sum_{k = 1}^{n}(n + 1 - k){\lbrack nC_{n}^{k}\rbrack}^{- 1} = 0$

例19 求极限 $\lim_{n \rightarrow \infty}\frac{\sum_{k = 1}^{n}\frac{1}{k}}{\ln n}$

分析 分母是lnn，分子最好能用对应的函数形式来估计. 由于 $(\ln x)'|_{x = k} = \frac{1}{k}$ ，所以想到用定积分的不等式性质来对分子作放大与缩小.

解 由于 $y = \frac{1}{x}\overleftarrow{\mathcal{\{}\mathcal{E}}x > 0$ 时单调减少，则

$$\int_{k}^{k + 1}\frac{1}{x}dx \leq \frac{1}{k} \leq \int_{k - 1}^{k}\frac{1}{x}dx$$

$$\int_{1}^{n + 1}\frac{1}{x}dx = \sum_{k = 1}^{n}{\int_{k}^{k + 1}\frac{1}{x}}dx \leq \sum_{k = 1}^{n}\frac{1}{k} \leq \sum_{k = 2}^{n}{\int_{k - 1}^{k}\frac{1}{x}}dx + 1 = \int_{1}^{n}\frac{1}{x}dx + 1$$

即

$$\ln(n + 1) \leq \sum_{k = 1}^{n}\frac{1}{k} \leq \ln n + 1 \Rightarrow \frac{\ln(n + 1)}{\ln n} \leq \frac{\sum_{k = 1}^{n}\frac{1}{k}}{\ln n} \leq \frac{\ln n + 1}{\ln n}$$

而 $\lim_{n \rightarrow \infty}\frac{\ln(n + 1)}{\ln n} = 1 = \lim_{n \rightarrow \infty}\frac{\ln n + 1}{\ln n}$ ，所以 $\lim_{n \rightarrow \infty}\frac{\sum_{k = 1}^{n}\frac{1}{k}}{\ln n} = 1$

例20 设数列 $\left\{ a_{n} \right\}$ 满足条件 $(2 - a_{n})a_{n + 1} = 1,n \geq 1$ . 试证：当 $n \rightarrow \infty$ 时 $\lim a_{n}$ 存在且等于1.

分析 数列的表达式由递推关系式给出，常用单调有界原理证明极限存在，再设法求出极限. 若能由递推公式求出数列的通项表达式，再求极限就更为方便

证明 方法1 记 $f(x) = \frac{1}{2 - x}$ ，则有 $a_{n + 1} = f(a_{n})$

先证明当 $x < 2$ 时，有 $x \leq f(x)$ ①成立.

事实上，由

$$\frac{1}{2 - x} - x = \frac{(1 - x)^{2}}{2 - x} > 0$$

立即知①为真.

又若 $x \leq 1$ ，则 \$f ( x ) \\leqslant 1 \\textcircled { 2 }\$

设 $1 < a_{1} < 3/2$ . 可断言对某个n，必有 $a_{n} \geq \frac{3}{2}$ . 假若不然，由①式可得1≤ $a_{1}$ ≤ $a_{2} \leq \cdots \leq \frac{3}{2}$ ，所以$\left\{ a_{n} \right\}$ 是收敛的，设收敛于 L，则 $1 < L \leq \frac{3}{2}$ ，且 $f(L) = L$ ，但这样的 L 并不存在，因此有 $a_{n} \geq \frac{3}{2}$ ，从而 $a_{n + 2} \leq 1$ . （注意：由题设给定的递推公式，我们不必担心对某个k成立 $a_{k} = 2$ 的可能性.）

所以总有一个指标p使得 $a_{p} \leq 1$ ，由①式与②式知： $a_{p} \leq a_{p + 1} \leq a_{p + 2} \leq \cdots \leq 1$

因此，序列收敛于一数M，且 $f(M) = M$ . 由此解得 $M = 1$

方法 2 $a_{n + 1} - a_{n} = \frac{1}{2 - a_{n}} - a_{n} = \frac{\left( 1 - a_{n} \right)^{2}}{2 - a_{n}}$

若 $a_{n} < 2$ ，则有 $a_{n + 1} - a_{n} > 0\ ,\{ a_{n}\}$ 单增上有界，所以 $\left\{ a_{n} \right\}$ 收敛.

若有某个 $a_{n} > 2$ ，由 $a_{n + 1} = \frac{1}{2 - a_{n}}$ 知，存在 $p > n$ ， 使 $a_{p} \leq a_{p + 1} \leq a_{p + 2} \leq \cdots \leq 1$ $\left\{ a_{n} \right\}$ 也收敛.方法3 若 $\exists m \in \mathbf{N}$ ，使 $a_{m} = 1$ ，则对 $\forall n > m$ ，有 $a_{n} = 1$ ，所以 $\lim a_{n} = 1$ 若 $\forall a_{n} \neq 1$ ，令 $b_{n} = a_{n} - 1$ ，由题设条件有

$$(1 - b_{n})(1 + b_{n + 1}) = 1 \Rightarrow \frac{1}{b_{n + 1}} - \frac{1}{b_{n}} = - 1 \Rightarrow b_{n} = \frac{1}{\frac{1}{b_{1}} + 1 - n} \rightarrow 0,$$

所以 $\lim a_{n} = 1$

例 21 设 $:F(x,y) = \frac{f(y - x)}{2x},F(1,y) = \frac{y^{2}}{2} - y + 5,x_{0} > 0,x_{1} = F(x_{0},2x_{0}),\cdots,x_{n + 1} = F(x_{n},2x_{n}),$ $(n = 1,2,\cdots)$ . 证明 $\lim_{n \rightarrow \infty}x_{n}$ 存在，并求该极限.

分析 求出 $F(x,y)$ 的表达式就知道了数列 $x_{n}$ 的递推关系式，再用单调有界原理求极限.

解 令 $\times x = 1,\frac{f(y - 1)}{2} = F(1,y) = \frac{y^{2}}{2} - y + 5,f(y - 1) = y^{2} - 2y + 10 = (y - 1)^{2} + 9 = 11.$

$$f(y - x) = (y - x)^{2} + 9,\quad F(x,y) = \frac{(y - x)^{2} + 9}{2x}$$

$$x_{1} = \frac{\left( 2x_{0} - x_{0} \right)^{2} + 9}{2x_{0}} = \frac{x_{0}^{2} + 9}{2x_{0}},\ldots,x_{n + 1} = \frac{x_{n}^{2} + 9}{2x_{n}} = \frac{1}{2}\left( x_{n} + \frac{9}{x_{n}} \right) \geq \sqrt{x_{n} \cdot \frac{9}{x_{n}}} = 3,(\text{有下界})$$

又

$$\frac{x_{n + 1}}{x_{n}} = \frac{1}{2}\left( 1 + \frac{9}{x_{n}^{2}} \right) \leq \frac{1}{2}\left( 1 + \frac{9}{3^{2}} \right) = 1,$$

所以 $\left\{ x_{n} \right\}$ 单调减少并有下界，故 $\lim_{n \rightarrow \infty}x_{n}$ .存在

令 $\lim_{n \rightarrow \infty}x_{n} = A;$ , 在 $x_{n + 1} = \frac{{x_{n}}^{2} + 9}{2x_{n}}$ 的两边取极限得

$$A = \frac{A^{2} + 9}{2A} \Rightarrow A = 3,(A = - 3\text{舍去}),\text{所以}\lim_{n \rightarrow \infty}x_{n} = 3.$$

评注 单调有界原理多用于求递推关系式给出的数列极限. 在证明单调性和有界性时，有时先证明有界性，再利用有界性来证明单调性；有时先证明单调性，再利用单调性来证明有界性；有时互不利用而各自独立证明.

证明有界性常用的方法有：从数列的递推关系式观察；用已知不等式推出；用归纳法证明；利用单调性证明；由递推式 $x_{n + 1} = f(x_{n})$ 中函数 $f(x)$ 的有界性（或最大最小值）得到.

证明单调性的常用方法有：比值法------讨论 $x_{n + 1} \mid x_{n}$ 与1的大小；差值法------讨论 $x_{n + 1} - x_{n}$ 与0的大小；由递推式 $x_{n + 1} = f(x_{n})$ 中函数 $f(x)$ 的单调性得到（如果 $f'(x) > 0$ ，则当 $x_{0}$ ≤ $x_{1}$ 时， $\{ x_{n}\}$ 单增；否则，单减）；用数学归纳法或其他方法直接比较 $x_{n + 1}$ 与 $x_{n}$ 的大小.

例如，设 $x_{1} > 0,x_{n + 1} = \frac{1}{4}\left( 3x_{n} + \frac{a}{x_{n}^{3}} \right)(a > 0).$ , 则

$$x_{n + 1} = \frac{1}{4}\left( x_{n} + x_{n} + x_{n} + \frac{a}{x_{n}^{3}} \right) \geq \sqrt[4]{x_{n} \cdot x_{n} \cdot x_{n} \cdot \frac{a}{x_{n}^{3}}} = \sqrt[4]{a}(\text{有下界})$$

单调性可由 $\frac{x_{n + 1}}{x_{n}} = \frac{1}{4}\left( 3 + \frac{a}{x_{n}^{4}} \right) < \frac{1}{4}\left( 3 + \frac{a}{a} \right) = 1$ 得到（这里用到了 $\left\{ x_{n} \right\}$ 的下有界）.

又如， 设 $x_{n} = \sqrt{3 + \sqrt{3 + \sqrt{\cdots + \sqrt{3}}}}$ ， 易见 $\left\{ x_{n} \right\}$ 是单调递增的，且有 $x_{n}^{2} = 3 + x_{n - 1}$ , 所以 $x_{n} =$ $\frac{3}{x_{n}} + \frac{x_{n - 1}}{x_{n}} < \frac{3}{x_{1}} + 1 = \sqrt{3} + 1$ ，即 $\left\{ x_{n} \right\}$ 有上界（这里用到了 $\left\{ x_{n} \right\}$ 的单调性）.

（2）用单调有界准则求极限时，必须先证明数列收敛，否则会出现错误. 例如，设 $a_{1} = 2,a_{n} = 2a_{n - 1}$ $(n \geq 2)$ , 则 $a_{n} = 2^{n} \rightarrow \infty$ , 若设 $\lim_{n \rightarrow \infty}a_{n} = A,$ 则有 $A = 2A \Rightarrow A = 0$ （错）.

例 22 设 $x_{1} = 1,x_{n} = 1 + \frac{1}{1 + x_{n - 1}},(n = 2,3,\cdots)$ . 证明 $\lim_{n \rightarrow \infty}x_{n}$ 存在，并求该极限.

分析 观察前几项，易发现数列不具有单调性，但其奇偶子列有单调性. 若能证明数列的奇偶子列都有极限且极限相等，则数列的极限也就存在了.

解 方法1 $x_{1} = 1,x_{2} = \frac{3}{2},x_{3} = \frac{7}{5},x_{4} = \frac{17}{12},\cdots$ ，数列不具有单调性.

考虑 $\left\{ x_{n} \right\}$ 的奇偶子列 $\left\{ x_{2n - 1} \right\},\left\{ x_{2n} \right\}$

易见 $x_{1} < x_{3},\ x_{2} > x_{4}$ ， 假设 $x_{2k - 1} < x_{2k + 1},\ x_{2k} > x_{2k + 2},$

则

$$x_{2k + 3} = 1 + \frac{1}{1 + x_{2k + 2}} > 1 + \frac{1}{1 + x_{2k}} = x_{2k + 1}$$

$$x_{2k + 4} = 1 + \frac{1}{x_{2k + 3} + 1} < 1 + \frac{1}{x_{2k + 1} + 1} = x_{2k + 2}$$

即 $\left\{ x_{2n - 1} \right\}$ 单调递增， $\left\{ x_{2n} \right\}$ 单调递减.显然 $0 < x_{n} < 2$ ，故 $\left\{ x_{2n - 1} \right\},\left\{ x_{2n} \right\}$ 都收敛.

设 $\lim_{n\infty}x_{2n} = a\ ,\lim_{n\infty}x_{2n - 1} = b$ ，由 $x_{n + 1} = 1 + \frac{1}{1 + x_{n}}$ 得 $a = 1 + \frac{1}{1 + b},\ b = 1 + \frac{1}{1 + a}.$

可解出 $b = a = \pm \sqrt{2}$ . 所以 $\left\{ x_{n} \right\}$ 收敛，由 $x_{n} > 0$ 知， $\lim_{n \rightarrow \infty}x_{n} = \sqrt{2}$

方法2 解方程 $x = 1 + \frac{1}{1 + x}$ , 得 $x = \pm \sqrt{2}$

因为 $\mid x_{n} - \sqrt{2} \mid = \left| 1 + \frac{1}{1 + x_{n - 1}} - \sqrt{2} \right| = \left| \frac{(1 - \sqrt{2})(x_{n - 1} - \sqrt{2})}{1 + x_{n - 1}} \right| < (\sqrt{2} - 1)\left| x_{n - 1} - \sqrt{2} \right|$ (因为 $x_{n - 1} > 0) <$

$$(\sqrt{2} - 1)^{2}\left| x_{n - 2} - \sqrt{2} \right| < \ldots < (\sqrt{2} - 1)^{n - 1}\left| x_{1} - \sqrt{2} \right| = (\sqrt{2} - 1)^{n} \rightarrow 0.$$

所以

$$\lim_{n \rightarrow \infty}x_{n} = \sqrt{2}.$$

评注 （1）若数列由递推公式 $x_{n} = f(x_{n - 1})$ 给出，而方程 $x = f(x)$ 有根 $x = a$ （称a为f x( )的不动点），用上面的方法2（夹逼原理）证明 $\lim_{n \rightarrow \infty}x_{n} = a$ 更为简便.

（2）数列 $x_{n} = f(x_{n - 1})$ 的单调性与有界性也都取决于函数f x( ) 的性态. 在某个范围内，如果$x > f(x)$ ，则数列单调递减；如果 $x < f(x)$ ，则数列单调递增. 所以也可以用导数为工具来作相应的研究.

例 23 设 $x_{1} = \ln a\ ,x_{n} = \sum_{i = 1}^{n - 1}\ln(a - x_{i}),n > 1$ . 试证明： $\lim_{n \rightarrow \infty}x_{n} = a - 1$

分析 所给数列满足递推公式： $x_{n + 1} = x_{n} + \ln(a - x_{n})$ ，为判断数列的有界性与单调性，可考虑函数 $f(x) = x + \ln(a - x)(x < a)$ 的最值以及 $f(x)$ 与x的大小关系.

解 因为 $x_{n} = \sum_{i = 1}^{n - 1}\ln(a - x_{i}),n > 1$ ，则有 $x_{n + 1} = x_{n} + \ln(a - x_{n})$

令 $f(x) = x + \ln(a - x)(x < a)$ ，则 $f'(x) = 1 - \frac{1}{a - x},x = a - 1$ 是函数的唯一驻点.

当 $x < a - 1$ 时 f x′( ) 为正，当 $x > a - 1$ 时 $f'(x)$ 为负，所以 $f(a - 1) = a - 1$ 是 f 的最大值，即有$f(x) \leq a - 1$ .故 $\{ x_{n}\}$ 上有界.

又若 $x \leq a - 1$ ，则 $\ln(a - x) \geq 0$ ，故 $f(x) \geq x.$ . 即 $\{ x_{n}\}$ 单调增加，故数列 $\{ x_{n}\}$ 有极限，记为A. 在 $x_{n + 1} = x_{n} + \ln(a - x_{n})$ 的两边取极限得

$$A = A + \ln(a - A) \Rightarrow \ln(a - A) = 0.\text{所以}\quad\lim_{n \rightarrow \infty}x_{n} = A = a - 1$$

评注 从几何上看，数列 $\{ x_{n}\}$ 的极限即为直线 $y = x$ 与曲线 $y = f(x)$ 交点的横（纵）坐标. 本例中的 $f(x) = x + \ln(a - x)$ （见图1.1），其有向折线表示了 $x_{n}$ 的递推过程.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId21.jpg){width="4.027777777777778in" height="3.638888888888889in"}

例24 证明数列 $x_{n} = 1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} - \ln n$ .的极限存在

图 1.1

分析 由不等式 $\frac{1}{n + 1} < \ln\left( 1 + \frac{1}{n} \right) < \frac{1}{n}$ 容易判断数列的单调性与有界性

证明 $x_{n + 1} - x_{n} = \frac{1}{n + 1} - \ln(n + 1) + \ln n = \frac{1}{n + 1} - \ln\left( \frac{n + 1}{n} \right) < 0 \Rightarrow \{ x_{n}\}$ .单调递减

又

$$\begin{matrix}
x_{n} > \ln(1 + 1) + \ln\left( 1 + \frac{1}{2} \right) + \ldots + \ln\left( 1 + \frac{1}{n} \right) - \ln n\left( \because\frac{1}{k} > \ln\left( 1 + \frac{1}{k} \right) \right) \\
 = \ln 2 + \ln\frac{3}{2} + \ldots + \ln\frac{n + 1}{n} - \ln n \\
 = \ln\left( 2 \cdot \frac{3}{2} \cdot \frac{4}{3} \cdot \ldots \cdot \frac{n}{n - 1}\frac{n + 1}{n} \right) - \ln n = \ln(n + 1) - \ln n > 0.
\end{matrix}$$

$\left\{ x_{n} \right\}$ 0有下界 ，所以 $x_{n}$ .的极限存在

评注 （1）单调有界原理只是极限存在的一个充分条件，该原理并未给出求极限的方法，要计算极限还需要借助其他各种方法.

（2）该题的极限是个无理数（叫欧拉常数），其值为 0.5772156649....

例 25 证明 $\lim_{n \rightarrow \infty}\underset{n \uparrow}{\underbrace{\cos\mathbf{c}\mathbf{o}\mathbf{s}\cdots\mathbf{c}\mathbf{o}\mathbf{s}x}}$ 存在，且其极限是方程 $\cos x - x = 0$ 的根.

分析 数列的递推关系式为 $x_{n + 1} = \cos x_{n}$ ，可用夹逼原理证明其极限

证明 令 $f(x) = \cos x - x,$ 则 $f(0) = 1 > 0,f(1) = \cos 1 - 1 < 0 \Rightarrow \cos x - x = 0$ (0,1) ,在 内有根 设根为a，即 $a = \cos a$

以下证明： $\lim_{n \rightarrow \infty}\underset{n \uparrow}{\underbrace{\cos\cos\cdots\cos x}} = a$

记 $x_{1} = \cos x,\ x_{n + 1} = \cos x_{n}(n = 2,3,\cdots).$ , 则
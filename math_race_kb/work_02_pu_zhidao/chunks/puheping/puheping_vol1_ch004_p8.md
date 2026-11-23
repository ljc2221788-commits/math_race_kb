chars=11608 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 3 章 一元函数积分学 | part=8/12
$$\begin{aligned}
 & \int_{0}^{1}(f(x))^{3}dx \leq \int_{0}^{1}f(x)dx\int_{0}^{x}2f(y)dy = \int_{0}^{1}f(x)dx\int_{0}^{1}f(y)dy(\text{二重积分的对称性}) \\
 & \quad\quad = \left( \int_{0}^{1}f(x)dx \right)^{2}.
\end{aligned}$$

评注 二重积分的对称性见5.1节例4评注（2）.

例 48 设 f(x)在\[0,1\]上具有二阶连续导数，且 $f(0) = f(1) = 0$ ，在 (0,1) 内 $f(x) \neq 0$ . 试证：$\int_{0}^{1}\left| \frac{f^{''}(x)}{f(x)} \right|dx > 4$

分析 令 $f(x_{0}) = \max_{0 \leq x \leq 1}f(x)$ ，由题设条件易知 $\left| f(x_{0}) \right| > 0$ ，于是 $\int_{0}^{1}|\frac{f^{''}(x)}{f(x)}|dx > \frac{1}{|f(x_{0})|}\int_{0}^{1}|f^{''}(x)|dx$ 只需证明 $\frac{1}{\left| f(x_{0}) \right|}\int_{0}^{1}\left| f^{''}(x) \right|dx > 4$

证明 如果 $\int_{0}^{1}\left| \frac{f^{''}(x)}{f(x)} \right|dx$ 发散，则显然有 $\int_{0}^{1}\left| \frac{f^{''}(x)}{f(x)} \right|dx \geq 4$ . 以下设 $\int_{0}^{1}\left| \frac{f^{''}(x)}{f(x)} \right|dx$ 收敛.

因为(0, 1)内 $f(x) \neq 0$ ，可设 $f(x) > 0.$ . 由知 $f(0) = f(1) = 0$ 知， $\exists x_{0} \in (0,1)$ )使 $f(x_{0}) = \max_{0 \leq x \leq 1}\{ f(x)\}$

所以

\$\$ \\int\_ {0} \^ {1} \\left\| \\frac {f \^ {\\prime \\prime} (x)}{f (x)} \\right\| \\mathrm{d} x \\geqslant \\frac {1}{f \\left(x \_ {0}\\right)} \\int\_ {0} \^ {1} \\left\| f \^ {\\prime \\prime} (x) \\right\| \\mathrm{d} x\\tag{①} \$\$

在区 $\mathsf{\Gamma}\lbrack\exists\rbrack(0,x_{0}){\mathit{Ξ}}(x_{0},1)$ 上分别用拉格朗日定理，有

$$f'(\alpha) = \frac{f(x_{0})}{x_{0}},\quad f'(\beta) = - \frac{f(x_{0})}{1 - x_{0}},(0 < \alpha < x_{0} < \beta < 1)$$

所以

$$\int_{0}^{1}\left| f^{''}(x) \right|dx \geq \int_{\alpha}^{\beta}\left| f^{''}(x) \right|dx \geq \left| \int_{\alpha}^{\beta}\left| f^{''}(x) \right|dx \right| = \left| f'(\beta) - f'(\alpha) \right| = \frac{f\left( x_{0} \right)}{x_{0}\left( 1 - x_{0} \right)} \geq 4f\left( x_{0} \right)$$

即 $\frac{1}{f(x_{0})}\int_{0}^{1}|f^{''}(x)|dx \geq 4$ ，由①式得 $\int_{0}^{1}\left| \frac{f^{''}(x)}{f(x)} \right|dx > 4$

评注 由拉格朗日中值定理的几何意义（如图3.1所示）可知，证明中之所以选取函数的最大值点 $x_{0}$ ，是为了使 $\left| f'(\beta) - f'(\alpha) \right|$ 的值相对较大.

例 49 设 $f^{''}(x) \in C\lbrack a,b\rbrack$ ，且 $f(a) = f(b) = 0$ ，求证：

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId69.jpg){width="4.138888888888889in" height="2.5277777777777777in"}

$$\left| \int_{a}^{b}f(x)dx \right| \leq \frac{(b - a)^{3}}{12}\max_{a \leq x \leq b}|f^{''}(x)|.$$

图 3.1

分析 $f^{''}(x) \in C\lbrack a,b\rbrack$ 知 $\max_{a \leq x \leq b}|f'(x)|$ 存在（也表示 $f^{''}(x)$ 有界），可将f用泰勒公式展开后再作积分的估计.

证明 方法 1

$$f(t) = f(x) + f'(x)(t - x) + \frac{f^{''}(\xi)}{2!}(t - x)^{2},\quad(t,x \in \lbrack a,b\rbrack)$$

所以

$$0 = f(a) = f(x) + f'(x)(a - x) + \frac{f^{''}(\xi)}{2!}(a - x)^{2}$$

$$f(x) = f'(x)(x - a) - \frac{f^{''}(\xi)}{2!}(a - x)^{2}$$

所以

$$\begin{aligned}
\int_{a}^{b}f(x)dx & = \int_{a}^{b}f'(x)(x - a)dx - \int_{a}^{b}\frac{f^{''}(\xi)}{2!}(x - a)^{2}dx \\
 & = f(x)(x - a)|_{a}^{b} - \int_{a}^{b}f(x)dx - \frac{1}{2}\int_{a}^{b}f^{''}(\xi)(x - a)^{2}dx \\
 & \int_{a}^{b}f(x)dx = - \frac{1}{4}\int_{a}^{b}f^{''}(\xi)(x - a)^{2}dx
\end{aligned}$$

于是 ( )d b f x x∫ ≤ 2( ) ( ) d f x a xξ ′′ - ≤ 3 1 ( 2 ) max ( ) ( ) d max ( ) . b b a f x x a x f x - ′′ ′′ - = ∫a 4 a x b≤ ≤ 12 a x b≤ ≤

方法2 为了将 $f^{''}(x)$ 引入积分式中, 可考虑用分部积分

$$\begin{matrix}
\frac{1}{2}\int_{a}^{b}f^{''}(x)(x - a)(x - b)dx = \frac{1}{2}\int_{a}^{b}(x - a)(x - b)df'(x) \\
 = \frac{1}{2}(x - a)(x - b)f'(x)|_{a}^{b} - \frac{1}{2}\int_{a}^{b}f'(x)(2x - a - b)dx \\
 = - \frac{1}{2}\int_{a}^{b}(2x - a - b)df(x) = - \frac{1}{2}f(x)(2x - a - b)|_{a}^{b} + \frac{1}{2}\int_{a}^{b}f(x)2dx \\
 = \int_{a}^{b}f(x)dx
\end{matrix}$$

所以

$$\left| \int_{a}^{b}f(x)dx \right| = \left| \frac{1}{2}\int_{a}^{b}f^{''}(x)(x - a)(x - b)dx \right| \leq \frac{1}{2}\int_{a}^{b}\left| f^{''}(x)(x - a)(x - b) \right|dx$$

$$\leq \frac{1}{2}\max_{a \leq x \leq b}|f^{''}(x)|\int_{a}^{b}(x - a)(b - x)dx = \frac{(b - a)^{3}}{12}\max_{a \leq x \leq b}|f^{''}(x)|$$

评注 当被积函数为抽象形式，且知道其（一、二阶）导数单侧或双侧有界时，可用微分中值定理或泰勒公式将函数展开，再对余项作估计得到不等式

例 50 设 f( )x 在 $\lbrack a,b\rbrack$ 上连续，且 $f(x) > 0$ ，试证： $\ln\left\lbrack \frac{1}{b - a}\int_{a}^{b}f(x)dx \right\rbrack \geq \frac{1}{b - a}\int_{a}^{b}\ln f(x)dx$

分析 记 $T = \frac{1}{b - a}\int_{a}^{b}f(x)dx$ ，则只需证 $\int_{a}^{b}\lbrack\ln f(x) - \ln T\rbrack dx \leq 0$

证明 方法1 因为 $\ln f(x) - \ln T = \ln\left\lceil 1 + \left( \frac{f(x)}{T} - 1 \right) \right\rceil \leq \frac{f(x)}{T} - 1$

所以

$$\int_{a}^{b}\lbrack\ln f(x) - \ln T\rbrack dx \leq \int_{a}^{b}\left\lbrack \frac{f(x)}{T} - 1 \right\rbrack dx = \frac{1}{T}\int_{a}^{b}f(x)dx - (b - a) = 0.$$

方法 2 令 $g(x) = \ln t$ ，因为 $g^{''}(x) = - \frac{1}{t^{2}} < 0$ ，所以 $g(x)$ 是上凸函数.

将区间 $\left| \lbrack a,b\rbrack n \right.\$ 等分，记分点为 $x_{k}\ ,f_{k} = f(x_{k})$ ，由凸函数的Jensen不等式，有

$$\ln\left\lbrack \frac{1}{n}\sum_{k = 1}^{n}f_{k} \right\rbrack \geq \frac{1}{n}\sum_{k = 1}^{n}\ln(f_{k}),$$

所以

$$\lim_{n \rightarrow \infty}\ln\left\lbrack \frac{1}{n}\sum_{k = 1}^{n}f_{k} \right\rbrack \geq \lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}\ln\left( f_{k} \right)$$

由定积分的定义得

$$\ln\left( \frac{1}{b - a}\int_{a}^{b}f(x)dx \right) \geq \frac{1}{b - a}\int_{a}^{b}\ln f(x)dx.$$

评注 （1）类似可证明：若 $g(x) \in C\lbrack a,b\rbrack$ ，且为上凸函数，f(x)在 $\lbrack a,b\rbrack.$ 上可积分，则有

$$g\left( \frac{1}{b - a}\int_{a}^{b}f(x)dx \right) \geq \frac{1}{b - a}\int_{a}^{b}g(f(x))dx.$$

若 $g(x)$ 下凸，则不等式反向.

（2）利用定积分的定义将定积分转化为离散和的极限来处理，对于某些问题会较为方便

例 51 设 f 是从 $\lbrack 0, + \infty)$ 到 $\lbrack 0, + \infty)$ 上的严格递增函数，且 $g = f^{- 1}$ ，试证： $\int_{0}^{a}f(x)dx +$ $\int_{0}^{b}g(x)dx \geq ab$ 对于所有正数a和b成 $\begin{matrix}
\underline{\dot{\nabla}\overrightarrow{L}}
\end{matrix}$ ，并确定等式成立的条件.

分析 由于 $ab = \int_{0}^{a}f(x)dx + \int_{0}^{a}\lbrack b - f(x)\rbrack$ dx，所以只需证明 $\int_{0}^{a}\lbrack b - f(x)\rbrack dx \leq \int_{0}^{b}g(y)dy$ ，这可通过定积分及反函数的定义来完成.

证明 不失一般性，假设 $f(a) \leq b$ ，有

$$ab = \int_{0}^{a}f(x)dx + \int_{0}^{a}\lbrack b - f(x)\rbrack dx,$$

又

$$\int_{0}^{a}\lbrack b - f(x)\rbrack dx = \lim_{n \rightarrow \infty}\frac{a}{n}\sum_{k = 1}^{n - 1}\left( b - f\left( \frac{(k + 1)a}{n} \right) \right).$$

当 $0 \leq k \leq n - 1$ 时， $\frac{a}{n} = \frac{(k + 1)a}{n} - \frac{ka}{n} = g \circ f\left( \frac{(k + 1)a}{n} \right) - g \circ f\left( \frac{ka}{n} \right)$ . 代入上面极限得

$$\int_{0}^{a}\lbrack b - f(x)\rbrack dx = \lim_{n \rightarrow \infty}\sum_{k = 0}^{n - 1}\left( b - f\left( \frac{(k + 1)a}{n} \right) \right) \cdot \left( g \circ f\left( \frac{(k + 1)a}{n} \right) - g \circ f\left( \frac{ka}{n} \right) \right).$$

整理上式，又 $f(0) = g(0) = 0$ 可得

$$\int_{0}^{a}\lbrack b - f(x)\rbrack dx = \lim_{n \rightarrow \infty}\sum_{k = 0}^{n - 1}g \circ f\left( \frac{ka}{n} \right)\left( f\left( \frac{(k + 1)a}{n} \right) - f\left( \frac{ka}{n} \right) \right) + ab - af(a).$$

由于 $g$ 是连续函数，则一定可积，上式右边等于 $\int_{0}^{f(a)}g(y)dy + a\lbrack b - f(a)\rbrack$

由于对 $y \in (f(a),b)$ 有 $g(y) \geq a$ ，便得 $a\lbrack b - f(a)\rbrack \leq \int_{f(a)}^{b}g(y)dy$

所以 $\int_{0}^{a}\lbrack b - f(x)\rbrack dx \leq \int_{0}^{f(a)}g(y)dy + \int_{f(a)}^{b}g(y)dy = \int_{0}^{b}g(y)dy.$

即

$$ab \leq \int_{0}^{a}f(x)dx + \int_{0}^{b}g(y)dy.$$

同时，不难看出等式成立的充要条件是 $f(a) = b$

评注 从几何上看， $\int_{0}^{a}f(x)dx + \int_{0}^{b}g(y)$ dy 是图中（如图 3.2所示）两曲边梯形的面积之和（阴影部分），该面积显然大于或等于边长分别为 $^{a,b}$ 的矩形的面积.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId72.jpg){width="4.597222222222222in" height="3.7222222222222223in"}

图 3.2

借助于二重积分的换序，可以得到以下较简略的证明：

不失一般性，假设 $g(b) \leq a$ （或 $f(a) \geq b\ )$ 则

$$\begin{aligned}
 & \int_{0}^{b}g(x)dx = \int_{0}^{b}g(y)dy = \int_{0}^{b}dy\int_{0}^{g(y)}dx = \int_{0}^{g(b)}dx\int_{f(x)}^{b}dy\quad\quad(\text{积分换序}) \\
 & \quad\quad = \int_{0}^{g(b)}\lbrack b - f(x)\rbrack dx \geq \int_{0}^{a}\lbrack b - f(x)\rbrack dx = ab - \int_{0}^{a}f(x)dx
\end{aligned}$$

例52 设C是在区间 $0 \leq x \leq 1$ 上的所有实值连续可微函数的集合，且 $f(0) = 0$ 和 $f(1) = 1$ . 求出最大实数u，对于C中的所有f满足u≤ $\int_{0}^{1}|f'(x) - f(x)|dx$

分析 由于 $f'(x) - f(x) = \lbrack f(x)e^{- x}\rbrack e^{x}$ ，所以只需对函数 $\lbrack f(x)\mathbf{e}^{- x}\rbrack\mathbf{e}^{x}$ 在区间\[0,1\]上的积分作估计.为了说明得到的估计值就是所给积分的最大下界，可构造函数说明不可能有更大的下界出现.

解 我们证明 $u = 1/e$ . 因为 $f'(x) - f(x) = \lbrack f(x)e^{- x}$ \]′ $e^{x}$ ，对于 $x \geq 0$ 有 $e^{x} \geq 1$ ，所以

$$\int_{0}^{1}\left| f'(x) - f(x) \right|dx = \int_{0}^{1}\left\lbrack f(x)e^{- x} \right\rbrack'e^{x}\left| dx \geq \int_{0}^{1}\left\lbrack f(x)e^{- x} \right\rbrack'dx = \left\lbrack f(x)e^{- x} \right\rbrack_{0}^{1} = \frac{1}{e}. \right.\ $$

为了看出 $\frac{1}{e}$ 是一个最大的下界，作函数

$$f_{a}(x) = \left\{ \begin{matrix}
(e^{a - 1}/a)x, & 0 \leq x < a \\
e^{x - 1}, & a \leq x \leq 1
\end{matrix}. \right.\ $$

令 $m = \mathsf{e}^{a - 1}/a$ ，则

$$\begin{matrix}
\int_{0}^{1}\left| f_{a}'(x) - f_{a}(x) \right|dx = \int_{0}^{a}|m - mx|dx + \int_{a}^{1}\left| e^{x - 1} - e^{x - 1} \right|dx \\
 = \int_{0}^{a}|m - mx|dx = m\left( a - \frac{a^{2}}{2} \right) = e^{a - 1}\left( 1 - \frac{a}{2} \right) \rightarrow \frac{1}{e}(a \rightarrow 0).
\end{matrix}$$

于是证明了没有超过 $\cdot \frac{1}{\mathbf{e}}$ 的数能够是一个下界.

例53 设函数 $f(x)$ 在闭区间\[ , \]a b 上是非负的连续函数，且严格单调增加，由积分中值定理知，对任意的正整数 n，存在唯一的 $x_{n} \in (a,b)$ ，使 $\lbrack f(x_{n})\rbrack^{n} = \frac{1}{b - a}\int_{a}^{b}\lbrack f(x)\rbrack^{n}dx$ . 试求极限 $\lim_{x \rightarrow \infty}x_{n}$ ，并证明你的结论.

分析 若设 $f(x) = x,\lbrack a,b\rbrack = \lbrack 0,1\rbrack$ ，不难计算出 $x_{n} = \frac{1}{\sqrt[n]{n + 1}}1(n\infty)$ ，因此可启发我们得出结论 $\lim_{n \rightarrow \infty}x_{n} = b$ . 这种以特殊例子猜测一般结论再进行严格证明的方法在不少讨论性题目中是有效的.

证明 由所给等式 $\lbrack f(x_{n})\rbrack^{n} = \frac{1}{b - a}\int_{a}^{b}\lbrack f(x)\rbrack^{n}dx$ 得

$$1 = \frac{1}{b - a}\int_{a}^{b}\left( \frac{f(t)}{f\left( x_{n} \right)} \right)^{n}dt \geq \frac{1}{b - a}\int_{\frac{x_{n} + b}{2}}^{b}\left( \frac{f(t)}{f\left( x_{n} \right)} \right)^{n}dt.$$

由于 $f(x)$ 是严格单调增加的，所以

$$1 \geq \frac{1}{b - a}\int_{\frac{x_{n} + b}{2}}^{b}\left( \frac{f(t)}{f\left( x_{n} \right)} \right)^{n}dt \geq \frac{b - x_{n}}{2(b - a)}\left\lbrack \frac{f\left( \frac{x_{n} + b}{2} \right)}{f\left( x_{n} \right)} \right\rbrack^{n}$$

从而

$$b - x_{n} \leq 2(b - a)\left\lbrack \frac{f\left( x_{n} \right)}{f\left( \frac{x_{n} + b}{2} \right)} \right\rbrack^{n}.$$

由于 $\frac{x_{n} + b}{2} > x_{n}$ 和f( )x 是严格单调增加，故 $\frac{f(x_{n})}{f\left( \frac{x_{n} + b}{2} \right)} < 1$ . 于是断言当 $n \rightarrow \infty$ 时， $b - x_{n} \rightarrow 0$

下面证明这个断言. 事实上，若不然，则存在 $\{ x_{n}\}$ 的一个列子 $\{ x_{n_{k}}\}$ 和正整数 $k_{0},$ ，使当 $k \geq k_{0}$ 时，$b - x_{n_{k}} > p > 0$ ，其中 $p$ 是常数. 这样就有

$$1 = \frac{1}{b - a}\int_{a}^{b}\left( \frac{f(t)}{f\left( x_{n_{k}} \right)} \right)^{n_{k}}dt \geq \frac{1}{b - a}\int_{b - \frac{p}{2}}^{b}\left( \frac{f(t)}{f\left( x_{n_{k}} \right)} \right)^{n_{k}}dt \geq \frac{p}{2(b - a)}\left\lbrack \frac{f\left( b - \frac{p}{2} \right)}{f\left( x_{n_{k}} \right)} \right\rbrack^{n_{k}}$$

$$\geq \frac{p}{2(b - a)}\left\lbrack \frac{f\left( b - \frac{p}{2} \right)}{f(b - p)} \right\rbrack^{n_{k}}(\text{因为}x_{n_{k}} < b - p).$$

由于 $f\left( b - \frac{p}{2} \right) > f(b - p)$ ，且此不等式在 k 充分大后与 k 无关（只需 $k \geq k_{0}\ )$ ），所以$\lbrack\frac{f\left( b - \frac{p}{2} \right)}{f(b - p)}\rbrack^{n_{k}}\infty(k\infty)$ . 从而得 $1 \geq \infty$ ，这是矛盾的，故断言成立，即 $\lim_{n \rightarrow \infty}x_{n} = b$

评注 （1）证明中对断言的论证是必要的. 因为 $\frac{f(x_{n})}{f\left( \frac{x_{n} + b}{2} \right)}$ 虽然小于1，但由于与n有关，所以当

$n \rightarrow \infty$ 时， $\left\lbrack \frac{f(x_{n})}{f\left( \frac{x_{n} + b}{2} \right)} \right\rbrack^{n}$ 未必趋于0. 例 $\mathbb{II\alpha}(1 - \frac{1}{n})^{n}\frac{1}{e}(n\infty)$

（2）参考本节例30读者可找到本例更简便的方法.

## 5.反常积分

反常积分又称广义积分，它是常义积分（黎曼积分）突破了积分区间有限和被积函数在积分区间上有界的情况. 由于反常积分是常义积分的极限，所以在计算积分时可使用定积分的常用方法，如换元积分、分部积分、牛顿-莱布尼茨公式等，以及定积分的各种性质. 该积分计算需作分部积分. 反常积分涉及的内容很多，这里只讨论其简单的计算与应用以及敛散性问题（比较判别法）.

例54 计算积分 $\int_{0}^{+ \infty}\frac{xe^{- x}}{(1 + e^{- x})^{2}}dx$

分析 该积分计算需作分部积分. 先作变量代换 $e^{x} = t$ 可使积分形式简洁些
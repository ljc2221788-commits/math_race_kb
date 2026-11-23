chars=11554 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 3 章 一元函数积分学 | part=9/12
解 设 $e^{x} = t,$ ，则 $x = \ln t$ $dx = \frac{dt}{t}$ . 当 $x = 0$ 时， $t = 1$ ；当 $x \rightarrow + \infty$ 时， $t \rightarrow + \infty$ . 于是

$$\begin{aligned}
\text{原式} & = \int_{0}^{+ \infty}\frac{xe^{x}}{(1 + e^{x})^{2}}dx = \int_{1}^{+ \infty}\frac{t\ln t}{(1 + t)^{2}} \cdot \frac{dt}{t} = \lim_{b \rightarrow + \infty}\int_{1}^{b}\frac{\ln t}{(1 + t)^{2}}dt \\
 & = - \lim_{b \rightarrow + \infty}\int_{1}^{b}\ln td\left( \frac{1}{1 + t} \right) = - \lim_{b \rightarrow + \infty}\left\lbrack \frac{\ln t}{1 + t}|_{1}^{b} - \int_{1}^{b}\frac{dt}{t(1 + t)} \right\rbrack \\
 & = \lim_{b \rightarrow + \infty}\int_{1}^{b}\left( \frac{1}{t} - \frac{1}{t + 1} \right)dt = \lim_{b \rightarrow + \infty}\left\lbrack \ln\frac{b}{1 + b} - \ln\frac{1}{2} \right\rbrack = \ln 2.
\end{aligned}$$

评注 为书写方便，在反常积分的计算中常常保留原积分限而略去极限符号.

例 55 设 $f(x^{2} - 1) = \ln\frac{x^{2}}{x^{2} - 2}$ , 且 $f\lbrack\varphi(x)\rbrack = \ln x$ ，求 $\int_{0}^{2}\frac{\varphi'(x)}{4 + \varphi^{2}(x)}dx$

分析 关键是求出 ( )x 的表达式，再看积分是否是反常积分.

解 因为 $f(x^{2} - 1) = \ln\frac{x^{2} - 1 + 1}{x^{2} - 1 - 1}$ ，所以 $f(x) = \ln\frac{x + 1}{x - 1}$

而 $f\lbrack\varphi(x)\rbrack = \ln\frac{\varphi(x) + 1}{\varphi(x) - 1} = \ln x,$ , 得 $\frac{\varphi(x) + 1}{\varphi(x - 1)} = x \Rightarrow \varphi(x) = \frac{x + 1}{x - 1}$

$x = 1$ 是被积函数的奇点，则

$$\begin{matrix}
\int_{0}^{2}\frac{\varphi'(x)}{4 + \varphi^{2}(x)}dx = \int_{0}^{1}\frac{1}{2^{2} + \varphi^{2}(x)}d\varphi(x) + \int_{1}^{2}\frac{1}{2^{2} + \varphi^{2}(x)}d\varphi(x) \\
 = \frac{1}{2}\arctan\left. \ \frac{\varphi(x)}{2} \right|_{0}^{1} + \frac{1}{2}\arctan\left. \ \frac{\varphi(x)}{2} \right|_{1}^{2} \\
 = \frac{1}{2}\left( - \frac{\pi}{2} + \arctan\frac{1}{2} \right) + \frac{1}{2}\left( \arctan\frac{3}{2} - \frac{\pi}{2} \right) \\
 = \frac{1}{2}(\arctan 8 - \pi).
\end{matrix}$$

评注 若不注意 $\varphi(x)$ 1在x= 的邻域内无界，将得出如下错误的结果：

$$\int_{0}^{2}\frac{\varphi'(x)}{2^{2} + \varphi^{2}(x)}dx = \frac{1}{2}\arctan\left. \ \frac{\varphi(x)}{2} \right|_{0}^{2} = \frac{1}{2}\left( \arctan\frac{3}{2} + \arctan\frac{1}{2} \right) = \frac{1}{2}\arctan 8$$

产生错误的原因在于将上述积分看作常义积分计算，而在常义积分的换元法中，要求变换函数$u = \varphi(x)$ 在积分区间\[0, 2\]上单调可微，显然这一条件不满足.

例56 求曲线 $y = \mathbf{e}^{- x}\sin x$ 与其渐近线在 $x \geq 0$ 部分所围图形的面积.

分析 先求曲线的渐近线，再用积分算面积.

解 因为 $\lim_{x \rightarrow + \infty}e^{- x}\sin x = 0$ ，所以 $y = 0$ 为其渐近线. 所求面积为 $\mathcal{A} = \int_{0}^{+ \infty}|e^{- x}\sin x|dx$

由于 $|e^{- x}\sin x| \leq e^{- x}$ ，而 $\int_{0}^{+ \infty}e^{- x}dx$ 收敛，所以 $\int_{0}^{+ \infty}|e^{- x}\sin x|dx$ 收敛，且有

$$\begin{matrix}
A = \sum_{n = 0}^{\infty}{\int_{n\pi}^{(n + 1)\pi}e^{- x}}|\sin x|dx = \sum_{n = 0}^{\infty}\left\lbrack \int_{2n\pi}^{(2n + 1)\pi}e^{- x}\sin xdx - \int_{(2n + 1)\pi}^{(2n + 2)\pi}e^{- x}\sin xdx \right\rbrack \\
 = \sum_{n = 0}^{\infty}\left\lbrack - \frac{\sin x + \cos x}{2}e^{- x}|_{2n\pi}^{(2n + 1)\pi} + \frac{\sin x + \cos x}{2}e^{- x}|_{(2n + 1)\pi}^{(2n + 2)\pi} \right\rbrack \\
 = \frac{1}{2}\sum_{n = 0}^{\infty}\lbrack e^{- 2n\pi} + 2e^{- (2n + 1)\pi} + e^{- (2n + 2)\pi}\rbrack = \frac{1}{2} \cdot \frac{1 + e^{- \pi}}{1 - e^{- \pi}}.
\end{matrix}$$

例57 计算积分 $\int_{0}^{+ \infty}\frac{dx}{x^{3}(e^{\frac{\pi}{x}} - 1)}$

分析 由于被积函数的原函数不在初等函数内，直接积分有困难，可将含指数函数的分式作泰勒展开，再作积分. 为了消除分母中的幂函数，可先作倒代换 $x = 1/u$

解

$$\begin{matrix}
I = - \int_{0}^{+ \infty}\frac{d\left( \frac{1}{x} \right)}{x\left( e^{\frac{\pi}{x}} - 1 \right)} = \int_{0}^{+ \infty}\frac{udu}{e^{\pi u} - 1} = \int_{0}^{+ \infty}\frac{ue^{- \pi u}}{1 - e^{- \pi u}}du = \int_{0}^{+ \infty}u\sum_{n = 0}^{+ \infty}e^{- (n + 1)\pi u}du \\
 = \sum_{n = 0}^{+ \infty}{\int_{0}^{+ \infty}u}e^{- (n + 1)\pi u}du = \sum_{n = 0}^{+ \infty}\frac{- 1}{(n + 1)\pi}\int_{0}^{+ \infty}u{de}^{- (n + 1)\pi u} \\
 = \sum_{n = 0}^{+ \infty}\frac{- 1}{(n + 1)^{2}\pi^{2}}e^{- (n + 1)\pi u}|_{0}^{+ \infty} = \frac{1}{\pi^{2}}\sum_{n = 0}^{+ \infty}\frac{1}{(n + 1)^{2}} = \frac{1}{6}.
\end{matrix}$$

评注 上面最后一个等式用到了结论： $\sum_{n = 1}^{+ \infty}\frac{1}{n^{2}} = \frac{\pi^{2}}{6}$ . 它可由 $f(x) = |x|$ 在 $\lbrack - \pi,\pi\rbrack$ 的傅里叶级数

$$|x| = \frac{\pi}{2} - \frac{4}{\pi}\sum_{n = 1}^{\infty}\frac{1}{(2n - 1)^{2}}\cos(2n - 1)x$$

取 $x = 0$ 经简单计算 ${\bar{\mathbf{\xi}}}_{\mathsf{NP}}$ 得到.

例58 讨论积分 $\int_{0}^{\frac{\pi}{2}}\frac{dx}{\sin^{p}x\cos^{q}x}(p > 0,q > 0)$ 的敛散性.

分析 这是无界函数的积分， $x = 0,x = \frac{\pi}{2}$ 都是被积函数的奇点，需要在积分区间中插入分点将积分化为两项，在分别讨论两个积分的敛散性.

解 $x = 0,x = \frac{\pi}{2}$ 都是被积函数的奇点，有

$$\int_{0}^{\frac{\pi}{2}}\frac{dx}{\sin^{p}x\cos^{q}x} = \int_{0}^{\frac{\pi}{4}}\frac{dx}{\sin^{p}x\cos^{q}x} + \int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\frac{dx}{\sin^{p}x\cos^{q}x}$$

因为 $\lim_{x \rightarrow 0^{+}}x^{p}\frac{1}{\sin^{p}x\cos^{q}x} = 1 \neq 0$ ，而 $\int_{0}^{\frac{\pi}{4}}\frac{dx}{x^{p}}$ 当 $0 < p < 1$ 收敛，当 $p \geq 1$ 时发散.

所以积分 $\int_{0}^{\frac{\pi}{4}}\frac{dx}{\sin^{p}x\cos^{q}x}$ 当 $0 < p < 1$ 时收敛，当 $p \geq 1$ 时发散.

又 $\lim_{x \rightarrow \frac{\pi}{2}^{-}}\left( \frac{\pi}{2} - x \right)^{q}\frac{1}{\sin^{p}x\cos^{q}x} = 1$ ，且 $\int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\frac{dx}{\left( \frac{\pi}{2} - x \right)^{q}}$ 当 $0 < q < 1$ 时收敛，当 $q \geq 1$ 时发散.

所以积分 $\int\frac{\frac{\pi}{2}}{\frac{\pi}{4}}\frac{dx}{\sin^{p}x\cos^{q}x}$ 当 $0 < q < 1$ 时收敛，当 $q \geq 1$ 时发散..

综上，当 $0 < p < 1$ $0 < q < 1$ 时原积分收敛，其他情况均发散

评注 （1）当积分不易计算时，需用其他方法确定敛散性. 这需要首先确定反常积分的类型，对无界函数的积分，要找出被积函数的所有奇点，在积分区间中插入奇点将积分拆项（使每项积分只有一个奇点），再逐项讨论其敛散性.

（2）比较判别法是确定反常积分敛散性的常用方法，常用的比较标准是无界函数与无穷区间的p---积分：

$\int_{a}^{b}\frac{1}{(x - a)^{p}}dx(b > a)$ 当且仅当 $p < 1$ 时收敛； $\int_{0}^{+ \infty}\frac{1}{x^{p}}dx(a > 0)$ 当且仅当 $p > 1$ 时收敛.

附：反常积分的比较审敛法：

比较准则I 设函数 $f(x)$ 、g( )x 在区间 $\lbrack a, + \infty)$ 上连续，并且 $0 \leq f(x) \leq g(x)\ (a \leq x < + \infty)$ ，则

（1）当 $\int_{a}^{+ \infty}g(x)dx$ 收敛时， $\int_{a}^{+ \infty}f(x)dx$ 收敛;

（2）当 $\int_{a}^{+ \infty}f(x)dx$ 发散时， $\int_{a}^{+ \infty}g(x)dx$ 发散;

比较准则II 设函数f( )x 、 $g(x) \in C\lbrack a, + \infty)$ , 且 $g(x) > 0$ $\lim_{x \rightarrow + \infty}\frac{f(x)}{g(x)} = \lambda$ （有限或 $\infty\ )\$ ），则

（1）当 $\lambda \neq 0$ 时， $\int_{a}^{+ \infty}f(x)dx$ 与 $\int_{a}^{+ \infty}g(x)dx$ 有相同的敛散性;

（2）当λ=0时，若 $\int_{a}^{+ \infty}g(x)dx$ 收敛，则 $\int_{a}^{+ \infty}f(x)dx$ 也收敛;

（3）当 $\lambda = \infty$ 时，若 $\int_{a}^{+ \infty}g(x)dx$ 发散，则 $\int_{a}^{+ \infty}f(x)dx$ 也发散.

例59 讨论积分 $\int_{0}^{+ \infty}\frac{\ln(1 + x)}{x^{n}}$ dx（n为正数）的敛散性.

分析 这是无穷区间的反常积分. 当 $n > 1$ 时， $x = 0$ 又是被积函数的奇点，所以需插入分点将积分拆分为两项，再分别讨论其敛散性.

解 因为 $\lim_{x \rightarrow 0^{+}}\frac{\ln(1 + x)}{x^{n}} = \lim_{x \rightarrow 0^{+}}\frac{1}{x^{n - 1}} = \left\{ \begin{matrix}
0, & n < 1 \\
1, & n = 1 \\
\infty, & n > 1
\end{matrix} \right.\$ ，所以仅当 $n > 1$ 时， $x = 0$ 是被积函数的奇点.

由于 $\int_{0}^{+ \infty}\frac{\ln(1 + x)}{x^{n}}dx = \int_{0}^{1}\frac{\ln(1 + x)}{x^{n}}dx + \int_{1}^{+ \infty}\frac{\ln(1 + x)}{x^{n}}dx$

对积分 $\int_{0}^{+ \infty}\frac{\ln(1 + x)}{x^{n}}dx$ ，因为 $\lim_{x \rightarrow 0^{+}}x^{n - 1}\frac{\ln(1 + x)}{x^{n}} = \lim_{x \rightarrow 0^{+}}\frac{\ln(1 + x)}{x} = 1 \neq 0$ ，所以当 $n - 1 < 1$ 即 $n < 2$ 时，积分收敛；

对积分 $\int_{1}^{+ \infty}\frac{\ln(1 + x)}{x^{n}}dx,\forall\alpha > 0$ ，有 $\lim_{x \rightarrow + \infty}x^{n - \alpha}\frac{\ln(1 + x)}{x^{n}} = \lim_{x \rightarrow + \infty}\frac{\ln(1 + x)}{x^{\alpha}} = 0$ . 而仅当 $n - \alpha > 1$ 时积分$\int_{1}^{+ \infty}\frac{1}{x^{n - \alpha}}dx$ 收敛，故当 $n > 1 + \alpha$ 时积分 $\int_{1}^{+ \infty}\frac{\ln(1 + x)}{x^{n}}$ dx 收敛. 由α的任意性知，当 $n > 1$ 时积分收敛.

综上所述，当且仅当 $_{1 < n < 2}$ 时原积分收敛.

例60 证明：若 $\int_{a}^{+ \infty}f(x)$ dx收敛，f( )x 为单调函数，则 $f(x) = o(1/x)$

分析 只需证明 $\lim_{x + \infty}xf(x) = 0$ . 由于 $\int_{a}^{+ \infty}f(x)$ dx收敛，根据柯西收敛准则及f( )x 的单调性就容易得到所需的证明.

证明 不妨设f( )x 单调减少. 先证当 $x \geq a$ 时， $f(x) \geq 0$ . 否则， $\exists c \geq a$ ，使 $f(c) < 0$ . 而 $x > c$ 时 $f(x) \leq f(c)$ ，从而

$$\int_{c}^{+ \infty}f(x)dx \leq \int_{c}^{+ \infty}f(c)dx = - \infty$$

得出 $\int_{c}^{+ \infty}f(x)dx$ 发散，这与 $\int_{a}^{+ \infty}f(x)$ dx收敛矛盾. 故f( )x 为非负的单调函数.

因为 $\int_{a}^{+ \infty}f(x)$ dx收敛，由柯西收敛原理知， $\forall\varepsilon > 0$ $\exists X > 1$ ，当 $x > X$ 时，恒有

$$\left| \int_{x/2}^{x}f(t)dt \right| < \frac{\varepsilon}{2}.$$

但是

$$\left| \int_{x/2}^{x}f(t)dt \right| = \int_{x/2}^{x}f(t)dt \geq f(x)\left( x - \frac{x}{2} \right) = \frac{x}{2}f(x)$$

所以，当 $x > X$ 时， $0 \leq xf(x) < \varepsilon$ ，即 $\lim_{x + \infty}xf(x) = 0$ 或 $f(x) = o(1/x)$

当f( )x 单调增加时，只需要考虑 $- f(x)$ ，同样可证得 $f(x) = o(1/x)$

评注 积分 $\int_{a}^{+ \infty}f(x)$ dx收敛的柯西准则：

$\int_{a}^{+ \infty}f(x)$ dx收敛 $\Leftrightarrow \forall\varepsilon > 0$ $\exists X > a$ ，当 $x_{1},x_{2} > X$ 时，有 $\left| \int_{x_{1}}^{x_{2}}f(t)dt \right| < \varepsilon$

例 61 设 $f(x) > 0$ ，在 $( - \infty, + \infty)$ 内连续，且对任意 t 有 $\int_{- \infty}^{+ \infty}e^{- |t - x|}\ f(x)dx \leq 1$ ，试证：对任意 $a$ 和 $b(a < b)$ ，有 $\int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + 1$

分析 因为 $\mathsf{e}^{- |t - x|}f(x) > 0$ ，所以 $\forall a,b(a < b)$ ，有 $\int_{a}^{b}e^{- |t - x|}\ f(x)dx \leq \int_{- \infty}^{+ \infty}e^{- |t - x|}\ f(x)dx \leq 1$ ，该式两边对t在\[a,b\]上积分可将 $e^{- |t - x|}$ 的积分算出来而得到关于 $\int_{a}^{b}f(x)dx$ 的不等式，再作变形.

证明 令 $F(t) = \int_{a}^{b}e^{- |t - x|}f(x)dx$ ，由已知条件易知 $F(t)$ 在 $( - \infty, + \infty)$ 连续，且 $F(t) \leq 1$ ，则$\int_{a}^{b}F(t)dx \leq b - a$ ，而

$$\begin{aligned}
\int_{a}^{b}F(t)dt & = \int_{a}^{b}f(x)dx\int_{a}^{b}e^{- |t - x|}dt = \int_{a}^{b}f(x)(2 - e^{a - x} - e^{x - b})dx \\
 & = 2\int_{a}^{b}f(x)dx - \int_{a}^{b}f(x)e^{a - x}dx - \int_{a}^{b}f(x)e^{x - b}dx \\
 & \int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + \frac{1}{2}\int_{a}^{b}f(x)e^{- |a - x|}dx + \frac{1}{2}\int_{a}^{b}f(x)e^{- |b - x|}dx \leq \frac{b - a}{2} + 1.
\end{aligned}$$

所以

例 62 设函数 f ( ) x 在 $( - \infty, + \infty)$ 上是导数连续的有界函数， $\left| f(x) - f'(x) \right| \leq 1$ ，求证： $\left| f(x) \right| \leq 1$

分析 已知不等式两边同乘 $e^{- x}$ 可得 $\lbrack\mathbf{e}^{- x}f(x)\rbrack'\rbrack \leq \mathbf{e}^{- x}$ 去掉绝对值在区间 $\lbrack t, + \infty)$ 上积分就可得到函数的估计.

证明 因为 $e^{- x}f'(x) - e^{- x}f(x) = \left\lbrack e^{- x}f'(x) \right\rbrack'$ ，在不等式 $\left| f(x) - f'(x) \right| \leq 1$ 两边同乘 $e^{- x}$ 可得$\lbrack\mathbf{e}^{- x}f(x)\rbrack'\rbrack \leq \mathbf{e}^{- x}$ ，即有

$$- e^{- x} \leq \left\lbrack e^{- x}f(x) \right\rbrack' \leq e^{- x}$$

把①式从t到+∞积分得

$$- \int_{t}^{+ \infty}e^{- x}dx \leq \int_{t}^{+ \infty}\left\lbrack e^{- x}f(x) \right\rbrack'dx \leq \int_{t}^{+ \infty}e^{- x}dx.$$

f 有界，则 $\lim_{x \rightarrow + \infty}e^{- x}f(x) = 0$ ，②式即为： $- e^{- t} \leq - e^{- t}f(t) \leq e^{- t}$ ，化简得 $\left| f(x) \right| \leq 1$

## 6.定积分的应用

这里主要讨论定积分在几何与物理上的应用.用定积分解决问题的基本方法是微元法，要根据问题的背景正确建立微元，再将微元在对应的区间上作累加（定积分）.计算中要合理建立坐标系并充分利用对称性、奇偶性、周期性等使计算简化

例63 求曲线 $\left| \ln x \right| + \left| \ln y \right| = 1$ 所围成平面图形的面积.

分析 将曲线方程化简（去掉绝对值），画草图，用定积分或二重积分计算面积

解 方法1 曲线方程去掉绝对值后为

$$\left\{ \begin{matrix}
xy = e,x \geq 1,y \geq 1 \\
y = ex,0 < x < 1,y \geq 1 \\
y = \frac{x}{e},x \geq 1,0 < y < 1 \\
xy = \frac{x}{e},0 < x < 1,0 < y < 1
\end{matrix} \right.\ $$

对应图形如图3.3所示. 所求面积为

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId77.jpg){width="5.416666666666667in" height="4.569444444444445in"}

$$A = \int_{\frac{1}{e}}^{1}\left( ex - \frac{1}{ex} \right)dx + \int_{1}^{e}\left( \frac{e}{x} - \frac{x}{e} \right)dx = e - \frac{1}{e}.$$

图 3.3

方法2 利用极坐标计算.

直线 $y = \frac{x}{e}$ 与 $y = \mathbf{e}x\left( \mathbf{\Phi}x > 0 \right)$ 的极坐标方程为 $\theta = \arctan\frac{1}{\mathit{\Omega}_{e}}$ $\theta = \arctan e$

曲线 $xy = \frac{1}{e}$ 与 $xy = \mathbf{e}(x > 0)$ 的极坐标方程为 $\rho^{2} = \frac{2}{\sin 2\theta},\rho^{2} = \frac{2e}{\sin 2\theta}$

所求面积为

$$A = \frac{1}{2}\int_{\arctan\frac{1}{e}}^{\arctan e}\left( \frac{2e}{\sin 2\theta} - \frac{2}{e\sin 2\theta} \right)d\theta = \left( e - \frac{1}{e} \right) \cdot \frac{1}{2}\ln\tan\theta|_{\arctan\frac{1}{e}}^{\arctan e} = e - \frac{1}{e}.$$
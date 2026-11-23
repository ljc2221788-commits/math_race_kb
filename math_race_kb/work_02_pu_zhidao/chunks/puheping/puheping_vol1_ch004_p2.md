chars=11666 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 3 章 一元函数积分学 | part=2/12
则 原式 $\begin{matrix}
\sum_{i = 1}^{\sqrt{x - 1} = t}2\int\arctan td\left( t - \arctan t \right) = 2\left( t - \arctan t \right)\arctan t - 2\}\frac{\left( t - \arctan t \right)}{1 + t^{2}}dt \\
 = 2\left( t - \arctan t \right)\arctan t - \ln(1 + t^{2}) + 2\{\arctan td\arctan t \\
 = 2t\arctan t - (\arctan t)^{2} - \ln(1 + t^{2}) + C \\
 = 2\sqrt{x - 1}\arctan\sqrt{x - 1} - (\arctan\sqrt{x - 1})^{2} - \ln x + C
\end{matrix}$

方法3 原 $\begin{aligned}
 & :\underline{xf}\ \overset{\sqrt{x - 1} = t}{=}2\int\frac{t^{2}\arctan t}{t^{2} + 1}dt = 2\int\arctan tdt - 2\int\frac{\arctan t}{t^{2} + 1}dt \\
 & = 2t\arctan t - 2\int\frac{t}{1 + t^{2}}dt - 2\int\arctan td\arctan t \\
 & = 2t\arctan t - \ln\left( 1 + t^{2} \right) + \left( \arctan t \right)^{2} + C \\
 & = 2\sqrt{x - 1}\arctan\sqrt{x - 1} - \left( \arctan\sqrt{x - 1} \right)^{2} - \ln x + C
\end{aligned}$

例 13 求 $\int\frac{e^{x}(1 + \sin x)}{1 + \cos x}dx.$

分析 指数函数与三角函数的乘积，需用分部积分.

解 方法1 原 $\begin{matrix}
\overrightarrow{\mathbf{x}} \equiv \int\frac{1 + \sin x}{1 + \cos x}de^{x} = e^{x} \cdot \frac{1 + \sin x}{1 + \cos x} - \int e^{x} \cdot \frac{1 + \cos x + \sin x}{\left( 1 + \cos x \right)^{2}}dx \\
 = e^{x} \cdot \frac{1 + \sin x}{1 + \cos x} - \int\frac{de^{x}}{1 + \cos x} - \int\frac{e^{x}\sin x}{\left( 1 + \cos x \right)^{2}}dx \\
 = e^{x} \cdot \frac{1 + \sin x}{1 + \cos x} - \frac{e^{x}}{1 + \cos x} + \int\frac{e^{x}\sin x}{\left( 1 + \cos x \right)^{2}}dx - \int\frac{e^{x}\sin x}{\left( 1 + \cos x \right)^{2}}dx \\
 = \frac{e^{x}\sin x}{1 + \cos x} + C.
\end{matrix}$ 方法2 原 $\overrightarrow{\mathbb{x}} = \int\frac{e^{x}\left( 1 + 2\sin\frac{x}{2}\cos\frac{x}{2} \right)}{2\cos^{2}\frac{x}{2}}dx = \int\left( e^{x}\frac{1}{2\cos^{2}\frac{x}{2}} + e^{x}\tan\frac{x}{2} \right)dx$

$$= \int\left\lbrack e^{x}d\left( \tan\frac{x}{2} \right) + \tan\frac{x}{2}de^{x} \right\rbrack = \int d\left( e^{x}\tan\frac{x}{2} \right) = e^{x}\tan\frac{x}{2} + C$$

评注 （1）凑微分的方式不同，分部积分的形式会有所差异. 若需多次使用分部积分法，每次应将同类函数凑到微分符号后.

（2）分部积分计算中，某些难以算出的部分可能在合并时被消掉.

例14 求积分 $I_{n} = \int\frac{dx}{\sin^{n}x}(n > 2)$ 的递推公式，并计算 $I_{5} = \int\frac{dx}{\sin^{5}x}$

分析 分子利用 $1 = \sin^{2}x + \cos^{2}x$ ，与分母作运算，再利用分部积分得到递推公式.

解 方法 1

$$\begin{matrix}
 = I_{n - 2} - \frac{\cos x}{(n - 1)\sin^{n - 1}x} - \frac{1}{n - 1}I_{n - 2} = - \frac{\cos x}{(n - 1)\sin^{n - 1}x} + \frac{n - 2}{n - 1}I_{n - 2} \\
I_{5} = \int\frac{dx}{\sin^{5}x} = - \frac{\cos x}{4\sin^{4}x} + \frac{3}{4}I_{3} = - \frac{\cos x}{4\sin^{4}x} + \frac{3}{4} \cdot \left( - \frac{\cos x}{2\sin^{2}x} + \frac{1}{2}I_{1} \right) \\
 = - \frac{\cos x}{4\sin^{4}x} - \frac{3\cos x}{8\sin^{2}x} + \frac{3}{8}\ln\left| \tan\frac{x}{2} \right| + C
\end{matrix}$$

方法 2

$$\begin{aligned}
I_{n} & = - \int\frac{d\cot x}{\sin^{n - 2}x} = - \frac{\cot x}{\sin^{n - 2}x} - (n - 2)\int\frac{\cot x\cos x}{\sin^{n - 1}x}dx \\
 & = - \frac{\cos x}{\sin^{n - 1}x} - (n - 2)\int\frac{1 - \sin^{2}x}{\sin^{n}x}dx = - \frac{\cos x}{\sin^{n - 1}x} - (n - 2)(I_{n} - I_{n - 2})
\end{aligned}$$

移项得 $I_{n} = - \frac{\cos x}{(n - 1)\sin^{n - 1}x} + \frac{n - 2}{n - 1}I_{n - 2}$

评注 （1）类似可求得 $I_{n} = \int\frac{dx}{\left( a\sin x + b\cos x \right)^{n}}(n > 2)$ 的递推公式. 因为

$a\sin x + b\cos x = \sqrt{a^{2} + b^{2}}\sin(x + \theta)$ ，式中 $\theta = \arctan\frac{b}{a}$

（2）若 $I_{n} = \int f(x,n)dx$ ，设法找到 $I_{n}$ 与 $I_{n - 1}$ 或 $I_{n - 2}$ 之间的关系，算出 $I_{1} \cdot \text{ I }_{0}$ ，就可求得 $I_{n}$ ；对$I_{n} = \int f^{n}(x)dx$ 的情形，常利用分解 $f^{n}(x) = f^{n - 1}(x)\left\lbrack 1 + g(x) \right\rbrack$ 或 $f^{n}(x) = f^{n - 2}(x)\left\lbrack 1 + g(x) \right\rbrack$ 作分部积分以获得递推公式. 例如：

$I_{n} = \int\tan^{n}xdx$ ，利用 $\tan^{n}x = \tan^{n - 2}x \cdot (\sec^{2}x - 1)$ 可得 $I_{n} = \frac{1}{n - 1}\tan^{n - 1}x - I_{n - 1}$ 2-

$J_{n} = \int\sin^{n}xdx$ ，利用 $\sin^{n}x = \sin^{n - 2}x \cdot (1 - \cos^{2}x)$ 及分部积分可得

$$J_{n} = J_{n - 2} - \frac{1}{n - 1}(\sin^{n - 1}x\cos x + J_{n})$$

例 15 设 $\int f(x)dx = F(x) + C,\ f(x)$ f x( )可微，且 的反函数 $f^{- 1}(x)$ 存在，求证

$$\int f^{- 1}(x)dx = xf^{- 1}(x) - F\lbrack f^{- 1}(x)\rbrack + C.$$

分析 由于已知f( )x 的原函数，所以只需作变量代换 $x = f(y)$ ，就可将被积函数转化为 $f(y)$ 的形式.

证明 令 $x = f(y)$ ，则 $y = f^{- 1}(x),\ dx = f'(y)dy$

$$\begin{aligned}
\int f^{- 1}(x)dx & = \int ydf(y) = yf(y) - \int f(y)dy \\
 & = yf(y) - F(y) + C = xf^{- 1}(x) - F\lbrack f^{- 1}(x)\rbrack + C.
\end{aligned}$$

评注 分部积分计算中应注意的几个问题：

（1）正确选择u v与 ′，原则上不将幂函数拿到微分符号后；

（2）在接连几次应用分部积分公式时，应注意前后几次所选的u 应为同类型函数；

（3）注意利用在接连几次应用分部积分后所产生的循环（如例7）；

（4）注意换元积分与分部积分的综合应用.

## 3.几种特殊类型函数的积分

例16 计算积分 $\int\frac{x^{4} + x + 1}{x^{3} + 1}dx$

分析 若有理函数的积分不能通过凑微分或换元法来化简的，一般的求解方法是：

（1）用多项式除法化被积函数为整式与真分式之和；

（2）将真分式的分母作因式分解（分解为一次与二次不可约因式的乘积），再化分式为部分分式之和；

（3）积分各项部分分式.

解 $\frac{x^{4} + x + 1}{x^{3} + 1} = x + \frac{1}{x^{3} + 1}$ ，由于 $x^{3} + 1 = (x + 1)(x^{2} - x + 1)$ ，设

$$\frac{1}{x^{3} + 1} = \frac{A}{x + 1} + \frac{Bx + C}{x^{2} - x + 1},$$

将右边通分合并，再比较两边分子可得 $A = \frac{1}{3},B = - \frac{1}{3},C = \frac{2}{3}$ . 于是

$$\begin{aligned}
\text{原式} & = \int xdx + \int\frac{dx}{x^{3} + 1} = \frac{1}{2}x^{2} + \frac{1}{3}\int\left\lbrack \frac{1}{x + 1} - \frac{x - 2}{x^{2} - x + 1} \right\rbrack dx \\
 & = \frac{1}{2}x^{2} + \frac{1}{3}\int\frac{1}{x + 1}dx - \frac{1}{6}\int\frac{2x - 1}{x^{2} - x + 1}dx + \frac{1}{2}\int\frac{d\left( x - \frac{1}{2} \right)}{\left( x - \frac{1}{2} \right)^{2} + \frac{3}{4}} \\
 & = \frac{1}{2}x^{2} + \frac{1}{6}\ln\frac{(x + 1)^{2}}{x^{2} - x + 1} + \frac{1}{\sqrt{3}}\arctan\frac{2x - 1}{\sqrt{3}} + C
\end{aligned}$$

评注 若被积函数为 $\frac{hx + e}{ax^{2} + bx + c}$ 型，则将其分拆为 $\frac{2ax + b}{ax^{2} + bx + c}\frac{1}{ax^{2} + bx + c}$ 的线性组合. 前一式用凑微分法，后一式将分母配方再积分.

例17 计算积分 $\int\frac{dx}{x^{8} + x^{4} + 1}$

分析 将分母作因式分解，拆分为部分分式积分.

解 因为

$$x^{8} + x^{4} + 1 = (x^{4} + 1)^{2} - x^{4} = (x^{4} + x^{2} + 1)(x^{4} - x^{2} + 1)$$

$$x^{4} + x^{2} + 1 = (x^{2} + 1)^{2} - x^{2} = (x^{2} + x + 1)(x^{2} - x + 1)$$

$$x^{4} - x^{2} + 1 = (x^{2} + 1)^{2} - 3x^{2} = (x^{2} + \sqrt{3}x + 1)(x^{2} - \sqrt{3}x + 1)$$

所以

$$\frac{1}{x^{8} + x^{4} + 1} = \frac{1}{2}\left( \frac{x^{2} + 1}{x^{4} + x^{2} + 1} - \frac{x^{2} - 1}{x^{4} - x^{2} + 1} \right)$$

$$= \frac{1}{4}\left( \frac{1}{x^{2} + x + 1} + \frac{1}{x^{2} - x + 1} \right) - \frac{1}{2}\left( \frac{- \frac{1}{\sqrt{3}}x - \frac{1}{2}}{x^{2} + \sqrt{3}x + 1} + \frac{\frac{1}{\sqrt{3}}x - \frac{1}{2}}{x^{2} - \sqrt{3}x + 1} \right)$$

$$\begin{matrix}
\int\frac{dx}{x^{8} + x^{4} + 1} = \frac{1}{4}\int\frac{dx}{x^{2} + x + 1} + \frac{1}{4}\int\frac{dx}{x^{2} - x + 1} + \frac{1}{4\sqrt{3}}\int\frac{2x + \sqrt{3}}{x^{2} + \sqrt{3}x + 1}dx - \frac{1}{4\sqrt{3}}\int\frac{2x - \sqrt{3}}{x^{2} - \sqrt{3}x + 1}dx \\
 = \frac{1}{2\sqrt{3}}\left\lbrack \arctan\left( \frac{2x + 1}{\sqrt{3}} \right) + \arctan\left( \frac{2x - 1}{\sqrt{3}} \right) \right\rbrack + \frac{1}{4\sqrt{3}}\left\lbrack \ln(x^{2} + \sqrt{3}x + 1) - \ln(x^{2} - \sqrt{3}x + 1) \right\rbrack + C \\
 = \frac{1}{2\sqrt{3}}\arctan\left( \frac{\sqrt{3}x}{1 - x^{2}} \right) + \frac{1}{4\sqrt{3}}\ln\frac{x^{2} + \sqrt{3}x + 1}{x^{2} - \sqrt{3}x + 1} + C.
\end{matrix}$$

例18 计算积分 $\int\frac{7\sin x + \cos x}{3\sin x + 4\cos x}dx$

分析 当被积函数是正余弦的线性齐次分式函数时，可将分子拆分为分母及其导数的常数倍，再分项积分.

解 因为 $7\sin x + \cos x = (3\sin x + 4\cos x) - (3\sin x + 4\cos x)'$

所以 原式 $= \int dx - \int\frac{d(3\sin x + 4\cos x)}{3\sin x + 4\cos x} = x - \ln|3\sin x + 4\cos x| + C$

评注 若被积函数形为 $\frac{a\sin x + b\cos x}{c\sin x + d\cos x}$ ，可令

$$a\sin x + b\cos x = A(c\sin x + d\cos x) + B(c\sin x + d\cos x)'$$

解出A，B作拆分.

例 19 $\int\frac{1 + \sin x}{1 + \sin x + \cos x}dx$

分析 可类似于上例的方法，将分子作拆分，再分项积分；也可作万能代换化为有理函数的积分；最简单的方法是作凑微分.

解 方法1 原 $\begin{aligned}
 & \widehat{\mathbf{x}} = \frac{{\bar{\mathbf{I}}}^{2}(1 + \sin x + \cos x) + \frac{1}{2}(\sin x - \cos x) + \frac{1}{2}}{1 + \sin x + \cos x} \\
 & = \frac{1}{2}\int dx - \frac{1}{2}\int\frac{\cos x - \sin x}{1 + \sin x + \cos x}dx + \frac{1}{2}\int\frac{1}{1 + \sin x + \cos x}dx \\
 & = \frac{1}{2}x - \frac{1}{2}\int\frac{d(1 + \sin x + \cos x)}{1 + \sin x + \cos x} + \frac{1}{2}\int\frac{1}{2\sin\frac{x}{2}\cos\frac{x}{2} + 2\cos^{2}\frac{x}{2}} \\
 & = \frac{1}{2}x - \frac{1}{2}\ln|1 + \sin x + \cos x| + \frac{1}{2}\int\frac{1}{\tan\frac{x}{2} + 1}d\tan\frac{x}{2} \\
 & = \frac{1}{2}x - \frac{1}{2}\ln|1 + \sin x + \cos x| + \frac{1}{2}\ln\left| \tan\frac{x}{2} + \right| + C
\end{aligned}$

方法2 令 $u = \tan\frac{x}{2}$ ，则 $x = 2\arctan u,dx = \frac{2}{1 + u^{2}}du,\sin x = \frac{2u}{1 + u^{2}},\cos x = \frac{1 - u^{2}}{1 + u^{2}}.$

$$\text{原式} = \int\frac{1 + \frac{2u}{1 + u^{2}}}{1 + \frac{2u}{1 + u^{2}} + \frac{1 - u^{2}}{1 + u^{2}}}\frac{2}{1 + u^{2}}du = \int\frac{u + 1}{1 + u^{2}}du$$

$$= \arctan u + \frac{1}{2}\ln(1 + u^{2}) + C = \frac{x}{2} + \ln\left| \sec\frac{x}{2} \right| + C.$$

方法 3

$$\begin{aligned}
\text{原式} & = \int\frac{\left( \sin\frac{x}{2} + \cos\frac{x}{2} \right)^{2}}{2\sin\frac{x}{2}\cos\frac{x}{2} + 2\cos^{2}\frac{x}{2}}dx = \frac{1}{2}\int\frac{\left( 1 + \tan\frac{x}{2} \right)^{2}}{1 + \tan\frac{x}{2}}dx \\
 & = \frac{1}{2}\int\left( 1 + \tan\frac{x}{2} \right)dx = \frac{x}{2} + \ln\left| \sec\frac{x}{2} \right| + C.
\end{aligned}$$

评注 三角函数有理式的积分 $\int R(\sin x,\cos x)dx$ ，通过"万能替换" $u = \tan\frac{x}{2}$ 可化为有理函数积分.令 $\cdot u = \tan\frac{x}{2}$ ，则 $\sin x = \frac{2u}{1 + u^{2}},\cos x = \frac{1 - u^{2}}{1 + u^{2}},dx = \frac{2}{1 + u^{2}}du,$

$$\int R(\sin x,\cos x)dx = \int R\left( \frac{2u}{1 + u^{2}},\frac{1 - u^{2}}{1 + u^{2}} \right)\frac{2}{1 + u^{2}}du.$$

这种方法一定可行，但未必简单.

例20 计算积分 $\int\frac{\sin 10x}{\sin x}dx$

分析 若能将分母中的sinx消掉，积分就容易计算了. 为此，需将分子作增项，再利用和差化积公式.解 将分子增项，再利用和差化积公式，有

所以

$$\begin{aligned}
 & \sin 10x = (\sin 10x - \sin 8x) + (\sin 8x - \sin 6x) + (\sin 6x - \sin 4x) + (\sin 4x - \sin 2x) + \sin 2x \\
 & \quad\quad = 2\sin x(\cos 9x + \cos 7x + \cos 5x + \cos 3x + \cos x) \\
\text{所以} & \quad\quad\text{原式} = 2\int(\cos 9x + \cos 7x + \cos 5x + \cos 3x + \cos x)dx \\
 & \quad\quad\quad\quad = 2\left( \frac{1}{9}\sin 9x + \frac{1}{7}\sin 7x + \frac{1}{5}\sin 5x + \frac{1}{3}\sin 3x + \sin x \right) + C. \\
\text{注} & \text{一般有:}\frac{\sin 2nx}{\sin x} = 2\sum_{k = 1}^{n}\cos(2k - 1)x,\frac{\sin(2n + 1)x}{\sin x} = 1 + \sum_{k = 1}^{n}\cos 2kx.
\end{aligned}$$

例 21 设 $f(x) = \lim_{n \rightarrow \infty}\sqrt[n]{1 + x^{n} + \left( \frac{x^{2}}{2} \right)^{n}}\ (x > 0).$ , 求 $\int f(x)dx$

分析 计算极限求出 $f(x)$ 的表达式，再作积分.

解 由极限运算的夹逼法则易得

$$\lim_{n \rightarrow \infty}\sqrt[n]{a^{n} + b^{n} + c^{n}} = \max\left\{ a,b,c \right\}\quad(a,b,c > 0)$$

所以

$$f(x) = \max_{(0, + \infty)}\left\{ 1,x,\frac{x^{2}}{2} \right\} = \left\{ \begin{matrix}
1, & 0 < x \leq 1 \\
x, & 1 < x \leq 2 \\
\frac{x^{2}}{2}, & x > 2
\end{matrix} \right.\ $$

当 $x > 0$ 时 $f(x)$ 连续，存在原函数. 记 $F(x) = \int f(x)dx$ ，则有

$$F(x) = \left\{ \begin{matrix}
x + C_{1}, & 0 < x \leq 1 \\
\frac{1}{2}x^{2} + C_{2}, & 1 < x \leq 2 \\
\frac{x^{3}}{6} + C_{3}, & x > 2
\end{matrix} \right.\ $$

由于 F( ) x 连续，有 $\lim_{x \rightarrow 1^{-}}F(x) = \lim_{x \rightarrow 1^{+}}F(x)$ $\lim_{x \rightarrow 2^{-}}F(x) = \lim_{x \rightarrow 2^{+}}F(x)$ ，得 $C_{2} = C_{1} + \frac{1}{2},C_{3} = C_{2} + \frac{2}{3}$

记 $C_{1}$ 为C，则有

$$F(x) = \left\{ \begin{matrix}
x + C, & 0 < x \leq 1 \\
\frac{1}{2}(x^{2} + 1) + C, & 1 < x \leq 2 \\
\frac{1}{6}(x^{3} + 7) + C, & x > 2
\end{matrix} \right.\ $$

评注 若f( )x 为分段函数，求 $\int f(x)dx$ 的常用方法为：

（1）分段积分法：分段积分得到各区间段的不定积分，由原函数的连续性确定各区间段积分常数的关系，最后保留一个积分常数.

（2）定积分法： $\int f(x)dx = \int_{a}^{x}f(t)dt + C$ ，求定积分时要在积分区间中插入f( )x 的分段点（见下例）.

（3）若分段点 $x_{0}$ 是f( )x 的第一类的间断点，则在包含 $x_{0}$ 的区间上f( )x 不存在原函数. 其理由如下：设F( )x 是f( )x 的一个原函数，由于F( )x 在 $x_{0}$ 点可导，则有

$$\lim_{x \rightarrow x_{0}^{-}}f(x) = \lim_{x \rightarrow x_{0}^{-}}F'(x) = F_{-}'\left( x_{0} \right) = F'\left( x_{0} \right) = f\left( x_{0} \right)$$
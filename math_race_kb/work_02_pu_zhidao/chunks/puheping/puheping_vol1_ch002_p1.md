chars=11482 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第1章 函数、极限、连续 | part=1/8
<!-- src_book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | volume=vol1 | chapter=# 第1章 函数、极限、连续 -->
# 第1章 函数、极限、连续

知识结构

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId14.jpg){width="6.0in" height="3.3295286526684165in"}

## 1.1 函数

微积分的主要任务是研究函数的性态及变化规律. 确定函数表达式是研究函数最基本的工作，它可涉及各种初等运算，也可涉及极限、导数、积分、级数等多种非初等运算；函数的单调性与有界性常借助于导数来作研究；确定函数表达式一般性的方法属于微分方程的范畴；这些内容我们将在以后的不同章节中作讨论，这里以初等方法为主介绍一些有关函数表达式及简单性质的问题. 这些问题虽然较为初等、简单，但它们是构成复杂或综合问题的基础.

例 1 设 \$f ( x ) = \\{ { \\begin{array} { l } { \\mathrm { e } \^ { x } , \\ x \< 1 } \\\\ { x , \\ x \\geqslant 1 } \\end{array} } , \\ \\varphi ( x ) = \\{ { x + 2 , \\ x \< 0 } \\atop { x \^ { 2 } - 1 , \\ x \\geqslant 0 } ,\$ ，求 $f\lbrack\varphi(x)\rbrack$

分析 引入中间变量 $u = \varphi(x)$ ，由外层函数定义域的各区间段，通过中间变量去得到自变量x的对应范围，进而确定出中间变量的具体表达式以得到复合函数.

解 记 $u = \varphi(x)$ ， 则 $f\lbrack\varphi(x)\rbrack = f(u) = \left\{ \begin{matrix}
\mathbf{e}^{u}, & u < 1 \\
u, & u \geq 1
\end{matrix} \right.\$

当 $u < 1$ 时：

当 $x < 0$ 时， $u = x + 2 < 1, \Rightarrow x < - 1,f\lbrack\varphi(x)\rbrack = e^{x + 2}$

当 $x \geq 0$ 时， $u = x^{2} - 1 < 1, \Rightarrow 0 \leq x < \sqrt{2},f\lbrack\varphi(x)\rbrack = e^{x^{2} - 1}$

当 $u \geq 1$ 时：

当 $x < 0$ 时， $u = x + 2 \geq 1, \Rightarrow - 1 \leq x < 0,f\lbrack\varphi(x)\rbrack = x + 2$

当 $x \geq 0$ 时， $u = x^{2} - 1 \geq 1, \Rightarrow x \geq \sqrt{2},f\lbrack\varphi(x)\rbrack = x^{2} - 1$

综上所述，得

$$f\lbrack\varphi(x)\rbrack = \left\{ \begin{matrix}
e^{x + 2}, & x < - 1 \\
x + 2, & - 1 \leq x < 0 \\
e^{x^{2} - 1}, & 0 \leq x < \sqrt{2} \\
x^{2} - 1, & x \geq \sqrt{2}
\end{matrix} \right.\ $$

评注 求分段函数的复合函数的关键是要确定外层函数的自变量在不同段的代入目标，引入中间变量作讨论是比较清晰的方法.

例 2 $f(x) = \lim_{n \rightarrow \infty}\sqrt[n]{1 + x^{n} + \left( \frac{x^{2}}{2} \right)^{n}(x > 0)}$ , ( ) .f x求 的显式表达式

分析 只需算出极限即可.

解 由极限运算的夹逼法则可得

$$\lim_{n \rightarrow \infty}\sqrt[n]{a^{n} + b^{n} + c^{n}} = \max\left\{ a,b,c \right\}\quad(a,b,c > 0)$$

所以

$$f(x) = \max_{(0, + \infty)}\left\{ 1,x,\frac{x^{2}}{2} \right\} = \left\{ \begin{matrix}
1, & 0 < x \leq 1 \\
x, & 1 < x \leq 2 \\
\frac{x^{2}}{2}, & x > 2
\end{matrix} \right.\ $$

评注 分段函数是微积分学中常涉及的非初等函数类，这类函数的形式除了明显的分段表示外，较常见的还有：绝对值函数、取整函数、最大（小）值函数，以及由极限形式给出的函数. 在研究这类函数的极限以及连续性、可导性、积分性质时，要特别注意分段点的特殊性.

例 3 设 $F(x)$ 0 1x=除 与 两点外，对全体实数都有定义并且满足等式 $F(x) + F\left( \frac{x - 1}{x} \right) = 1 + x,$ 求函数 $F(x)$

分析 对所给等式（方程）作变量代换，得到F( )x 的相关方程组，解代数方程组即可得到 $F(x)$ 的表达式.

解 设已知等式为①，将①式中的x换为 $\frac{x - 1}{x}$ 得

$$F\left( \frac{x - 1}{x} \right) + F\left( - \frac{1}{x - 1} \right) = \frac{2x - 1}{x}$$

将②式 x中 换成 $- \frac{1}{x - 1}$ 得

$$F\left( - \frac{1}{x - 1} \right) + F(x) = \frac{x - 2}{x - 1}$$

①+③-②得

所以

$$\begin{matrix}
2F(x) = 1 + x + \frac{x - 2}{x - 1} - \frac{2x - 1}{x} \\
F(x) = \frac{x^{3} - x^{2} - 1}{2x(x - 1)}
\end{matrix}$$

评注 若待定函数及其复合形式包含在一个代数方程中，通常可作变量代换得到关联方程，再解方程组求出待定的函数.

例4 设连续函数f x( )满足方程 $f(x) - \frac{1}{2}f\left( \frac{x}{2} \right) = x^{2}$ ，求f x( )的表达式.

分析 已知方程给出了函数的递推关系式，逐次代入最后求极限就可得到f x( )的表达式.

解 由已知条件有

$$\begin{matrix}
f(x) = \frac{1}{2}f\left( \frac{x}{2} \right) + x^{2} \\
f\left( \frac{x}{2} \right) = \frac{1}{2}f\left( \frac{x}{2^{2}} \right) + \left( \frac{x}{2} \right)^{2} \\
 \vdots \\
f\left( \frac{x}{2^{n}} \right) = \frac{1}{2}f\left( \frac{x}{2^{n + 1}} \right) + \left( \frac{x}{2^{n}} \right)^{2}
\end{matrix}$$

将上面等式从后往前依次代入得

$$\begin{aligned}
f(x) & = \frac{1}{2^{n + 1}}f\left( \frac{x}{2^{n + 1}} \right) + \frac{1}{2^{n}}\left( \frac{x}{2^{n}} \right)^{2} + \frac{1}{2^{n - 1}}\left( \frac{x}{2^{n - 1}} \right)^{2} + \ldots + \frac{1}{2}\left( \frac{x}{2} \right)^{2} + x^{2} \\
 & = \frac{1}{2^{n + 1}}f\left( \frac{x}{2^{n + 1}} \right) + x^{2}\sum_{k = 0}^{n}\frac{1}{2^{3k}}
\end{aligned}$$

取 $n \rightarrow \infty$ ，由f 的连续性及 $f(0) = 0$ 可得

$$f(x) = x^{2}\frac{1}{1 - \frac{1}{8}} = \frac{8}{7}x^{2}$$

评注 本例与例3是同类型问题，但作变量代换得不到能有效解出 $f(x)$ 的关联方程. 将递推关系式视为方程组（无穷个），求解时（依次代入）需用到处理无穷的方法------极限.

例 5 设 $f(x) = (x^{6} + 2x^{5} - 10x^{4} - 12x^{3} + 18x^{2} + 30x - 210)^{2014}$ ，求 $f\left( \frac{\sqrt{45} - 1}{2} \right)$

分析 直接计算函数值很困难，若令 $t = \frac{\sqrt{45} - 1}{2}$ ，则有 $t^{2} + t = 11$ ，只需将f( )t 的表达式拼凑成以 $t^{2} + t$ 为变量的形式即可.

解 记 $t = \frac{\sqrt{45} - 1}{2}$ ，则 $(2t + 1)^{2} = 45$ ，从而知 $t^{2} + t = 11$ ，于是

$$\begin{matrix}
t^{6} + 2t^{5} - 10t^{4} - 12t^{3} + 18t^{2} + 30t - 210 \\
 = (t^{6} + t^{5}) + (t^{5} + t^{4}) - (11t^{4} + 11t^{3}) - (t^{3} + t^{2}) + (19t^{2} + 19t) + 11t - 210 \\
 = (t^{2} + t)(t^{4} + t^{3} - 11t^{2} - t + 19) + 11t - 210 \\
 = 11\lbrack(t^{2} + t)t^{2} - 11t^{2} - t + 19\rbrack + 11t - 210 \\
 = 11(19 - t) + 11t - 210 = 11 \times 19 - 210 \\
 = - 1
\end{matrix}$$

从而

$$f\left( \frac{\sqrt{45 - 1}}{2} \right) = f(t) = \left( t^{6} + 2t^{5} - 10t^{4} - 12t^{3} + 18t^{2} + 30t - 210 \right)^{2014} = ( - 1)^{2014} = 1$$

评注 该题的本质是求函数g，使得 $f(x) = g(x^{2} + x)$ ，从而所求函数值为g(11).

例6 已知定义在\[0,4\]上的函数 $f(x) = 3^{x}$ ，试先延拓至\[ 4,0\]- 使之成为偶函数，然后再把已延拓到\[ 4,4\]- 上的函数，延拓至整个实数轴上，使函数成为以8为周期的函数.

分析 由偶函数的定义 $f( - x) = f(x)$ , 容易得到f( )x 在\[ 4,0\]- 上的表达式；若f( )x 以8为周期，由于对任意实数x，都存在整数k，使 $8k - 4 \leq x \leq 8k + 4$ ，则有- $- 4 \leq x - 8k \leq 4$ ，利用周期性，就容易得到f( )x 的表达式了.

解 当 $x \in \lbrack - 4,0\rbrack$ 时， $- x \in \lbrack 0,4\rbrack$ ，若f( )x 在\[ 4,0\]- 上进行延拓后成为偶函数，则

$$f( - x) = f(x),(x \in \lbrack - 4,4\rbrack)$$

故 $x \in \lbrack - 4,0\rbrack$ 时，有

$$f(x) = f( - x) = 3^{- x}$$

因此有

$$f(x) = \left\{ \begin{matrix}
3^{x}, & x \in \lbrack 0,4\rbrack \\
3^{- x}, & x \in \lbrack - 4,0\rbrack
\end{matrix} \right.\ $$

如果再将f x( )延拓至整个实数轴上，使之成为以8为周期的函数，那么，对于任何实数x，都唯一地存在整数k，使

$$8k - 4 \leq x \leq 8k + 4$$

当 $8k - 4 \leq x \leq 8k$ 时，有 $- 4 \leq x - 8k \leq 0$ ，此时

$$f(x) = f(x - 8k) = 3^{- (x - 8k)} = 3^{8k - x}$$

当8k $\leq x \leq 8k + 4$ 时，有 $0 \leq x - 8k \leq 4$ ，此时

$$f(x) = f(x - 8k) = 3^{x - 8k}.$$

因此得

$$f(x) = \left\{ \begin{matrix}
3^{- x + 8k}, & 8k - 4 \leq x \leq 8k \\
3^{x - 8k}, & 8k \leq x \leq 8k + 4
\end{matrix} \right.\ $$

例7 设函数 $y = f(x)( - \infty < x < + \infty)$ 的图形关于点 $A(a,y_{1})$ 和点 $B(b,y_{2})(a < b)$ 对称，试讨论函数f( )x 的周期性.

分析 由函数图形的对称性可知 $f(a + x) + f(a - x) = 2y_{1},f(b + x) + f(b - x) = 2y_{2}$ ，只需讨论是否存在常数 $T \neq 0$ ，使得 $\forall x \in \mathbf{R}$ 有 $f(x) = f(x + T)$

解 由于函数 $y = f(x)$ 的图形关于点 $A(a,y_{1})$ 和点 $B(b,y_{2})$ 对称，则

$$f(a + x) + f(a - x) = 2y_{1},\quad f(b + x) + f(b - x) = 2y_{2},$$

于是

$$\begin{aligned}
f(x) & = f\lbrack a + (x - a)\rbrack = 2y_{1} - f\lbrack a - (x - a)\rbrack \\
 & = 2y_{1} - f(2a - x) = 2y_{1} - f\lbrack b + (2a - x - b)\rbrack \\
 & = 2y_{1} - 2y_{2} + f\lbrack b - (2a - x - b)\rbrack = 2(y_{1} - y_{2}) + f\lbrack x + 2(b - a)\rbrack
\end{aligned}$$

由此可知，当 $y_{1} = y_{2}$ 时，f (x)是周期函数，其周期为 $2(b - a)$

当 $y_{1} \neq y_{2}$ 时，记 $f(x) = px + q + \varphi(x)$ ，式中 $p,q$ 为常数，由①得

$$\begin{aligned}
2(y_{2} - y_{1}) & = f\lbrack x + 2(b - a)\rbrack - f(x) \\
 & = p \cdot \lbrack x + 2(b - a)\rbrack + q + \varphi\lbrack x + 2(b - a)\rbrack - \lbrack px + q + \varphi(x)\rbrack \\
 & = 2(b - a)p + \varphi\lbrack x + 2(b - a)\rbrack - \varphi(x)
\end{aligned}$$

取 $p = \frac{y_{2} - y_{1}}{b - a}$ ，则有 $\varphi\left\lbrack x + 2(b - a) \right\rbrack - \varphi(x) = 0$ ，即φ( ) x 是以 $2(b - a)$ 为周期的函数. 此时f(x)是一个线性函数与周期函数之和.

习题 1.1

1.  设 \$g ( x ) = \\{ { 2 - x , x \\leqslant 0 } \\atop { x + 2 , x \> 0 } , \\ f ( x ) = \\{ { x \^ { 2 } , x \< 0 } \\atop { - x , x \\geqslant 0 } ,\$ 求 $g(f(x))$

2.  ( )f x已知 满足等式 $2f(x) + x^{2}f\left( \frac{1}{x} \right) = \frac{x^{2} + 2x}{x + 1}$ , ( )f x求 的表达式.

3.  设 $f(x) = \lim_{n \rightarrow \infty}n\lbrack\left( 1 + \frac{x}{n})^{n} - \mathbf{e}^{x} \right\rbrack;$ , 求 的显式表达式f x( ) .

4.  设函数F(x)是奇函数， $f(x) = F(x)\left( \frac{1}{a^{x} - 1} + \frac{1}{2} \right)$ ，其中 $\because a > 0,a \neq 1$ . 证明：f (x)是偶函数.

5.  设对一切实数x，有 $f\left( \frac{1}{2} + x \right) = \frac{1}{2} + \sqrt{f(x) - f^{2}(x)}$ ，证明f( )x 是周期函数.

6.  函数 f ( ) x 在 $( - \infty, + \infty)$ 上满足等式 $f(3 - x) = f(3 + x),f(8 - x) = f(8 + x)$ ，且 $f(0) = 0$ ，试问：方程 $f(x) = 0$ 在区间\[0,2014\]上至少有多少个根.

7.  设 $y = f(x)$ 在 $( - \infty, + \infty)$ 上满足 $f(x + T) = kf(x)$ （其中T和k是正常数），证明f( )x 可表示为$f(x) = a^{x}\varphi(x)$ ，式中 $a > 0,\varphi(x)$ 是以T为周期的周期函数.

8.  若对任意 x, y，有 $f(x) - f(y) \leq (x - y)^{2}$ ，求证对任意正整数n，任意 $a,b,$ ，有

$$\mid f(b) - f(a) \mid \leq \frac{1}{n}(b - a)^{2}$$

## 1.2 极限

微积分是建立在极限理论的基础上的. 极限反映了变量的局部性态与变化趋势，是实现无穷运算的唯一方法. 极限理论主要包括其存在性、相关性质与极限的计算等方面的内容. 工科数学尤以极限的计算为主，下面将求极限的常用方法一一归类介绍.

## 1.初等变形法

用初等运算、变量代换、恒等变形等方法将极限式化简，再由极限的四则运算、复合运算法则求出极限，是极限运算最基本的方法. 因为极限四则运算法则的条件是：有限项，各项极限均存在，分母的极限不为零，所以化简的过程就是使极限式满足运算条件的过程.

例 1 设 $x_{n} = \frac{1}{n^{3}} + \frac{1 + 2}{n^{3}} + \cdots + \frac{1 + 2 + \cdots + n}{n^{3}}$ , 求 $\lim_{n \rightarrow \infty}x_{n}$

分析 随着n的增加， $x_{n}$ 表现为无穷项的和. 为求极限，需将 $x_{n}$ 作初等运算或恒等变形化为有限项和的形式，再用极限的运算法则计算极限.

解 由于 $\begin{matrix}
x_{n} = \frac{1}{2n^{3}}\lbrack 1 \cdot 2 + 2 \cdot 3 + \cdots + n(n + 1)\rbrack \\
\quad = \frac{1}{2n^{3}}\lbrack(1^{2} + 1) + (2^{2} + 2) + \cdots + (n^{2} + n)\rbrack \\
\quad = \frac{1}{2n^{3}}\lbrack(1 + 2 + \cdots n) + (1^{2} + 2^{2} + \cdots + n^{2})\rbrack \\
\quad = \frac{1}{2n^{3}}\left\lbrack \frac{n(n + 1)}{2} + \frac{n(n + 1)(2n + 1)}{6} \right\rbrack = \frac{n(n + 1)(n + 2)}{6n^{3}}
\end{matrix}$

所以 $\lim_{n \rightarrow \infty}x_{n} = \frac{1}{6}.$

评注 求无穷和的极限有很多方法，其基本方法之一就是通过初等运算、数列求和公式或恒等变形等方法化为有限运算形式（又称"缩项"），再计算极限.

例 2 求 $\lim_{n \rightarrow \infty}\frac{1}{n}\left\lbrack \cos\frac{\pi}{4n} + \cos\frac{3\pi}{4n} + \cdots + \cos\frac{(2n - 1)\pi}{4n} \right\rbrack.$

分析 利用三角函数的积化和差公式先"分拆"，再"缩项".

$$\begin{matrix}
x_{n} = \frac{1}{n}\sum_{k = 1}^{n}\cos\frac{(2k - 1)\pi}{4n} = \frac{1}{n \cdot 2\sin\frac{\pi}{4n}}\sum_{k = 1}^{n}2\sin\frac{\pi}{4n}\cos\frac{(2k - 1)\pi}{4n} \\
 = \frac{1}{n \cdot 2\sin\frac{\pi}{4n}}\sum_{k = 1}^{n}\left\lbrack \sin\frac{k\pi}{2n} - \sin\frac{(k - 1)\pi}{2n} \right\rbrack = \frac{1}{n \cdot 2\sin\frac{\pi}{4n}}\left( \sin\frac{\pi}{2} - \sin 0 \right),
\end{matrix}$$

所以 $\lim_{n \rightarrow \infty}x_{n} = \frac{2}{\pi}.$

评注 这里应用了三角公式： $2\cos\alpha\sin\beta = \sin(\alpha + \beta) - \sin(\alpha - \beta)$ . 其目的是将乘积转化为两项之差（分拆），从而在求和中达到缩项的效果. 常见的情况还有：

$$\begin{matrix}
\frac{1}{(n + a)(n + b)} = \frac{1}{b - a}\left( \frac{1}{n + a} - \frac{1}{n + b} \right) \\
\frac{1}{n(n + 1)\cdots(n + l)} = \frac{1}{l}\left\lbrack \frac{1}{n(n + 1)\cdots(n + l - 1)} - \frac{1}{(n + 1)(n + 2)\cdots(n + l)} \right\rbrack.
\end{matrix}$$

例 3 计算 $\lim_{x \rightarrow 0}\frac{\sqrt{\cos x} - \sqrt[3]{\cos x}}{\sin^{2}x}$

分析 这是 $\frac{0}{0}$ 型极限. 应将分子有理化，进而约去分母中的零因子再求极限. 由于分子的有理化因式较繁，所以作变量代换效果更佳.

解 令 $\sqrt[6]{\cos x} = u,$ 则 $\sin^{2}x = 1 - u^{12}$

$$\begin{aligned}
\text{原式} & = \lim_{u \rightarrow 1}\frac{u^{3} - u^{2}}{1 - u^{12}} = - \lim_{u \rightarrow 1}\frac{u - 1}{u^{12} - 1} = - \lim_{u \rightarrow 1}\frac{u - 1}{(u - 1)(u^{11} + u^{10} + \cdots u + 1)} \\
 & = - \lim_{u \rightarrow 1}\frac{1}{u^{11} + u^{10} + \cdots + u + 1} = - \frac{1}{12}
\end{aligned}$$

评注 对 $\frac{0}{0}$ 型的无理分式，分子、分母有理化是消去分母中零因子的有效方法. 当有理化因式较复杂时，作变量代换是比较好的有理化方法.

例4 计算 $\lim_{x \rightarrow 1}\frac{(1 - x)(1 - x^{\overline{3}})\cdots(1 - x^{\overline{n}})}{(1 - x)^{n - 1}}$

分析 由于极限式为 $\lim_{x \rightarrow 1}\left( \frac{1 - x^{\frac{1}{3}}}{1 - x}.\frac{1 - x^{\frac{1}{4}}}{1 - x}...\frac{1 - x^{\frac{1}{n}}}{1 - x} \right)$ ，只需算出各因子 $\frac{1 - x^{\frac{1}{i}}}{1 - x}(i = 3,\cdots,n)$ 的极限.

解 令 $\underline{\frac{1}{i}} = t$ ，则 $\frac{1 - x^{i}}{1 - x} = \frac{1 - t}{1 - t^{i}} = \frac{1}{1 + t + \cdots + t^{i - 1}},\quad\lim_{x \rightarrow 1}\frac{1 - x^{i}}{1 - x} = \lim_{t \rightarrow 1}\frac{1}{1 + t + \cdots + t^{i - 1}} = \frac{1}{i}$
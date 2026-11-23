chars=11686 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 2 章 一元函数微分学 | part=3/10
$$\begin{aligned}
P(1) & = u(1)v^{(n)}(1) + nu'(1)v^{(n - 1)}(1) + \ldots + u^{(n)}(1)v(1) \\
 & = 0 + 0 + \ldots + 0 + ( - 1)^{n}n!m^{n} = ( - 1)^{n}n!m^{n}
\end{aligned}$$

评注 求两个函数乘积的n阶导数时，若其中一个函数的各阶导数中仅有少数几项不为零，而其余各项均为零（如次数不高的多项式），则选用莱布尼茨公式计算较为简便.

例 18 设 \$y = x \$ ，求 $y^{(n)}(0)$

分析 逐次求导难以找到n阶导数的规律. 由于 $y' = \frac{1}{1 + x^{2}}$ ，即 $(1 + x^{2})y' = 1$ ，故想到用莱布尼茨公式.解 方法1 因为 $y' = \frac{1}{1 + x^{2}}$ ，所以 $(1 + x^{2})y' = 1$

上式两端对x求n阶导数，并利用莱布尼茨公式，得

$$\sum_{k = 0}^{n}C_{n}^{k}\left( 1 + x^{2} \right)^{(k)}\left( y' \right)^{(n - k)} = \left( 1 + x^{2} \right) \cdot y^{(n + 1)} + 2nxy^{(n)} + n(n - 1)y^{(n - 1)} = 0$$

在上式中令 $x = 0$ 得

$$y^{(n + 1)}(0) = - n(n - 1)y^{(n - 1)}(0).$$

由此递推公式再加上 $y'(0) = 1,y^{''}(0) = 0$ 可得：

$$y^{(n)}(0)\left\{ \begin{matrix}
0, & n\text{为偶数} \\
( - 1)^{\frac{n - 1}{2}}(n - 1)!, & n\text{为奇数}
\end{matrix} \right.\ $$

方法2 因为 $y' = \frac{1}{1 + x^{2}} = \sum_{n = 0}^{\infty}( - 1)^{n}x^{2n},\ (|x| < 1)$

所以

$$y = \sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2n + 1}x^{2n + 1},(|x| < 1).$$

又知 $y(x)$ 在点 $x = 0$ 处的麦克劳林展开式为

$$y(x) = \sum_{n = 0}^{\infty}\frac{y^{(n)}(0)}{n!}x^{n}$$

比较系数可得

$$y^{(n)}(0) = \left\{ \begin{matrix}
0, & n\text{为偶数} \\
( - 1)^{\frac{n - 1}{2}}(n - 1)!, & n\text{为奇数}
\end{matrix}. \right.\ $$

方法 3 $y' = \frac{1}{1 + x^{2}} = \frac{1}{1 + \tan^{2}y} = \cos^{2}y$

利用复合函数求法则

$$\begin{aligned}
y^{''} & = - 2\cos y\sin y \cdot y' = - \sin(2y)\cos^{2}y = \cos^{2}y\sin 2\left( y + \frac{\pi}{2} \right) \\
y^{'''} & = \left\lbrack - 2\cos y\sin y\sin 2\left( y + \frac{\pi}{2} \right) + 2\cos^{2}y\cos 2\left( y + \frac{\pi}{2} \right) \right\rbrack \cdot y' \\
 & = 2\cos^{3}y\cos\left\lbrack y + 2\left( y + \frac{\pi}{2} \right) \right\rbrack = 2\cos^{3}y\sin 3\left( y + \frac{\pi}{2} \right) \\
y^{(4)} & = 6\cos^{4}y\cos\left\lbrack y + 3\left( y + \frac{\pi}{2} \right) \right\rbrack = 3!\cos^{4}y\sin 4\left( y + \frac{\pi}{2} \right) \\
y^{(n)} & = (n - 1)!\cos^{n}y\sin n\left( y + \frac{\pi}{2} \right)
\end{aligned}$$

由此归纳出

下面用归纳法证明以上结论：

当 $n = 1$ 时结论成立；

如果 $n = k$ 时结论成立，

则当 $n = k + 1$ 时

$$\begin{aligned}
y^{(k + 1)} & = (y^{(k)})' = (k - 1)!\left\lbrack - k\cos^{k - 1}y\sin y\sin k\left( y + \frac{\pi}{2} \right) + k\cos^{k}y\cos k\left( y + \frac{\pi}{2} \right) \right\rbrack y' \\
 & = k!\cos^{k + 1}y\cos\left\lbrack y + k\left( y + \frac{\pi}{2} \right) \right\rbrack = k!\cos^{k + 1}y\sin\left\lbrack (k + 1)\left( y + \frac{\pi}{2} \right) \right\rbrack
\end{aligned}$$

由于 $y(0) = \arctan 0 = 0,\cos 0 = 1$ ，因此 $y^{(n)}(0) = (n - 1)!\sin\frac{n\pi}{2}$

评注 当一个函数在指定点的泰勒展开式比较容易得到时，选用其泰勒级数计算n阶导数是最为简便的. 上面的方法3虽然比较麻烦，但它为我们提供了更为一般的结论和方法.

例 19 令 p x( ) 是一个次数小于 2014 的非零多项式，它与 $x^{3} - x$ 没有非常数的公共因子. 令

$\frac{d^{2014}}{dx^{2014}}\left( \frac{p(x)}{x^{3} - x} \right) = \frac{f(x)}{g(x)}$ ，其中f( )x 和 $g(x)$ 是多项式. 求f( )x 的最小可能次数

分析 该题的本质是计算分式 $\frac{p(x)}{x^{3} - x}$ 的高阶导数. 为此，需用多项式的带余除法将分式化为多项式与真分式的和. 为求出真分式的高阶导数，需将分母作因式分解（一次因式），再将分式拆分为部分分式

解 由带余除法可得

$$\frac{p(x)}{x^{3} - x} = q(x) + \frac{r(x)}{x^{3} - x}$$

其中 $q(x)$ 和 r x( ) 是多项式， r x( ) 的次数小于 3， q x( ) 的次数小于 2014 - 3 = 2011. 因此

$$\frac{d^{2014}}{dx^{2014}}\left( \frac{p(x)}{x^{3} - x} \right) = \frac{d^{2014}}{dx^{2014}}\left( \frac{r(x)}{x^{3} - x} \right),$$

将分式 $\frac{r(x)}{x^{3} - x}$ 作拆分，设

$$\frac{r(x)}{x^{3} - x} = \frac{A}{x - 1} + \frac{B}{x} + \frac{C}{x + 1}$$

因为 $p(x)$ 与 $x^{3} - x$ 没有非常数的公共因子，所以 $r(x)$ 与 $x^{3} - x$ 也没有非常数的公共因子，所以$ABC \neq 0$ . 这样

$$\begin{aligned}
\frac{d^{2014}}{dx^{2014}}\left( \frac{r(x)}{x^{3} - x} \right) & = 2014!\left( \frac{A}{(x - 1)^{2015}} + \frac{B}{x^{2015}} + \frac{C}{(x + 1)^{2015}} \right) \\
 & = 2014!\frac{Ax^{2015}(x + 1)^{2015} + B(x - 1)^{2015}(x + 1)^{2015} + C(x - 1)^{2015}x^{2015}}{(x^{3} - x)^{2015}}
\end{aligned}$$

由于 $ABC \neq 0$ ，因此上式右端的分子与分母显然无公共因子. 把分子展开后得到表达式

$$(A + B + C)x^{4030} + 2015(A - C)x^{4029} + 2015(1007A - B + 1007C)x^{4028} + \ldots$$

若 $A = C = 1,B = - 2$ ，则它的次数可以低至4028. 更低的次数蕴涵着

$$A + B + C = 0,A - C = 0,1007A - B + 1007C = 0$$

由于该方程组只有零解，即 $A = B = C = 0$ ，这与 $ABC \neq 0$ 矛盾，所以f( )x 的最小可能次数是4028.

评注 （1）题解中用到了n阶导数公式： $\left( \frac{1}{x - a} \right)^{(n)} = \frac{( - 1)^{n}n!}{(x - a)^{n + 1}}$

（2）求有理函数高阶导数的一般方法为：如果有理函数是假分式，则用多项式除法将分式化为多项式与真分式的和，再将真分式拆分为分母为一次形式的部分分式（可能是复系数），并用（1）中的公式求高阶导数.

## 习题 2.1

1.  设 f ( ) x 可导， $F(x) = f(x)(1 + \left| \sin x \right|)$ ，若 F( ) x 在 x = 0 处也可导，求 f (0) .

2.  设函数f( )x 在x=0处可导，且对所有xy ≠1的实数x,y，都有 $f(x) + f(y) + f\left( \frac{x + y}{1 - xy} \right)$ ，求证f ( ) x 在 $( - \infty, + \infty)$ 内处处可导，并求f( )x 的表达式.

3.  设f I： →R 是任一函数， $x_{0} \in I$ ，证明 f( )x 在 $x_{0}$ 处可导的充要条件是：存在一个函数$\varphi:\ I\mathbf{R}$ ，使

（1） $f(x) - f(x_{0}) = \varphi(x)(x - x_{0}),\forall x \in I$ ；（2）φ在 $x_{0}$ 处连续，且 $f'(x_{0}) = \varphi(x_{0})$

4.设曲线y f x= ( )在原点与y x=sin 相切，试求极限 $\lim_{n \rightarrow \infty}n^{\frac{1}{2}}\sqrt{f\left( \frac{2}{n} \right)}$

5.  设 $f(x) = \lim_{n \rightarrow \infty}\frac{x^{2}e^{n(x - 1)} + ax + b}{1 + e^{n(x - 1)}}$ ，讨论f (x)的连续性与可导性；确定a、b的值使f (x)可导并求f′(x).

6.  确定a b 的值，使函数

$$f(x) = \left\{ \begin{matrix}
\frac{1}{x}(1 - \cos ax),x < 0 \\
0,x = 0 \\
\frac{1}{x}\ln(b + x^{2}),x > 0
\end{matrix} \right.\ $$

在( , )-∞ +∞ 内处处可导，并求它的导函数.

7.  设 $f(x) = a_{1}\sin x + a_{2}\sin 2x + \cdots + a_{n}\sin nx(a_{i} \in \mathbf{R},i = 1,2,\cdots,n)$ ，且 $\left| f(x) \right| \leq \left| \sin x \right|$

证明： $\left| a_{1} + 2a_{2} + \cdots + na_{n} \right| \leq 1$

8.  设 f( )x 可导， $F(x) = \left\{ \begin{matrix}
    f\left( x^{2}\sin\frac{1}{x} \right),\ x \neq 0 \\
    f(0),\ x = 0
    \end{matrix} \right.\$ ，求 $F'(x)$

9.  设 $n \in \mathbf{N}_{+}$ ，试讨论函数 $f(x) = \left\{ \begin{matrix}
    x^{n}\sin\frac{1}{x},\ x \neq 0 \\
    0,\ x = 0
    \end{matrix} \right.\$ 在x=0处的连续性与可导性以及f′( )x 在x=0处的连续性.

10. 设 $f(x) = \left\{ \begin{matrix}
    \frac{g(x) - e^{- x}}{x},\ x \neq 0 \\
    0,\ x = 0
    \end{matrix} \right.\$ ，其中g( )x 有二阶连续导数，且g(0) 1= ， $g'(0) = 1$ . 求 $f'(x)$ 并讨论f′( )x 在( , )-∞ +∞ 上的连续性.

11. 设函数 $\varphi:( - \infty,x_{0}\rbrack\mathbf{R}$ 是二阶可导函数，选择a , b , c，使f( )x 在R上二阶可导.

$$f(x) = \left\{ \begin{matrix}
\varphi(x), & x \leq 0 \\
a(x - x_{0})^{2} + b(x - x_{0}) + c, & x = 0
\end{matrix} \right.\ .$$

12. 设 y y x= ( ) 是由方程组 $\begin{matrix}
    \int x = 3t^{2} + 2t + 3 \\
    \left. \ e^{y}\sin t - y + 1 = 0 \right.\ 
    \end{matrix}$ 所确定的隐函数，求 $\left. \ \frac{d^{2}y}{dx^{2}} \right|_{t = 0}$

13. 设函数y = y(x)由参数方程 $\left\{ \begin{matrix}
    x = 2t + |t| \\
    y = t^{2} + 2t|t|
    \end{matrix} \right.\$ 所确定，求 $\frac{dy}{dx}$ .

14. 求心脏线 $r = a(1 + \cos\theta)$ 在 $\theta = \frac{\pi}{3}$ 处的切线方程和法线方程.

15. 由方程 $x^{y} = y^{x} + \cos(x^{3})$ 确定了隐函数，试确定 $A(x,y)$ 满足 $dy = A(x,y)dx$ （其中 $x > 0,y > 0\ )$

16. 设f( )x 任意阶可导，且 $f'(x) = \mathbf{e}^{- f(x)},f(0) = 1$ ，求 $f^{(n)}(0)$

17. 设 $f(x) = \min\{\sin x,\cos x\}( - \infty < x < + \infty)$ ，求 $f^{(n)}(x)$

18. 求 n 阶导数 $(x^{n - 1}\ln x)^{(n)}(n \geq 1)$

19. 设 $f(x) = \arctan\frac{1 - x}{1 + x}$ ，求 $f^{(n)}(0)$

## 2.2 微分中值定理与导数的应用

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId45.jpg){width="6.0in" height="5.028824365704287in"}

## 1.微分中值定理

微分中值定理包括罗尔（Rolle）定理、拉格朗日（Lagrange）中值定理、柯西（Cauchy）中值定理和泰勒（Taylor）中值定理. 它们的共性是：函数满足一定条件时，在给定的开区间内至少存在一点（中值），使得函数在该点的导数具有某种性质

微分中值定理揭示了函数与其导函数之间的关系，是利用导数的局部性去研究函数在区间上整体性的主要工具. 一般来说，用导数来研究函数都常常需要借助中值定理，因此我们常说微分中值定理是导数应用的桥梁.

中值定理的常见应用有：证明定理、判定零点、证明等式与不等式，计算极限、判定极值，近似计算等.

（1）罗尔（Rolle）定理

条件： $f(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ；结论： $\ d_{1}\xi \in (a,b)$ ，使得 $f'(\xi) = 0$

（2）拉格朗日（Lagrange）定理

条件： $f(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ；结论： $\exists\xi \in (a,b)$ ，使得 $f(b) - f(a) = f'(\xi)(b - a)$

推论 设 $f(x) \in D(I)$ ，则 $f'(x) \equiv 0 \Leftrightarrow f(x) = c$ （常数）.

## （3）柯西（Cauchy）定理

条件： $f(x),g(x) \in C\lbrack a,b\rbrack \cap D(a,b),g(x) \neq 0$ ；结论： $\exists\xi \in (a,b)$ ，使 $\frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(\xi)}{g'(\xi)}$

## （4）泰勒（Taylor）公式

10（Peano 余项）设f在 $x_{0}$ 处n阶可导，则 $f(x) = \sum_{k = 0}^{n}\frac{f^{(k)}(x_{0})}{k!}(x - x_{0})^{k} + o((x - x_{0})^{n})$ ；

$2^{0}$ （Lagrange 余项）设f在区间I上n+1 阶可导， $x_{0} \in I$ ，则 $\forall x \in I$ 在x与 $x_{0}$ 之间至少存在一点 $\xi$ 使得

$$f(x) = f\left( x_{0} \right) + f'\left( x_{0} \right)\left( x - x_{0} \right) + \frac{f^{''}\left( x_{0} \right)}{2!}\left( x - x_{0} \right)^{2} + \ldots + \frac{f^{(n)}\left( x_{0} \right)}{n!}\left( x - x_{0} \right)^{n} + R_{n}(x)$$

其中 $R_{n}(x) = \frac{f^{(n + 1)}(\xi)}{(n + 1)!}(x - x_{0})^{n + 1}$ （ξ介于 $x_{0}$ 与x之间）.

带Peano余项的泰勒公式适用于研究函数的局部性态，如极限、极值等情况；带Lagrange余项的泰勒公式适用于函数的整体性态，如等式、不等式或近似计算等.

例 1 设函数 $f(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ，其中 $a\  > \ 0$ ，且 $f(a) = 0$ . 证明： $\exists\xi \in (a,b)$ ，使得$f(\xi) = \frac{b - \xi}{a}f'(\xi)$

分析 作恒等变形，利用凑微分法（积分）构造辅助函数（原函数）. 其具体过程为：

将等式 $f(\xi) = \frac{b - \xi}{a}f'(\xi)$ 中的 换为x，并变形得 $\frac{f'(x)}{f(x)} - \frac{a}{b - x} = 0$ ，积分得

ln $f(x) - \ln(b - x)^{- a} = \ln C$ ，化简为 $(b - x)^{a}f(x) = C$ ，得辅助函数 $F(x) = (b - x)^{a}f(x)$

证明 设 $F(x) = (b - x)^{a}f(x),x \in (a,b)$

由题意知 $F(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ，又 $F(b) = 0 = F(a)$ ，由罗尔定理知： $\exists\xi \in (a,b)$ ，使得$F'(\xi) = 0$ ，即

$$(b - \xi)^{a}f'(\xi) - a(b - \xi)^{a - 1}f(\xi) = 0,f(\xi) = \frac{b - \xi}{a}f'(\xi).$$

评注 用罗尔定理证明等式的常用方法：

将欲证等式写成等号一端只有零，再构造辅助函数. 其步骤为：

（1）将 $f(\xi) = 0$ 改写为 $f(x) = 0$ ；

（2）依据f( )x 构造辅助函数F( )x . 常用方法是：

$1^{0}$ 直接观察利用导数的运算法则凑微分，比如：

$$f(x) = P'(x)Q(x) + P(x)Q'(x),\text{则}F(x) = P(x)Q(x);$$

$f(x) = P'(x) + P(x)Q'(x)$ ，则 $F(x) = P(x)e^{Q(x)}$ ；

$f(x) = P'(x)Q(x) - P(x)Q'(x)$ ，则 $F(x) = \frac{P(x)}{Q(x)}$ ；

$2^{0}$ 利用定积分 $F(x) = \int_{0}^{x}f(x)dx$ 得到辅助函数 $F(x);$

$3^{0}$ 解微分方程得到辅助函数F(x).

（3）验证辅助函F(x)在给定的区间上满足罗尔定理的条件，便可推出待证结论

例 2 设 $f(x)\overleftarrow{tE}\lbrack 0,1\rbrack$ 上二阶可导， $f(0) = f(1),f'(1) = 1$ ，求证： $\exists\xi \in (0,1)$ 使 $f^{''}(\xi) = 2$

分析 由 $f^{''}(x) - 2 = 0 \Rightarrow f'(x) - 2x = C_{1}$ . 由 $f'(1) = 1 \Rightarrow C_{1} = - 1$

所以 $f'(x) - 2x + 1 = 0,f(x) - x^{2} + x = C_{2}$ ，得辅助函数 $F(x) = f(x) - x^{2} + x$

证明 方法1 令 $F(x) = f(x) - x^{2} + x,x \in \lbrack 0,1\rbrack$ ，则 $F(x) \in C\lbrack 0,1\rbrack D(0,1),F(0) = F(1)$ 由罗尔定理知 $\exists\eta \in (0,1)$ ，使 $F'(\eta) = 0$

又 $F'(x) = f'(x) - 2x + 1\ ,\ F'(x) \in C\lbrack 0,1\rbrack \cap D(0,1)\ ,\ F'(1) = f'(1) - 1 = 0 = F'(\eta)$ 由罗尔定理知 $\exists\xi \in (\eta,1) \subset (0,1)$ ，使 $F^{''}(\xi) = 0$ . 因为 $F^{''}(x) = f^{''}(x) - 2$ ，所以 $f^{''}(\xi) = 2$ 方法 2 令 $F(x) = f(x) - x^{2},x \in \lbrack 0,1\rbrack$ . 则 $F(x) \in C\lbrack 0,1\rbrack \cap D(0,1)$

由拉格朗日定理知∃ $\eta \in (0,1)$ ，使

$$F'(\eta) = F'(\eta)(1 - 0) = F(1) - F(0) = - 1.$$

又 $F'(x) = f'(x) - 2x$ ， F x C D ′( ) \[0,1\] (0,1) ∈ ∩ ， $F'(1) = f'(1) - 2 = - 1 = F'(\eta)$ ，由罗尔定理知$\exists\xi \in (\eta,1) \subset (0,1)$ ，使 $F^{''}(\xi) = 0$ ，因为 $F^{''}(x) = f^{''}(x) - 2$ ，所以 $f^{''}(\xi) = 2$

方法 3 令 $F(x) = xf'(x) - x^{2} - f(x)$ ，在区间\[0,1\]上用一次罗尔定理即可得证.

辅助函数的来源：由 $f^{''}(x) = 2 \Rightarrow xf^{''}(x) - 2x = 0$ ，两边积分得 $xf'(x) - f(x) - x^{2} = C$

方法4 将f (x)在x =1展开为一阶泰勒公式

$$\begin{matrix}
f(x) = f(1) + f'(1)(x - 1) + \frac{1}{2}f^{''}(\xi_{1})(x - 1)^{2},\xi_{1} \in (x,1) \\
f(0) = f(1) - f'(1) + \frac{1}{2}f^{''}(\xi),\xi \in (0,1).
\end{matrix}$$

将 $f(0) = f(1),f'(1) = 1$ 代入得 $f^{''}(\xi) = 2$

评注 （1）辅助函数不唯一，选取的形式不同，证明的难易程度也不一样.

（2）若证等式中含 $f^{''}(\xi)$ ，需用两次中值定理，可理解为对 $f'(x)$ 的相关式子用一次中值定理；对含有高阶导数项的等式用泰勒公式会更简便.

例 3 设 $f(x) \in C\lbrack 0,1\rbrack \cap D(0,1)$ ，且 $f(1) = k\int_{0}^{\frac{1}{k}}xe^{1 - x}f(x)dx(k > 1)$ ，证明： $\exists\xi \in (0,1)$ ，使 $f'(\xi) =$ $\left( 1 - \frac{1}{\xi} \right)f(\xi)$

分析 $f'(\xi) = \left( 1 - \frac{1}{\xi} \right)f(\xi)\overset{\xi = x}{\Leftrightarrow}xf'(x) + f(x) = xf(x) \Leftrightarrow \frac{(xf(x))'}{xf(x)} = 1 \Leftrightarrow \ln(xf(x)) = x + c_{1} \Leftrightarrow xe^{- x}f(x) = c.$ 取辅助函数 $F(x) = xe^{- x}f(x)$

证明 令 $F(x) = xe^{- x}f(x)$ ，则
chars=11655 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=10/11
$$- \sum_{n = 0}^{\infty}2x^{n}\cos(n + 1)\alpha = \frac{- 2\cos\alpha + 2x}{1 - 2x\cos\alpha + x^{2}} = f'(x),(|x| < 1)$$

从而

$$f(x) = - \sum_{n = 1}^{\infty}\frac{2\cos n\alpha}{n}x^{n},(|x| < 1)$$

方法2 利用欧拉公式 $\cos\alpha = \frac{1}{2}(e^{i\alpha} + e^{- i\alpha})$ ，有

$$\begin{matrix}
f'(x) = \frac{- 2\cos\alpha + 2x}{1 - 2x\cos\alpha + x^{2}} = \frac{2x - \left( e^{i\alpha} + e^{- i\alpha} \right)}{1 - \left( e^{i\alpha} + e^{- i\alpha} \right)x + x^{2}} = \frac{(x - e^{i\alpha}) + (x - e^{- i\alpha})}{(x - e^{i\alpha})(x - e^{- i\alpha})} \\
 = \frac{1}{x - e^{i\alpha}} + \frac{1}{x - e^{- i\alpha}} = - e^{- i\alpha}\frac{1}{1 - xe^{- i\alpha}} - e^{i\alpha}\frac{1}{1 - xe^{i\alpha}} \\
 = - e^{- i\alpha}\sum_{n = 0}^{\infty}e^{- in\alpha}x^{n} - e^{i\alpha}\sum_{n = 0}^{\infty}e^{in\alpha}x^{n}(|x| < 1) \\
 = - \sum_{n = 0}^{\infty}\lbrack e^{- i(n + 1)\alpha} + e^{i(n + 1)\alpha}\rbrack x^{n} = - \sum_{n = 0}^{\infty}2x^{n}\cos(n + 1)\alpha
\end{matrix}$$

评注（1）在方法 1 中，刚开始时，并不知道 $f'(x)$ 是否可展开为幂级数，我们先形式上设出级数，并用待定系数法求得 $a_{n}$ ，只有证明了 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 收敛，并求得收敛区间之后，上述运算才是合理的，并证明了该幂级数就是 $f'(x)$ 的展开式.

（2）用狄利克雷判别法可以证明， $f(x)$ 的展开式在 $x = \pm 1$ 处也是收敛的（此处略）.

（3）利用欧拉公式可将三角函数化为指数函数，在许多演算中处理指数函数更为方便（见2.1例16,8.1例24，8.2例37）.

例 31 证明：当且仅当存在常数 $c_{0},c_{1},\cdots,c_{n}$ ，使对于所有大于某个 N 的 k，都有

$$c_{0}a_{k} + c_{1}a_{k - 1} + \ldots + c_{n}a_{k - n} = 0$$

时，函数 $f(x) = \sum_{k = 0}^{\infty}a_{k}x^{k}$ 才是有理函数.

分析 $f(x)$ 是有理函数，即

$$\sum_{k = 0}^{\infty}a_{k}x^{k} = \frac{b_{0} + b_{1}x + \cdots + b_{m}x^{m}}{c_{0} + c_{1}x + \cdots + c_{n}x^{n}} \Leftrightarrow \left( c_{0} + c_{1}x + \ldots + c_{n}x^{n} \right)\sum_{k = 0}^{\infty}a_{k}x^{k} = b_{0} + b_{1}x + \ldots + b_{m}x^{m}$$

由此可得到系数 $a_{k}$ 所满足的关系式，反之亦然.

证明 当 $f(x) = \sum_{k = 0}^{\infty}a_{k}x^{k} = \frac{b_{0} + b_{1}x + \ldots + b_{m}x^{m}}{c_{0} + c_{1}x + \ldots + c_{n}x^{n}}$ 是有理函数时，则有

$$(a_{0} + a_{1}x + a_{2}x^{2} + \ldots + a_{k}x^{k} + \ldots)(c_{0} + c_{1}x + \ldots + c_{n}x^{n}) = b_{0} + b_{1}x + \ldots + b_{m}x^{m}$$

则由幂级数的乘法，比较等式两边幂级数的系数可知，当 $k > N = \max\{ m,n\}$ 时，有

$$b_{k} = 0 = c_{0}a_{k} + c_{1}a_{k - 1} + \ldots + c_{n}a_{k - n}$$

反之，构造多项式 $c_{0} + c_{1}x + \cdots + c_{n}x^{n}$ ，将它看作幂级数，其中 $c_{k} = 0(k > n)$ 。考虑幂级数乘法

$$g(x) = \left( c_{0} + c_{1}x + \ldots + c_{n}x^{n} \right)\left( \sum_{k = 0}^{\infty}a_{k}x^{k} \right) = \sum_{k = 0}^{\infty}b_{k}x^{k}$$

当k\>N时，

$$b_{k} = c_{0}a_{k} + c_{1}a_{k - 1} + \ldots + c_{n}a_{k - n} + c_{n + 1}a_{k - n - 1} + \ldots + c_{k}a_{0} = c_{0}a_{k} + c_{1}a_{k - 1} + \ldots + c_{n}a_{k - n} = 0$$

因此 $g(x)$ 的次数有限，即它是一个多项式，从而 $f(x) = \frac{g(x)}{c_{0} + c_{1}x + \cdots + c_{n}x^{n}}$ 是有理函数.

例32 求证： $\frac{5\pi}{2} < \int_{0}^{2\pi}e^{\sin x}dx < 2\pi e^{\frac{1}{4}}.$

分析 对 $e^{sinx}$ 利用泰勒展开式或泰勒公式. 若用泰勒展开式，需逐项积分后再作估计；若用泰勒公式，可先对 $e^{sinx}$ 作估计后再积分.

证明 方法1 由泰勒展开式

$$e^{\sin x} = 1 + \sin x + \frac{1}{2!}\sin^{2}x + \ldots + \frac{1}{n!}\sin^{n}x + \ldots$$

知该级数在任一区间上均一致收敛，故可逐项积分.

注意当 $n$ 为奇数时， $\int_{0}^{2\pi}\sin^{n}xdx = 0,$ 而

$$\int_{0}^{2\pi}\sin^{2n}xdx = 4\int_{0}^{\frac{\pi}{2}}\sin^{2n}xdx = \frac{4(2n - 1)!!}{(2n)!!} \cdot \frac{\pi}{2},(n = 1,2,\ldots)$$

故

$$\begin{matrix}
\int_{0}^{2\pi}e^{\sin x}dx = 2\pi + \sum_{n = 1}^{\infty}\frac{1}{(2n)!}\int_{0}^{2\pi}\sin^{2n}xdx = 2\pi\left\lbrack 1 + \sum_{n = 1}^{\infty}\frac{(2n - 1)!!}{(2n)!(2n)!!} \right\rbrack \\
 = 2\pi\left\lbrack 1 + \sum_{n = 1}^{\infty}\frac{\frac{1}{4^{n}}}{(n!)^{2}} \right\rbrack
\end{matrix}$$

从而有

$$\frac{5\pi}{2} = 2\pi\left( 1 + \frac{1}{4} \right) < \int_{0}^{2\pi}e^{\sin x}dx < 2\pi\left\lbrack 1 + \sum_{n = 1}^{\infty}\frac{1}{n!} \right\rbrack = 2\pi e^{\frac{1}{4}}$$

方法 2 （避免用一致收敛性和逐项积分）

由泰勒公式，对任意实数 t 及自然数 n, 存在 $\theta \in (0,1)$ ，使

$$e^{t} = 1 + t + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} + \frac{e^{\theta t}}{(n + 1)!}t^{n + 1}$$

在（\*）中取 $n = 3,t = \sin x$ ，得 $e^{\sin x} > 1 + \sin x + \frac{1}{2!}\sin^{2}x + \frac{1}{3!}\sin^{3}x,$

因此

$$\int_{0}^{2\pi}e^{\sin x}dx > \int_{0}^{2\pi}\left( 1 + \sin x + \frac{1}{2!}\sin^{2}x + \frac{1}{3!}\sin^{3}x \right)dx = \frac{5\pi}{2}$$

在（\*）中取 $n = 2m$ ， $t = \sin x$ 得

$$e^{\sin x} \leq 1 + \sin x + \frac{1}{2!}\sin^{2}x + \ldots + \frac{1}{(2m)!}\sin^{2m}x + \frac{e}{(2m + 1)!}$$

对两边积分，并注意 $\int_{0}^{2\pi}\sin^{k}xdx = 0$ （ $k$ 为奇数）得

令 $m \rightarrow + \infty$ ，得

故证得

$$\begin{aligned}
\int_{0}^{2\pi}e^{\sin x}dx & \leq 2\pi + \sum_{k = 1}^{m}\frac{1}{(2k)!}\int_{0}^{2\pi}\sin^{2k}xdx + \frac{e}{(2m + 1)!} \cdot 2\pi \\
 & = 2\pi + \sum_{k = 1}^{m}\frac{(2k - 1)!!}{(2k)!(2k)!!} \cdot 2\pi + \frac{e}{(2m + 1)!} \cdot 2\pi \\
 & \int_{0}^{2\pi}e^{\sin x}dx \leq 2\pi\left\lbrack 1 + \sum_{k = 1}^{\infty}\frac{(2k - 1)!!}{(2k)!(2k)!!} \right\rbrack < 2\pi e^{\frac{1}{4}} \\
 & \frac{5\pi}{2} < \int_{0}^{2\pi}e^{\sin x}dx < 2\pi e^{\frac{1}{4}}
\end{aligned}$$

## 3. 傅里叶级数

狄利克雷收敛定理是傅氏级数部分的基本定理，它揭示了怎样的函数能展开为傅氏级数，以及傅氏级数和函数收敛情况。学习这部分内容，应掌握任意周期（特别以 $2\pi$ 为周期）函数的傅氏展开，以及定义在有限区间上函数的傅氏展开与正、余弦级数展开。

函数 $f(x)$ 的傅里叶级数逐项可积的条件是： $f(x)$ 在一个周期区间上分段连续；逐项可微的条件是： $f'(x)$ 在一个周期区间上分段光滑.

例33 设 $f(x) = \left\{ \begin{matrix}
x, & 0 \leq x \leq \frac{1}{2} \\
2 - 2x, & \frac{1}{2} < x \leq 1
\end{matrix} \right.\$ ，且 $f(x)$ 是以2为周期的偶函数。 $S(x) = \frac{a_{0}}{2} + \sum_{n = 1}^{\infty}a_{n}\cos n\pi x$ 是

$f(x)$ 的傅里叶级数，分别求 $S(x)$ 在区间 $\lbrack 0,1\rbrack$ ， $\lbrack - 1,0\rbrack$ ， $\lbrack - 3, - 5/2\rbrack$ 上的表达式.

分析 只需根据狄利克雷收敛定理写出和函数 $S(x)$ 的表达式.

解 $f(x)$ 在 $\lbrack - 1,1\rbrack$ 上分段单调，除 $x = \pm \frac{1}{2}$ 外均连续，且 $f( - 1) = f(1)$ 。由狄利克雷收敛定理，当 $x \in \lbrack - 1,1\rbrack$ 且 $x \neq \pm \frac{1}{2}$ 时， $S(x) = f(x)$ ，且 $S(x)$ 是偶函数。

$$S\left( - \frac{1}{2} \right) = S\left( \frac{1}{2} \right) = \frac{1}{2}\left\lbrack f\left( \frac{1}{2} - 0 \right) + f\left( \frac{1}{2} + 0 \right) \right\rbrack = \frac{1}{2}\left( \frac{1}{2} + 1 \right) = \frac{3}{4}$$

(1) $x \in \lbrack 0,1\rbrack$ 时， $S(x) = \left\{ \begin{matrix}
    f(x), & x \in (0,1)\text{且}x \neq \frac{1}{2} \\
    \frac{3}{4}, & x = \frac{1}{2}
    \end{matrix} \right.\  = \left\{ \begin{matrix}
    x, & 0 \leq x < \frac{1}{2} \\
    \frac{3}{4}, & x = \frac{1}{2} \\
    2 - 2x, & \frac{1}{2} < x \leq 1
    \end{matrix} \right.\$

(2) $x \in \lbrack - 1,0\rbrack$ 时， $- x \in \lbrack 0,1\rbrack$ ，

$$S(x) = S( - x) = \left\{ \begin{matrix}
 - x, & 0 \leq - x < \frac{1}{2} \\
\frac{3}{4}, & - x = \frac{1}{2} \\
2 - 2( - x), & \frac{1}{2} < - x \leq 1
\end{matrix} = \left\{ \begin{matrix}
2 + 2x, & - 1 \leq x < - \frac{1}{2} \\
\frac{3}{4}, & x = - \frac{1}{2} \\
 - x, & - \frac{1}{2} < x \leq 0.
\end{matrix} \right.\  \right.\ $$

(3) $x \in \lbrack - 3, - 5/2\rbrack$ 时， $x + 2 \in \lbrack - 1, - 1/2\rbrack$

$$\begin{matrix}
S(x) = S(x + 2) = 2 + 2(x + 2) = 6 + 2x,\quad\left( x \neq - \frac{5}{2} \right) \\
S\left( - \frac{5}{2} \right) = S\left( - \frac{1}{2} \right) = \frac{3}{4}
\end{matrix}$$

评注 求和函数在不同区间的表达式时，要充分利用函数的奇偶性与周期性.

例 34 将 $f(x) = \left\{ \begin{aligned}
x, & \quad 0 \leq x \leq 2 \\
4 - x, & \quad 2 < x \leq 4
\end{aligned} \right.\$ 分别在以下情况展开为以 8 为周期的傅氏级数.

(1) $f(x)$ 作奇延拓；(2) $f(x)$ 作偶延拓；(3) $f(x)$ 作零延拓.

解 $f(x)$ 经题设条件下的三种延拓后均为连续函数，其傅氏级数均处处收敛于 $f(x)$ .

(1) 作奇延拓:

其中

所以

$$\begin{aligned}
 & a_{n} = 0,(n = 0,1,2,\ldots) \\
 & b_{n} = \frac{2}{4}\int_{0}^{4}f(x)\sin\frac{n\pi x}{4}dx = \frac{1}{2}\left\lbrack \int_{0}^{2}x\sin\frac{n\pi x}{4}dx + \int_{2}^{4}(4 - x)\sin\frac{n\pi x}{4}dx \right\rbrack \\
 & \int_{2}^{4}(4 - x)\sin\frac{n\pi x}{4}dx\overset{4 - x = t}{=}\int_{0}^{2}t\sin\frac{n\pi(4 - t)}{4}dt = ( - 1)^{n - 1}\int_{0}^{2}t\sin\frac{n\pi t}{4}dt \\
 & b_{2n} = 0,(n = 1,2,\ldots) \\
 & b_{2n - 1} = \int_{0}^{2}t\sin\frac{(2n - 1)\pi t}{4}dt = \frac{- 4}{(2n - 1)\pi}\int_{0}^{2}td\cos\frac{(2n - 1)\pi t}{4} \\
 & = \frac{4}{(2n - 1)\pi}\int_{0}^{2}\cos\frac{(2n - 1)\pi t}{4}dt = ( - 1)^{n - 1}\left( \frac{4}{(2n - 1)\pi} \right)^{2},(n = 1,2,\ldots) \\
 & f(x) = \sum_{k = 1}^{n}( - 1)^{n - 1}\left( \frac{4}{(2n - 1)\pi} \right)^{2}\sin\frac{(2n - 1)\pi x}{4},(0 \leq x \leq 4)
\end{aligned}$$

因此

(2) 作偶延拓:

$$\begin{matrix}
b_{n} = 0(n = 1,2,\ldots) \\
a_{0} = \frac{2}{4}\int_{0}^{4}f(x)dx = \frac{1}{2}\left\lbrack \int_{0}^{2}xdx + \int_{2}^{4}(4 - x)dx \right\rbrack = 2 \\
a_{n} = \frac{2}{4}\int_{0}^{4}f(x)\cos\frac{n\pi x}{4}dx = \frac{1}{2}\left\lbrack \int_{0}^{2}x\cos\frac{n\pi x}{4}dx + \int_{2}^{4}(4 - x)\cos\frac{n\pi x}{4}dx \right\rbrack \\
 \Rightarrow a_{2n - 1} = 0,a_{2n} = \lbrack( - 1)^{n} - 1\rbrack\left( \frac{2}{n\pi} \right)^{2},(n = 1,2,\ldots) \\
f(x) = 1 - 2\sum_{k = 1}^{n}\left( \frac{2}{(2n - 1)\pi} \right)^{2}\cos\frac{(2n - 1)\pi x}{2},(0 \leq x \leq 4)
\end{matrix}$$

(3) 作零延拓

$$f(x) = \left\{ \begin{matrix}
0, & - 4 \leq x \leq 0 \\
x, & 0 < x \leq 2 \\
4 - x, & 2 < x \leq 4
\end{matrix} \right.\ $$

可按（1），（2）中的方法直接展开，也可利用（1），（2）的结果由如下方法写出展开式：记作奇延拓后的函数为 $f_{1}(x)$ ，作偶延拓后的函数为 $f_{2}(x)$ ，则作零延拓后的函数

$$\begin{matrix}
f(x) = \frac{1}{2}\left\lbrack f_{1}(x) + f_{2}(x) \right\rbrack \\
 = \frac{1}{2} - 4\sum_{k = 1}^{n}\left( \frac{1}{(2n - 1)\pi} \right)^{2}\left( \cos\frac{(2n - 1)\pi x}{2} + ( - 1)^{n}2\sin\frac{(2n - 1)\pi x}{4} \right),(0 \leq x \leq 4).
\end{matrix}$$

例35 证明：当 $0 \leq x \leq \pi$ 时， $\sum_{n = 1}^{\infty}\frac{\cos nx}{n^{2}} = \frac{x^{2}}{4} - \frac{\pi x}{2} + \frac{\pi^{2}}{6}$ .

分析 由函数展开式的唯一性可知，只需将函数 $f(x) = \frac{x^{2}}{4} - \frac{\pi x}{2}$ （ $0 \leq x \leq \pi$ ）作偶延拓，展开为余弦函数.

证明 设 $f(x) = \frac{x^{2}}{4} - \frac{\pi x}{2}$ ， $(0 \leq x \leq \pi)$ ，将 $f(x)$ 作偶延拓。由于延拓后的函数处处连续，所以在区间 $\lbrack 0,\pi\rbrack$ 上，其傅里叶级数处处收敛于 $f(x)$ 。

由于

$$b_{n} = 0,(n = 1,2,\ldots)$$

$$a_{0} = \frac{2}{\pi}\int_{0}^{\pi}\left( \frac{x^{2}}{4} - \frac{\pi x}{2} \right)dx = - \frac{\pi^{2}}{3}$$

$$\begin{aligned}
a_{n} & = \frac{2}{\pi}\int_{0}^{\pi}\left( \frac{x^{2}}{4} - \frac{\pi x}{2} \right)\cos nxdx \\
 & = \frac{2}{n\pi}\left\lbrack \left( \frac{x^{2}}{4} - \frac{\pi x}{2} \right)\sin nx|_{0}^{\pi} - \int_{0}^{\pi}\left( \frac{x}{2} - \frac{\pi}{2} \right)\sin nxdx \right\rbrack \\
 & = \frac{2}{n^{2}\pi}\int_{0}^{\pi}\left( \frac{x}{2} - \frac{\pi}{2} \right)d\cos nx = \frac{1}{n^{2}},(n = 1,2,\ldots)
\end{aligned}$$

所以

$$\frac{x^{2}}{4} - \frac{\pi x}{2} = - \frac{\pi^{2}}{6} + \sum_{n = 1}^{\infty}\frac{\cos nx}{n^{2}},(0 \leq x \leq \pi)$$

即有

$$\sum_{n = 1}^{\infty}\frac{\cos nx}{n^{2}} = \frac{x^{2}}{4} - \frac{\pi x}{2} + \frac{\pi^{2}}{6},(0 \leq x \leq \pi)$$

例36 设 $f(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上可积， $f(x) \sim \frac{a_{0}}{2} + \sum_{n = 1}^{\infty}a_{n}\cos nx + b_{n}\sin nx$ ，求证：

（1）若 $f(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上有连续导数，则 $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}b_{n} = 0$ ；

（2）若 $f(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上有二阶连续导数，则 $\sum_{n = 1}^{\infty}a_{n}$ 绝对收敛.

分析 由于 $a_{n} = \frac{1}{\pi}\int_{- \pi}^{\pi}f(x)\cos nxdx$ ， $b_{n} = \frac{1}{\pi}\int_{- \pi}^{\pi}f(x)\sin nxdx$ ，要利用 $f(x)$ 的导数来对 $a_{n}$ 与 $b_{n}$ 作估计，只需作分布积分.

解（1）作一次分部积分 $a_{n} = \frac{1}{n\pi}\int_{- \pi}^{\pi}f(x)d\sin nx = - \frac{1}{n\pi}\int_{- \pi}^{\pi}f'(x)\sin nxdx$

因为 $|\sin nx| \leq 1$ ，又 $f'(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上连续，则必有界，从而存在 $M_{1} > 0$ ，使 $\forall n > 0$ ，有

$$\mid a_{n} \mid \leq \frac{M_{1}}{n} \Rightarrow \lim_{n \rightarrow \infty}a_{n} = 0$$

同理可证 $\lim_{n \rightarrow \infty}b_{n} = 0$ .

(2) 再作一次分部积分

$$a_{n} = \frac{1}{n^{2}\pi}\int_{- \pi}^{\pi}f'(x)d\cos nx = \frac{( - 1)^{n}}{n^{2}\pi}\lbrack f'(\pi) - f'( - \pi)\rbrack - \frac{1}{n^{2}\pi}\int_{- \pi}^{\pi}f^{''}(x)\cos nxdx$$

因为 $f''(x) \in C\lbrack - \pi,\pi\rbrack$ ，知 $f''(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上有界，从而存在 $M_{2} > 0$ ，使 $\forall n > 0$ ，有 $|a_{n}| \leq \frac{M_{2}}{n^{2}}$ 。所以 $\sum_{n = 1}^{\infty}|a_{n}|$ 收敛。
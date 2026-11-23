chars=11655 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第1章 函数、极限、连续 | part=7/8
分析 由已知的两个极限式就可确定出f (x)的两个一次因子以及两个待定系数，所以f (x)就完全确定了.

解 由已知有 $\lim_{x \rightarrow 2a}f(x) = \lim_{x \rightarrow 4a}f(x) = 0$

由f (x)处处连续知 $f(2a) = f(4a) = 0$

所以

$$\begin{matrix}
f(x) = (Ax + B)(x - 2a)(x - 4a) \\
\lim_{x \rightarrow 2a}\frac{f(x)}{x - 2a} = \lim_{x \rightarrow 2a}(Ax + B)(x - 4a) = (2aA + B)( - 2a) = 1 \\
\lim_{x \rightarrow 4a}\frac{f(x)}{x - 4a} = \lim_{x \rightarrow 4a}(Ax + B)(x - 2a) = (4aA + B)(2a) = 1
\end{matrix}$$

解得 $A = \frac{1}{2a^{2}},\quad B = - \frac{3}{2a}$

从而有

$$\lim_{x \rightarrow 3a}\frac{f(x)}{x - 3a} = \lim_{x \rightarrow 3a}\frac{\frac{1}{2a^{2}}(x - 3a)(x - 2a)(x - 4a)}{x - 3a} = - \frac{1}{2}$$

例 3 ( ) (0,1) ,f x设 在 有定义 且 $\mathit{e}^{x}\mathbf{f}(x)$ 与 $e^{- f(x)}$ (0,1)在 上都是单调增函数，证明 $\mathbb{J}f(x) \notin (0,1)$ 上连续.分析 只要考虑f( )x 在(0,1)中的任意点 $x_{0}$ 处连续，为此只要考虑f( )x 在任意点 $x_{0} \in (0,1)$ 同时具有左连续和右连续即可.

证明 对于 $x_{0} \in (0,1)$

当 $x_{0} < x < 1$ 时，因为 $e^{x}f(x)$ 单调增加，故有

$$e^{x}f\left( x_{0} \right) \leq e^{x}f(x) \Rightarrow e^{x_{0} - x}f\left( x_{0} \right) \leq f(x)$$

因为 $e^{- f(x)}$ 单调增加，故有

从而有

$$\begin{matrix}
e^{- f(x_{0})} \leq e^{- f(x)} \Rightarrow \frac{1}{e^{f(x_{0})}} \leq \frac{1}{e^{f(x)}} \Rightarrow f(x_{0}) \geq f(x) \\
e^{x_{0} - x}f(x_{0}) \leq f(x) \leq f(x_{0})
\end{matrix}$$

令 $x \rightarrow x_{0}^{+}$ ，取极限得 $f(x_{0} + 0) = f(x_{0})$ ，说明f( )x 在点 $x_{0}$ 右连续.

同理，当 $0 < x < x_{0}$ 时，可证得 $f(x)$ 在点 $x_{0}$ 左连续.

因此，f( )x 在点 $x_{0}$ 处连续. 由于点 $x_{0}$ 在(0,1)中有任意性，所以f( )x 在(0,1)中任意点处都连续，故 f( )x 在(0,1) 上连续.

例4 讨论下面函数的连续性，若有间断点指出，则其类型

$$f(x) = \left\{ \begin{matrix}
\frac{x(2x + \pi)}{2\cos x},x \leq 0 \\
\sin\frac{1}{x^{2} - 1},x > 0
\end{matrix}. \right.\ $$

分析 函数没定义的点一定是间断点；分段点也可能出现间断，需讨论左右连续性.

解 函数在x = 1 以及 $- k\pi - \frac{\pi}{2}\left( k \in \mathbf{N} \right)(k = 1,2,\ \cdots)$ 处都没定义，所以这些点都是间断点.

在分段点x=0处， $f( + 0) = - \sin 1$ $f( - 0) = 0$ ，所以 $x = 0$ 为第一类跳跃间断点；

而 $\lim_{x \rightarrow 1}f(x) = \lim_{x \rightarrow 1}\sin\frac{1}{x^{2} - 1}$ 不存在，所以 $x = 1$ 为第二类振荡间断点；

$\lim_{x - \frac{\pi}{2}}\frac{x(2x + \pi)}{2\cos x} = - \frac{\pi}{2}$ ，所以 $x = - \frac{\pi}{2}$ 为第一类可去间断点；

$\lim_{x \rightarrow - k\pi - \frac{\pi}{2}}\frac{x(2x + \pi)}{2\cos x} = \infty,(k = 1,2,\ \cdots)$ ，所以 $x = - k\pi - \frac{\pi}{2}$ 为第二类无穷间断点.

例5 设f a b在( , )内每一点处的左右极限都存在，又 $\forall x,y \in (a,b)$ ，有

$$f\left( \frac{x + y}{2} \right) \leq \frac{1}{2}\lbrack f(x) + f(y)\rbrack,$$

证明： $f \notin (a,b)$ 内连续.

分析 只需证明f a b在( , )内任一点的左右极限都与其函数值相等.

证 $\forall x_{0} \in (a,b)$ ，记 $f(x_{0} - 0) = A^{-}$ $f(x_{0} + 0) = A^{+}$ . 下面证明 $A^{-} = A^{+} = f(x_{0})$

在所给不等式中令 $x = x_{0}$ ，分别取 $yx_{0}^{-}$ 与 $yx_{0}^{+}$ ，得

$$\left\{ \begin{matrix}
A^{-} \leq \frac{1}{2}f(x_{0}) + \frac{1}{2}A^{-} \\
A^{+} \leq \frac{1}{2}f(x_{0}) + \frac{1}{2}A^{+}
\end{matrix} \Rightarrow \left\{ \begin{matrix}
A^{-} \leq f(x_{0}) \\
A^{+} \leq f(x_{0})
\end{matrix} \right.\  \right.\ $$

在所给不等式中又令 $x = x_{0} - h,y = x_{0} + h$ ，取 $h \rightarrow 0^{+}$ 得

$$f\left( x_{0} \right) \leq \frac{1}{2}\left( A^{-} + A^{+} \right)$$

由①，②式可得 $\mathbf{A}^{-} = \mathbf{A}^{+} = \mathbf{f}(\mathbf{x}_{0})$ . 由 $x_{0}$ 的任意性知f在( , )a b 内连续.

评注 题设的不等式是函数在区间 $(a,b)$ 内凸的条件. 由此可得：设 $f(x)$ 是区间I上的凸（凹）函数，若 $f(x)$ 在该区间内任一点都存在左、右极限，则函数在区间I上必连续.

例 6 设 $f \in C\lbrack a, + \infty)$ ，并且 $\lim_{x \rightarrow + \infty}f(x)$ 存在，证明 f 在 $\lbrack a, + \infty)$ 上有界.

分析 由 $\lim_{x \rightarrow + \infty}f(x)$ 存在知， $\exists X > 0$ ， f x( ) 在 $(X, + \infty)$ 内有界；f x( )在 $\lbrack a,X\rbrack$ 上显然有界. 从而问题得到解决.

证明 若 $\lim_{x \rightarrow + \infty}f(x)$ 存在，不妨设 $\lim_{x \rightarrow + \infty}f(x) = a$

对 $\varepsilon = 1$ $\exists X > 0$ ，当 $x > X$ 时，有 $\left| f(x) - a \right| < 1$

所以，在 $(X, + \infty)$ 内，有 $\left| f(x) \right| < \mid a \mid + 1$

又 $f(x)$ 在 $\lbrack a,X\rbrack$ 上连续，故 $f(x)$ 在 $\lbrack a,X\rbrack$ 上有界，即 $\exists M_{1} > 0$ ，使 $\left| f(x) \right| < M_{1}$

取 $M = \max\left\{ M_{1},|a| + 1 \right\}$ ，则 $\forall x \in \lbrack a, + \infty)$ ，有 $\left| f(x) \right| < M$

评注 一般情况，若 $f(x) \in C(a,b)$ ，且 $\lim_{xa^{+}}f(x)\ ,\lim_{xb^{-}}f(x)$ 均存在，则f (x)在区间 $(a,b)$ 内一定有界，其中( , )a b 可以为无穷区间 $( - \infty, + \infty)$

例 7 设函数 在 上连续，且 ( ) \[ , \]f x a b $a < c < d < b$ ，证明：在 内至少存在一个a b( , ) $\xi,$ ，使得 $pf(c) +$ $qf(d) = (p + q)f(\xi)$ . 其中 $\lbrack p,q\rbrack$ .为任意正常数

分析 只需证明 $\frac{pf(c) + qf(d)}{p + q}$ 介于函数f( )x 的最小值与最大值之间.

证明 方法1 因为f x a b( ) \[ , \] , 在 上连续 则 ( ) \[ , \]f x a b M m在 上有最大值 、最小值 ，即有

$$m \leq f(x) \leq M$$

又 $c,d \in \lbrack a,b\rbrack$ 且 , $p,q > 0$ ，所以

$$\begin{matrix}
pm \leq pf(c) \leq pM,\quad qm \leq qf(d) \leq qM \\
 \Rightarrow (p + q)m \leq pf(c) + qf(d) \leq (p + q)M \\
 \Rightarrow m \leq \frac{pf(c) + qf(d)}{p + q} \leq M
\end{matrix}$$

由介值定理知：在 内至少存在一个 \[ , \] a b ξ ，使得

$$f(\xi) = \frac{pf(c) + qf(d)}{p + q}\quad\text{即}\quad pf(c) + qf(d) = (p + q)f(\xi).$$

方法 2 令 $\cdot F(x) = (p + q)f(x) - pf(c) - qf(d)$

由已知 在 上连续f x a b( ) \[ , \] , 所以 F x a b( ) \[ , \]在 上连续 . 又

$$\begin{matrix}
F(c) = (p + q)f(c) - pf(c) - qf(d) = q\lbrack f(c) - f(d)\rbrack \\
F(d) = (p + q)f(d) - pf(c) - qf(d) = p\lbrack f(d) - f(c)\rbrack
\end{matrix}$$

当 $f(c) - f(d) = 0$ c d时， ， 均可取作 ；ξ

当 $f(c) - f(d) \neq 0$ 时，又 $\cdot p > 0,q > 0$ ，于是有

$$F(c)F(d) = - pq\lbrack f(c) - f(d)\rbrack^{2} < 0,$$

由零点定理知：至少存在一个 $\xi \in (c,d) \subset (a,b)$ ，使得

$$F(\xi) = 0\text{即}pf(c) + qf(d) = (p + q)f(\xi).$$

评注 类似可证明，若 $f(x) \in C(a,b)$ ，对 $\forall x_{i} \in (a,b)$ ，以及 $\forall\lambda_{i} \in (0,1)(i = 1,\cdots,n)$ ，且 $\cdot \sum_{i = 1}^{n}\lambda_{i} = 1$ 则至少存在一点 $\xi \in (a,b)$ ，使 $f(\xi) = \sum_{i = 1}^{n}\lambda_{i}f(x_{i})$

例 8 ( ) \[0,1\]设 在 上连续，f x $f(0) = f(1)$ ,证明：对于任意正整数 ，必存在n $x_{n} \in (0,1)$ )使 $f(x_{n}) =$ $f\left( x_{n} + \frac{1}{n} \right)$

分析 记 $\varphi(x) = f(x) - f\left( x + \frac{1}{n} \right)$ ，由上例知φ( )x 在(0,1)内一定可取到 $\frac{1}{n}\sum_{i = 0}^{n - 1}\varphi\left( \frac{i}{n} \right)$ ，由已知条件易得到 $\frac{1}{n}\sum_{i = 0}^{n - 1}\varphi\left( \frac{i}{n} \right) = 0$ ；也可用反证法证明.

证明 方法 1 令 $\varphi(x) = f(x) - f\left( x + \frac{1}{n} \right)$ ，由 $f(x) \in C\lbrack 0,1\rbrack.$ ，知 $\varphi(x) \in C\left\lbrack 0,1 - \frac{1}{n} \right\rbrack$ ， 所以φ( ) x 存在最大值（设为M）与最小值（设为m）. 则有

$$m \leq \varphi\left( \frac{i}{n} \right) \leq M,(i = 0,1,\ldots,n - 1)$$

所以 $m \leq \frac{1}{n}\sum_{i = 0}^{n - 1}\varphi\left( \frac{i}{n} \right) \leq M$ ，则存在 $\left\lbrack x_{n} \in \left\lbrack 0,1 - \frac{1}{n} \right\rbrack \right\rbrack$ , 使

$$\begin{aligned}
\varphi(x_{n}) & = \frac{1}{n}\sum_{i = 0}^{n - 1}\varphi\left( \frac{i}{n} \right) = \varphi(0) + \varphi\left( \frac{1}{n} \right) + \ldots + \varphi\left( \frac{n - 1}{n} \right) \\
 & = f(0) - f\left( \frac{1}{n} \right) + f\left( \frac{1}{n} \right) - f\left( \frac{2}{n} \right) + \ldots + f\left( \frac{n - 1}{n} \right) - f(1) \\
 & = f(0) - f(1) = 0 \\
 & f(x_{n}) = f\left( x_{n} + \frac{1}{n} \right).
\end{aligned}$$

即

方法2（反证法） 若对 $\forall x \in (0,1)$ ，均有 $f(x) > f\left( x + \frac{1}{n} \right)$ •

取 $x_{k} = \frac{k}{n}\{ k = 0,1,\cdots,\frac{n - 1}{n}\}$ , 得

$$f(0) > f\left( \frac{1}{n} \right) > f\left( \frac{2}{n} \right) > \ldots > f(1),$$

这与已知矛盾.

(0,1)同理在 内，不可能恒有 $f(x) < f\left( x + \frac{1}{n} \right)$ , 所以必存在 ${\dot{x}}_{n} \in (0,1)$ 使 $f(x_{n}) = f\left( x_{n} + \frac{1}{n} \right)$

例 9 设 $f \in C\lbrack a,b\rbrack$ , 且 $\forall x \in \lbrack a,b\rbrack,\exists y \in \lbrack a,b\rbrack,$ ，使 $f(y) = \frac{1}{2}|f(x)|$ ，证明： $\exists\xi \in \lbrack a,b\rbrack$ , 使 $f(\xi) = 0$

分析 若f( )x 恒为零，所证显然成立. 否则必有大于0的点，从而只需证明还有小于0的点，为此可考虑函数的最小值点.

证明 方法1 因为 $f(x) \in C\lbrack a,b\rbrack$ ，所以 $\exists x_{0} \in \lbrack a,b\rbrack$ , 使 $f(x_{0}) = \min_{a \leq x \leq b}\{ f(x)\}$

若 $f(x_{0}) = 0,$ ，则 $\xi = x_{0}$ 即为所求；

若 $f(x_{0}) \neq 0.$ ，则必有 $f(x_{0}) < 0,$ 否则, ∃ $y_{0} \in \lbrack a,b\rbrack$ 使 ,

$$f\left( y_{0} \right) = \frac{1}{2}\left| f\left( x_{0} \right) \right| = \frac{1}{2}f\left( x_{0} \right) < f\left( x_{0} \right)$$

这是矛盾的. 由于 $f(x_{0}) < 0,f(y_{0}) = \frac{1}{2}|f(x_{0})| > 0.$ , 由介值定理，在 $\therefore x_{0}{\mathit{Ξ}}y_{0}$ 之间 使 ∃ξ $f(\xi) = 0$

方法 2 由 $f(y) = \frac{1}{2}|f(x)|$ ， 对 $\mathbb{F}a,\exists x_{1} \in \lbrack a,b\rbrack.$ ，使 $f(x_{1}) = \frac{\left| f(a) \right|}{2}$

对于 $\cdot x_{1},\exists x_{2} \in \lbrack a,b\rbrack$ 使 $f(x_{2}) = \frac{\left| f(a) \right|}{2^{2}}$ ，从而构造函数序列

$f(x_{n}) = \frac{\left| f(a) \right|}{2^{n}}$ , 其中 $x_{n} \in \lbrack a,b\rbrack$

则 $\lim_{n \rightarrow \infty}f(x_{n}) = \lim_{n \rightarrow \infty}\frac{f(a)}{2^{n}} = 0$

因为 $\left\{ x_{n} \right\}$ 有界，所以存在收敛子列 $\{ x_{n_{k}}\},\overset{\land}{\prec}x_{n_{k}}\xi(k\infty)$ ，有 $\lim_{k \rightarrow \infty}f(x_{n_{k}}) = 0$ ，又 $f(x) \in C\lbrack a,b\rbrack$ 所以 $\lim_{k \rightarrow \infty}f(x_{n_{k}}) = f(\xi)$ ，即 $f(\xi) = 0$

例 10 设 $\varphi \in C( - \infty, + \infty)$ ，并且 $\lim_{x \rightarrow \infty}\frac{\varphi(x)}{x^{n}} = 0,$ ，证明：

（1）若 为奇数，则n $\exists\xi \in ( - \infty, + \infty)$ ，使 $\xi^{n} + \varphi(\xi) = 0$

（2）若 为偶数，则n ∃ $\eta \in ( - \infty, + \infty)$ ，使 $\forall x \in ( - \infty, + \infty)$ 有 $\eta^{n} + \varphi(\eta) \leq x^{n} + \varphi(x)$

分析 作函数 $f(x) = x^{n} + \varphi(x)$ ，对于问题（1）只需说明 $f(x)$ 在区间 $( - \infty, + \infty)$ 内会出现异号；对于问题（2）需证明f( )x 能取到最小值.

证明 令 $f(x) = x^{n} + \varphi(x)$ ， 则 $f(x) \in C( - \infty, + \infty)$

（1）当 为奇数时，由已知条件，有n

$$\lim_{x \rightarrow + \infty}f(x) = \lim_{x \rightarrow + \infty}x^{n}\left( 1 + \frac{\varphi(x)}{x^{n}} \right) = + \infty,\quad\lim_{x \rightarrow - \infty}f(x) = \lim_{x \rightarrow - \infty}x^{n}\left( 1 + \frac{\varphi(x)}{x^{n}} \right) = - \infty$$

则∃ $\xi \in ( - \infty, + \infty)$ ， 使 $f(\xi) = 0$ ， 即 $\xi^{n} + \varphi(\xi) = 0$

（2）当 为偶数时，由已知条件，有n

$$\lim_{x \rightarrow \infty}f(x) = \lim_{x \rightarrow \infty}x^{n}\left( 1 + \frac{\varphi(x)}{x^{n}} \right) = + \infty$$

对 $M = \mid f(0) \mid + 1 > 0,\exists N > 0,$ , 当 $|x| > N$ 时，总有 $f(x) > M > f(0)$

又 $f(x) \in C\lbrack - N,N\rbrack$ ，所以 f x( ) 在 $\lbrack - N,N\rbrack$ 上有最小值， 即∃ $\eta \in \lbrack - N,N\rbrack$ , 使 $\forall x \in \lbrack - N,N\rbrack$ ，有$f(\eta) \leq f(x)$

由于 $f(\eta) \leq f(0)$ ，故对 $\forall x \in ( - \infty, + \infty)$ ，有 $f(\eta) \leq f(x)$ ， 即 $\eta^{n} + \varphi(\eta) \leq x^{n} + \varphi(x)$

例11 证明：若 $a_{n} > \left| a_{n - 1} \right| + \left| a_{n - 2} \right| + \cdots + \left| a_{1} \right| + \left| a_{0} \right|$ ，则方程：

$$a_{n}\cos nx + a_{n - 1}\cos(n - 1)x + \ldots + a_{1}\cos x + a_{0} = 0$$

在(0,2π)内至少有 2n 个根.

分析 由所给条件知：当 $\cos nx = - 1$ 时，方程左边的函数值为负（当 $\cos nx = 1$ 时，则为正），而$\cos nx$ 是以 $\frac{2\pi}{n}$ 为周期的函数，区间(0,2π)包含了cosnx的n个周期区间，故结论成立.

证明 记 $f(x) = a_{n}\cos nx + a_{n - 1}\cos(n - 1)x + \cdots + a_{1}\cos x + a_{0}$

当 $x = \frac{2k\pi}{n}\left( n \in \mathbf{N} \right)!$ 时，

$$\begin{matrix}
f\left( \frac{2k\pi}{n} \right) = a_{n} + a_{n - 1}\cos\frac{2k(n - 1)\pi}{n} + \ldots + a_{1}\cos\frac{2k\pi}{n} + a_{0} \\
 > a_{n} - |a_{n - 1}| - |a_{n - 2}| - \ldots - |a_{1}| - |a_{0}| > 0
\end{matrix}$$

当 $x = \frac{2k\pi}{n} + \frac{\pi}{n}(n \in \mathbf{N})\mathbb{H};$ ，

$$\begin{matrix}
f\left( \frac{2k\pi}{n} + \frac{\pi}{n} \right) = - a_{n} + a_{n - 1}\cos\frac{(2k + 1)(n - 1)\pi}{n} + \ldots + a_{1}\cos\frac{(2k + 1)\pi}{n} + a_{0} \\
 < - a_{n} + |a_{n - 1}| + |a_{n - 2}| + \ldots + |a_{1}| + |a_{0}| < 0
\end{matrix}$$

所以 ( )f x 在 $\left( \frac{2k\pi}{n},\frac{2k\pi}{n} + \frac{\pi}{n} \right) \mapsto \left( \frac{2k\pi}{n} + \frac{\pi}{n},\frac{2k + 2}{n}\pi \right)$ 内都至少各有一个根，即在(0,2π)内至少有2n个根.

例12 设函数 $f(x) \in C\lbrack a,b\rbrack,g(x)$ 在 $\lbrack a,b\rbrack$ \]可积且不变号 证明至少存在一点, $\xi \in \lbrack a,b\rbrack$ 使 ,

$$\int_{a}^{b}f(x)g(x)dx = f(\xi)\int_{a}^{b}g(x)dx$$

分析 只需证明 $\frac{\int_{a}^{b}f(x)g(x)dx}{\int_{a}^{b}g(x)dx}$ 介于函数f x( )的最小与最大值之间.

证明 不妨设在 $\lbrack a,b\rbrack\bot g(x) \geq 0$
chars=11554 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 2 章 一元函数微分学 | part=2/10
$$\frac{df\lbrack\varphi(x)\rbrack}{dx} = f'\lbrack\varphi(x)\rbrack \cdot \varphi'(x) = \left\{ \begin{matrix}
f'\left( x^{2}\arctan\frac{1}{x} \right)\left( 2x\arctan\frac{1}{x} - \frac{x^{2}}{1 + x^{2}} \right), & x \neq 0, \\
0, & x = 0.
\end{matrix} \right.\ $$

评注 （1）函数在 $x = 0$ 处的导数也可由定义来计算

$$\begin{matrix}
\frac{df\lbrack\varphi(x)\rbrack}{dx}|_{x = 0} = \lim_{x \rightarrow 0}\frac{f\lbrack\varphi(x)\rbrack - f\lbrack\varphi(0)\rbrack}{x - 0} \\
 = \lim_{x \rightarrow 0}\frac{f\left( x^{2}\arctan\frac{1}{x} \right) - f(0)}{x^{2}\arctan\frac{1}{x}} \cdot \frac{x^{2}\arctan\frac{1}{x}}{x} = f'(0) \cdot 0 = 0.
\end{matrix}$$

（2）复合函数的求导法则中的条件： $u = \varphi(x)$ 在点 $x_{0}$ 处可导， $y = f(u)$ 在点 $u_{0} = \varphi(x_{0})$ 处可导是$f\lbrack\varphi(x)\rbrack$ 在点 $x_{0}$ 处可导的充分而非必要的条件，即当条件不满足时， $f\lbrack\varphi(x)\rbrack$ 在点 $x_{0}$ 处也可能可导.

如 $u = \varphi(x) = |x|$ 在 $x = 0$ 处不可导， $y = f(u) = u^{2}$ 在 $u = 0$ 处可导，而 $f\lbrack\varphi(x)\rbrack = x^{2}$ 在 $x = 0$ 处可导；又如 $u = \varphi(x) = x^{2}$ 在 $x = 0$ 处可导， $y = f(u) = |u|$ 在 $u = 0$ 处不可导，但 $f\lbrack\varphi(x)\rbrack = x^{2}$ 在 $x = 0$ 处可导；再如$u = \varphi(x) = x + |x|$ 在 $x = 0$ 处不可导， $y = f(u) = u - |u|$ 在 $u = 0$ 处不可导，但 $f\lbrack\varphi(x)\rbrack = x + |x| - \left| x + |x \right| = 0$ 在 $x = 0$ 处可导.

例 10 设 $f(x) = \left\{ \begin{matrix}
\lim_{n \rightarrow \infty}\left( \frac{n}{(n + 1)^{2}} + \frac{n}{(n + 2)^{2}} + \cdots + \frac{n}{(n + n)^{2}} \right)(ax + 1),x \leq 0 \\
\lim_{n \rightarrow \infty}\left( 1 + \frac{x^{2} + n(x + b)}{n^{2}} \right)^{- n}, & x > 0
\end{matrix} \right.\$ ，确定常数 $a,b$ 的值，使 $f(x)$

在 $( - \infty, + \infty)$ 内可导，并求其导数.

分析 先求极限得到 $f(x)$ 的显表达式，再利用函数在分段点的连续性与可导性确定常数，最后计算导数，分段点处要考虑左右导数.

解 当 $x \leq 0$ 时，应用定积分求极限，有

$$\lim_{n \rightarrow \infty}\left( \frac{n}{(n + 1)^{2}} + \frac{n}{(n + 2)^{2}} + \ldots + \frac{n}{(n + n)^{2}} \right) = \lim_{n \rightarrow \infty}\sum_{i = 1}^{n}\frac{1}{\left( 1 + \frac{i}{n} \right)^{2}}\frac{1}{n} = \int_{0}^{1}\frac{1}{(1 + x^{2})}dx = \frac{- 1}{1 + x} = \frac{1}{2};$$

当 $x > 0$ 时，由 ${\mathbb{F}}_{n \rightarrow \infty}\frac{x^{2} + n(x + b)}{n^{2}} = 0$ ，则

$$\lim_{n \rightarrow \infty}\left( 1 + \frac{x^{2} + n(x + b)}{n^{2}} \right)^{- n} = \exp\left( \lim_{n \rightarrow \infty}\frac{- n\lbrack x^{2} + n(x + b)\rbrack}{n^{2}} \right) = e^{- (x + b)}$$

于是

$$f(x) = \left\{ \begin{matrix}
\frac{1}{2}(ax + 1),x \leq 0 \\
e^{- (x + b)},\quad x > 0
\end{matrix}, \right.\ $$

若 $f(x)$ 在x = 0可导，则必连续，有 $e^{- b} = \frac{1}{2},b = \ln 2$ ，又

$$f_{-}'(0) = \frac{1}{2}a,f_{+}'(0) = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} = \lim_{x \rightarrow 0}\frac{\frac{1}{2}e^{- x} - \frac{1}{2}}{x} = \frac{1}{2}\lim_{x \rightarrow 0}\frac{e^{- x} - 1}{x} = - \frac{1}{2}$$

所以 $a = - 1$ . 且

$$f'(x) = \left\{ \begin{matrix}
 - \frac{1}{2},x \leq 0 \\
\frac{1}{2}e^{- x},x > 0
\end{matrix} \right.\ $$

评注 题中函数f (x)在x = 0点的左右导数也可以用导数的左右极限来计算. 即

$$f_{-}'(0) = \lim_{x \rightarrow 0^{-}}\frac{1}{2}(ax + 1)' = \frac{1}{2}a,f_{+}'(0) = \lim_{x \rightarrow 0^{+}}\frac{1}{2}(e^{- x})' = - \frac{1}{2}.$$

一般，若 $f(x) = \left\{ \begin{matrix}
\varphi(x),x \leq x_{0} \\
g(x),x > x_{0}
\end{matrix} \right.\$ 在 $x_{0}$ 点连续，在 $x \neq x_{0}$ 处可导，则有

$$f_{-}'\left( x_{0} \right) = \lim_{x \rightarrow x_{0}^{-}}\varphi'(x),f_{+}'\left( x_{0} \right) = \lim_{x \rightarrow x_{0}^{+}}g'(x)$$

例 11 设 $y = f(x)$ 由 $\left\{ \begin{matrix}
x = t^{2} + 2t \\
t^{2} - y + a\sin y = 1
\end{matrix} \right.\$ 确定，若 $y(0) = b$ ，求 $\left. \ \frac{d^{2}y}{dx^{2}} \right|_{t = 0}$

分析 这是参数方程中含隐函数的情况. 计算y· 时需对第二个等式按隐函数方程求导，再用公式$\frac{d\mathbf{y}}{d\mathbf{x}} = \frac{\dot{\mathbf{y}}}{\dot{\mathbf{x}}}$ ；计算 $\left. \ \frac{d^{2}y}{dx^{2}} \right|_{t = 0}$ 时，可先求出二阶导数的一般表达式，再代入 $t = 0$ ，也可由二阶导数的定义求极限 $\lim_{t \rightarrow 0}\frac{dy}{dx} - \frac{dy}{dx}|_{t = 0}$

解 方程组两边对t求导，得

$$\left\{ \begin{matrix}
\dot{x} = 2t + 2 \\
2t - \dot{y} + a\cos y \cdot \dot{y} = 0
\end{matrix} \Rightarrow \left\{ \begin{matrix}
\dot{x} = 2(t + 1) \\
\dot{y} = \frac{2t}{1 - a\cos y}
\end{matrix} \right.\  \right.\ $$

于是

$$\frac{dy}{dx} = \frac{\dot{y}}{\dot{x}} = \frac{t}{(t + 1)(1 - a\cos y)},\left. \ \frac{dy}{dx} \right|_{t = 0} = 0$$

$$\frac{d^{2}y}{dx^{2}} = \frac{\left( \frac{dy}{dx} \right)_{t}'}{\dot{x}} = \frac{\frac{(1 - a\cos y) - at(t + 1)\sin y \cdot \dot{y}}{(t + 1)^{2}(1 - a\cos y)^{2}}}{2(t + 1)}.$$

注意到 $y|_{t = 0} = b,\dot{y}|_{t = 0} = 0$ ，得

$$\left. \ \frac{d^{2}y}{dx^{2}} \right|_{t = 0} = \frac{1}{2(1 - a\cos b)}.$$

或

$$\left. \ \frac{d^{2}y}{dx^{2}} \right|_{t = 0} = \lim_{t \rightarrow 0}\frac{\frac{t}{(t + 1)(1 - a\cos y)} - 0}{t^{2} + 2t - 0} = \lim_{t \rightarrow 0}\frac{1}{(t + 1)(t + 2)(1 - a\cos y)} = \frac{1}{2(1 - a\cos b)}.$$

例 12 设 $f\left( \frac{x}{2} \right) = \sin x$ ，求 $f'(f(x)),\lbrack f(f(x))\rbrack',\lbrack f(f(x))\rbrack^{''}$

分析 可先求出 $f(x)$ 以及各复合函数的表达式再求导数；也可只求出 $f(x)$ ，再用链式法则求各复合函数的导数.

解 令 $t = \frac{x}{2}$ ，则 $f(t) = \sin 2t$ ， f t t′( ) 2cos 2= ， $f^{''}(t) = - 4\sin 2t$

于是

$$\begin{matrix}
f'(f(x)) = 2\cos(2f(x)) = 2\cos(2\sin 2x); \\
' = f'(f(x)) \cdot f'(x) = 2\cos(2\sin 2x) \cdot 2\cos 2x \\
 = 4\cos(2\sin 2x) \cdot \cos 2x; \\
^{''} = \lbrack f'(f(x)) \cdot f'(x)\rbrack' = f^{''}(f(x)) \cdot \lbrack f'(x)\rbrack^{2} + f'(f(x))f^{''}(x) \\
 = - 4\sin(2\sin 2x) \cdot (2\cos 2x)^{2} + 2\cos(2\sin 2x) \cdot ( - 4\sin 2x) \\
 = - 16\sin(2\sin 2x) \cdot \cos 2x - 8\cos(2\sin 2x) \cdot \sin 2x.
\end{matrix}$$

例 13 设 $u = f\lbrack\varphi(x) + y^{2}\rbrack$ ，其中 $x,y$ 满足方程 \$y + \^ { y } = x \$ ，且 $f,\varphi$ 均二阶可导，求 $\frac{du}{dx},\frac{d^{2}u}{dx^{2}}$

分析 这是复合函数求导问题，由链式法则计算. 中间变量y 对 x 的导数由隐函数方程两边求导确定.

解

$$\frac{du}{dx} = f'\left\lbrack \varphi(x) + y^{2} \right\rbrack\left( \varphi'(x) + 2y\frac{dy}{dx} \right)$$

方程 \$y + \^ { y } = x \$ 两边对x求导得

$$\frac{dy}{dx} + e^{y}\frac{dy}{dx} = 1,\text{则}\frac{dy}{dx} = \frac{1}{1 + e^{y}}$$

代入①式得

$$\frac{du}{dx} = f'\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi'(x) + \frac{2y}{1 + e^{y}} \right)$$

$$\begin{matrix}
\frac{d^{2}u}{dx^{2}} = f^{''}\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi'(x) + \frac{2y}{1 + e^{y}} \right)^{2} + f'\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi^{''}(x) + 2 \cdot \frac{\frac{dy}{dx} \cdot (1 + e^{y}) - ye^{y}\frac{dy}{dx}}{(1 + e^{y})^{2}} \right) \\
 = f^{''}\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi'(x) + \frac{2y}{1 + e^{y}} \right)^{2} + f'\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi^{''}(x) + \frac{2}{(1 + e^{y})^{2}} - \frac{2ye^{y}}{(1 + e^{y})^{3}} \right)
\end{matrix}$$

例14 设 $x = f(y)$ 的反函数 $y = f^{- 1}(x)$ 及 $f'\lbrack f^{- 1}(x)\rbrack,f^{''}\lbrack f^{- 1}(x)\rbrack$ 均存在，且 $f'\lbrack f^{- 1}(x)\rbrack \neq 0$ ，求$\frac{d^{2}f^{- 1}(x)}{dx^{2}}$

分析 利用复合函数与反函数的求导法则逐阶求导.

解 因为 $f'\lbrack f^{- 1}(x)\rbrack \neq 0$ ，由反函数的导数公式有

$$\frac{df^{- 1}(x)}{dx} = \frac{dy}{dx} = \frac{1}{\frac{dx}{dy}} = \frac{1}{f'(y)} = \frac{1}{f'\lbrack f^{- 1}(x)\rbrack}$$

$$\begin{aligned}
\frac{d^{2}f^{- 1}(x)}{dx^{2}} & = \frac{d}{dx}\left( \frac{1}{f'\lbrack f^{- 1}(x)\rbrack} \right) = \frac{- \left\{ f'\lbrack f^{- 1}(x)\rbrack \right\}'}{\left\{ f'\lbrack f^{- 1}(x)\rbrack \right\}^{2}} = \frac{- f^{''}\lbrack f^{- 1}(x)\rbrack \cdot \lbrack f^{- 1}(x)\rbrack'}{\left\{ f'\lbrack f^{- 1}(x)\rbrack \right\}^{2}} \\
 & = \frac{- f^{''}\lbrack f^{- 1}(x)\rbrack}{\left\{ f'\lbrack f^{- 1}(x)\rbrack \right\}^{2}} \cdot \frac{1}{f'\lbrack f^{- 1}(x)\rbrack} = \frac{- f^{''}\lbrack f^{- 1}(x)\rbrack}{\left\{ f'\lbrack f^{- 1}(x)\rbrack \right\}^{3}}.
\end{aligned}$$

评注 反函数的导数公式可由复合函数求导法则得到：

由 $f\lbrack f^{- 1}(x)\rbrack = x$ ，两边对x求导得 $f'\lbrack f^{- 1}(x)\rbrack \cdot \lbrack f^{- 1}(x)\rbrack' = 1$ ，即 $\frac{df^{- 1}(x)}{dx} = \frac{1}{f'\lbrack f^{- 1}(x)\rbrack}$

例 15 设 $f(x) = \max\left\{ \sin^{4}x + \cos^{4}x,\frac{7}{8} \right\}( - \infty < x < + \infty)$ ，求 $f^{''}(x)$

分析 将f x( )表示成分段函数形式再求导.

解 因为 $\sin^{4}x + \cos^{4}x = (\sin^{2}x + \cos^{2}x)^{2} - 2\sin^{2}x\cos^{2}x = 1 - \frac{1}{2}\frac{1 - \cos 4x}{2} = \frac{3}{4} + \frac{1}{4}\cos 4x$

所以f (x)是以 $\frac{\pi}{2}$ 为周期的函数，先考虑在一个周期内的情况：

由 $\frac{3}{4} + \frac{1}{4}\cos 4x = \frac{7}{8}$ 得 $\cos 4x = \frac{1}{2},x_{1} = \frac{\pi}{12},x_{2} = \frac{5\pi}{12}$ ，则有

$$f(x) = \left\{ \begin{matrix}
\frac{3}{4} + \frac{1}{4}\cos 4x, & - \frac{\pi}{12} < x \leq \frac{\pi}{12}, \\
\frac{7}{8}, & \frac{\pi}{12} < x \leq \frac{5\pi}{12}.
\end{matrix} \right.\ $$

当 $- \frac{\pi}{12} < x < \frac{\pi}{12}$ 时，有 $f^{''}(x) = \left( \frac{3}{4} + \frac{1}{4}\cos 4x \right)^{''} = 16\sin 4x$

当 $\frac{\pi}{12} < x < \frac{5\pi}{12}$ 时，有 $f^{'''}(x) = 0$ ；

在 $x = \frac{\pi}{12}$ 处，

$$\begin{matrix}
f_{-}'\left( \frac{\pi}{12} \right) = \lim_{x \rightarrow \frac{\pi}{12}}\left( \frac{3}{4} + \frac{1}{4}\cos 4x \right)' = \lim_{x \rightarrow \frac{\pi^{-}}{12}}( - \sin 4x) = - \frac{\sqrt{3}}{2}, \\
f_{+}'\left( \frac{\pi}{12} \right) = 0.
\end{matrix}$$

所以 f ( ) x 在 $x = \frac{\pi}{12}$ 不可导；类似，在 $x = \frac{5\pi}{12}$ 也不可导.

一般地 f ( ) x 在 $x = \left( \frac{n}{2} + \frac{1}{12} \right)$ π 及 $x = \left( \frac{n}{2} + \frac{5}{12} \right)\pi(n = 0, \pm 1, \pm 2,\cdots)$ 均不可导. 在其他点处有

$$f^{'''}(x) = \left\{ \begin{matrix}
16\sin 4x, & \left( \frac{n}{2} - \frac{1}{12} \right)\pi < x < \left( \frac{n}{2} + \frac{1}{12} \right)\pi \\
0, & \left( \frac{n}{2} + \frac{1}{12} \right)\pi < x < \left( \frac{n}{2} + \frac{5}{12} \right)\pi
\end{matrix},n = 0, \pm 1,\ldots \right.\ $$

评注 （1）函数 $\max\{ f(x),g(x)\}$ 的分段点是方程 $f(x) = g(x)$ 的根；因为函数在分段点连续，所以其左右导数等于导数的左右极限.

（2）周期函数的导数也是周期函数，且周期不变. 但其逆命题却未必成立（见3.2例3）.

例 16 设 $y = \mathsf{e}^{ax}\sin bx(a,b$ 为非零常数），求 $y^{(n)}$ .

分析 逐阶求导，寻找规律，再写出n阶导数的表达式；也可用欧拉公式将三角函数化为指数函数，再计算导数.

解 方法 1

$$\begin{aligned}
y' & = ae^{ax}\sin bx + be^{ax}\cos bx = e^{ax}(a\sin bx + b\cos bx) \\
 & = e^{ax} \cdot \sqrt{a^{2} + b^{2}}\sin(bx + \varphi)\quad\left( \varphi = \arctan\frac{b}{a} \right) \\
 & y^{''} = \sqrt{a^{2} + b^{2}} \cdot \lbrack ae^{ax}\sin(bx + \varphi) + be^{ax}\cos(bx + \varphi)\rbrack \\
 & = \sqrt{a^{2} + b^{2}} \cdot e^{ax} \cdot \sqrt{a^{2} + b^{2}}\sin(bx + 2\varphi)
\end{aligned}$$

由归纳法易得 $y^{(n)} = (a^{2} + b^{2})^{\frac{n}{2}} \cdot e^{ax}\sin(bx + n\varphi),\left( \varphi = arctan\frac{b}{a} \right)$

方法2 利用欧拉公式.

令 $u = e^{ax}\cos bx,\nu = e^{ax}\sin bx$ ，则

$$\begin{aligned}
u^{(n)} + iv^{(n)} & = (u + iv)^{(n)} = \left\lbrack e^{ax}(\cos bx + i\sin bx) \right\rbrack^{(n)} \\
 & = \left\lbrack e^{(a + bi)x} \right\rbrack^{(n)} = (a + bi)^{n}e^{(a + bi)x} \\
 & = (a^{2} + b^{2})^{\frac{n}{2}}(\cos n\varphi + i\sin n\varphi) \cdot e^{ax}(\cos bx + i\sin bx) \\
 & = (a^{2} + b^{2})^{\frac{n}{2}}e^{ax}\lbrack\cos(bx + n\varphi) + i\sin(bx + n\varphi)\rbrack
\end{aligned}$$

由此可得

$$\begin{matrix}
\left( e^{ax}\cos bx \right)^{(n)} = \left( a^{2} + b^{2} \right)^{\frac{n}{2}}e^{ax}\cos(bx + n\varphi), \\
\left( e^{ax}\sin bx \right)^{(n)} = \left( a^{2} + b^{2} \right)^{\frac{n}{2}}e^{ax}\sin(bx + n\varphi).
\end{matrix}$$

评注 （1）若采用逐阶求导的方法计算n阶导数，有时需对前几阶导数作必要的恒等变形，将它们化为同类型的函数，以利于寻找规律写出一般表达式. 必要时可用数学归纳法证明其结论的正确性.

（2）欧拉公式： $e^{xi} = \cos x + i\sin x(i = \sqrt{- 1})$

利用欧拉公式可将三角函数化为指数函数，在许多演算中处理指数函数更为方便

例 17 设 $P(x) = \frac{d^{n}}{dx^{n}}{(1 - x^{m})}^{n}$ ，其中m, n为正整数，求P(1)的值.

分析 若逐阶求导，很难找到n阶导数的一般规律. 若将函数 $(1 - x^{m})^{n}$ 中的因子(1 )-x 分离出来，用莱布尼茨公式求n阶导数，问题就容易得到解决.

解 因为 $(1 - x^{m})^{n} = (1 - x)^{n} \cdot (1 + x + x^{2} + \cdots + x^{m - 1})^{n}$

令 $u(x) = (1 - x)^{n},\nu(x) = (1 + x + \cdots + x^{m - 1})^{n}$ ，应用莱布尼茨公式

$$(uv)^{(n)}|_{x = 1} = \sum_{k = 0}^{n}C_{n}^{k}u^{(k)}v^{(n - k)}|_{x = 1}$$

因为 $u(1) = u'(1) = \cdots = u^{(n - 1)}(1) = 0,u^{(n)}(1) = ( - 1)^{n}n!$ ，所以
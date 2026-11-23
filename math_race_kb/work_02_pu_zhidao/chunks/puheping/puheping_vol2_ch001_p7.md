chars=11611 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第6章 多元向量值函数积分学 | part=7/11
分析 难以直接看出方程的类型，作变量代换 $x^{2} + y^{2} = u$ ，易知是齐次方程.

解 令 $x^{2} + y^{2} = u$ ，则 $2x + 2yy' = u'$ ，方程化为

$$u' = \frac{u}{x} + e^{\frac{u}{x}}\quad(\text{齐次方程})$$

令 $v = \frac{u}{x}$ ，方程化为 $e^{- v}dv = \frac{1}{x}dx$ ，积分得通解

$$- e^{- v} = \ln|x| + C,\text{即} - e^{\frac{x^{2} + y^{2}}{x}} = \ln|x| + C$$

评注 作变量代换将方程转化为已知类型的方程是解微分方程常用的手段. 如何做变换没有固定的方法, 只能多观察, 根据方程的特点做出判断. 当然不是所有一阶方程都能做到有效的转化.

例 5 求解微分方程 $(x - 2\sin y + 3)dx - (2x - 4\sin y - 3)\cos ydy = 0$ .

分析 该方程有多种解法，作变量代换可化为变量可分离的方程；该方程也是全微分方程.

解 方法1 凑微分，方程为 $(x - 2\sin y + 3)dx - (2x - 4\sin y - 3)d(\sin y) = 0$

令 $\sin y = z$ ，方程化为

$$\frac{dz}{dx} = \frac{x - 2z + 3}{2x - 4z - 3}$$

再令 $x - 2z = u$ ，则 $1 - 2 \cdot \frac{dz}{dx} = \frac{du}{dx}$ 代入①式得

$$\frac{1}{2} - \frac{1}{2} \cdot \frac{du}{dx} = \frac{u + 3}{2u - 3},\text{即}(3 - 2u)du = 9dx$$

两边积分得 $3u - u^{2} = 9x + C$ ，变量还原得原方程的通解

$$3(x - 2\sin y) - (x - 2\sin y)^{2} = 9x + C.$$

方法2 记 $P = x - 2\sin y + 3,Q = - (2x - 4\sin y - 3)\cos y$ ，有 $\frac{\partial P}{\partial y} = - 2\cos y = \frac{\partial Q}{\partial x}$ ，所以原方程是全微分方程。作曲线积分

$$\begin{matrix}
\int_{(0,0)}^{(x,y)}(x - 2\sin y + 3)dx - (2x - 4\sin y - 3)\cos ydy \\
 = \int_{0}^{x}(x + 3)dx - \int_{0}^{y}(2x - 4\sin y - 3)\cos ydy \\
 = \frac{1}{2}x^{2} + 3x - 2x\sin y + 2\sin^{2}y + 3\sin y \\
\frac{1}{2}x^{2} + 3x - 2x\sin y + 2\sin^{2}y + 3\sin y = C
\end{matrix}$$

原方程的通解为

评注（1）对应于方程①的一般形式方程为 $\frac{dy}{dx} = f\left( \frac{a_{1}x + b_{1}y + c_{1}}{a_{2}x + b_{2}y + c_{2}} \right)$ （ $c_{1}$ ， $c_{2}$ 不全为0），其求解方法为：

$1^{0}$ 若 $\Delta = \left| \begin{matrix}
a_{1} & b_{1} \\
a_{2} & b_{2}
\end{matrix} \right| \neq 0$ ，令 $x = t + \alpha$ ， $y = u + \beta$ （ $\alpha,\beta$ 为待定常数），且满足方程 $\left\{ \begin{matrix}
a_{1}\alpha + b_{1}\beta + c_{1} = 0 \\
a_{2}\alpha + b_{2}\beta + c_{2} = 0
\end{matrix} \right.\$ 则原方程化为 $\frac{du}{dt} = f\left( \frac{a_{1}t + b_{1}u}{a_{2}t + b_{2}u} \right)$ （齐次方程）

$2^{0}$ 若 $\Delta = \left| \begin{matrix}
a_{1} & b_{1} \\
a_{2} & b_{2}
\end{matrix} \right| = 0$ ，则 $\frac{a_{2}}{a_{1}} = \frac{b_{2}}{b_{1}} = \lambda$ 令 $u = a_{1}x + b_{1}y$ ，方程化为 $\frac{du}{dx} = a_{1} + b_{1}f\left( \frac{u + c_{1}}{\lambda u + c_{2}} \right)$ （可分离变量方程）.

(2) 全微分方程有多种解法, 具体参见例 11.

例6 设 $f(x)$ 在 $( - \infty, + \infty)$ 上有定义， $f'(0) = 1$ ，且对任何 $x,y \in ( - \infty, + \infty)$ 恒有 $f(x + y) = e^{y}f(x) + e^{x}f(y)$ ，求 $f(x)$ .

分析 利用函数在一点导数的定义，建立一阶微分方程求解.

解 令 $x = y = 0$ 得, $f(0) = f(0) + f(0) \Rightarrow f(0) = 0$ ,

因为

$$f'(0) = \lim_{\Delta x \rightarrow 0}\frac{f(0 + \Delta x) - f(0)}{\Delta x} = \lim_{\Delta x \rightarrow 0}\frac{f(\Delta x)}{\Delta x} = 1$$

则

$$\begin{aligned}
f'(x) & = \lim_{y \rightarrow 0}\frac{f(x + y) - f(x)}{y} = \lim_{y \rightarrow 0}\frac{e^{y}f(x) + e^{x}f(y) - f(x)}{y} \\
 & = \lim_{y \rightarrow 0}\left\lbrack e^{x} \cdot \frac{f(y)}{y} + f(x) \cdot \frac{e^{y} - 1}{y} \right\rbrack = e^{x} + f(x)
\end{aligned}$$

得一阶线性微分方程

$$f'(x) - f(x) = e^{x}$$

方程的通解为

$$f(x) = e^{\int dx}\left\lbrack \int e^{x}e^{- \int dx}dx + C \right\rbrack = e^{x}\lbrack x + C\rbrack$$

评注 一阶线性微分方程 $y' + p(x)y = q(x)$ 的求解有以下三种常见的方法:

$1^{0}$ 公式法: $y = e^{- \int p(x)dx}\left\lbrack \int q(x)e^{\int p(x)dx}dx + C \right\rbrack.$

$2^{0}$ 常数变易法：先求对应齐次方程的通解 $y = Ce^{- \int p(x)dx}$ ；变动常数，设非齐次方程的解为 $y = C(x)e^{- \int p(x)dx}$ ，代入非齐次方程解得 $C(x) = \int q(x)e^{\int p(x)dx}dx + C$ ，所以 $y = e^{- \int p(x)dx}\left\lbrack \int q(x)e^{\int p(x)dx}dx + C \right\rbrack$ .

$3^{0}$ 积分因子法：方程两边乘 $e^{\int p(x)dx}$ 得 $\frac{d}{dx}\left( e^{\int p(x)dx}y \right) = q(x)e^{\int p(x)dx}$ ，两边积分得通解.

例 7 求微分方程 $y' = \frac{\cos y}{\cos y\sin 2y - x\sin y}$ 的通解.

分析 若把 $x$ 作为自变量，这不属于我们熟悉的基本方程类型。由于方程中的 $x$ 是一次的，若把 $y$ 作为自变量， $x$ 作为未知函数，它就是一阶线性微分方程。

解 $\frac{dx}{dy} = \frac{\cos y\sin 2y - x\sin y}{\cos y} = \sin 2y - x\tan y,$ 方程为 $\frac{dx}{dy} + (\tan y) \cdot x = \sin 2y,$ 其通解为

$$x = e^{\ln\cos y}\left\lbrack \int\sin 2y \cdot e^{- \ln\cos y}dy + C \right\rbrack = \cos y\lbrack C - 2\cos y\rbrack$$

评注 一阶微分方程中 $x,y$ 的地位是对等的，有时将 $x$ 视为 $y$ 的函数，则方程可变成已知的类型.

例8 设 $f(x)$ 为连续函数，解方程 $f(x) = e^{x} + e^{x}\int_{0}^{x}\left\lbrack f(t) \right\rbrack^{2}dt.$

分析 积分方程，两边求导化为微分方程. 同时要注意利用方程确定定解条件.

解 由 $f(x)$ 连续知右端函数可导，方程两边求导得

$$f'(x) = e^{x} + e^{x}\int_{0}^{x}\lbrack f(t)\rbrack^{2}dt + e^{x}\lbrack f(x)\rbrack^{2}$$

再把原方程代入得 $f'(x) = f(x) + e^{x}\lbrack f(x)\rbrack^{2}$ ，这是伯努利（Bernoulli）方程.

两边除以 $f^{2}(x)$ 得

$$\frac{f'(x)}{f^{2}(x)} - \frac{1}{f(x)} = e^{x}$$

令 $u = \frac{1}{f(x)}$ ，方程化为 $u' + u = - e^{x}$ （一阶线性）

解出

$u(x) = Ce^{- x} - \frac{1}{2}e^{x},$ 即 $f(x) = \frac{1}{Ce^{- x} - \frac{1}{2}e^{x}}.$

由原方程知 $f(0) = 1$ ，代入上式得 $C = \frac{3}{2}$ ，所以 $f(x) = \frac{2}{3e^{- x} - e^{x}}$ .

评注（1）伯努利（Bernoulli）方程 $\frac{dy}{dx} + p(x)y = q(x)y^{n}(n \neq 0,1)$ 的求解方法是：方程两边除以 $y^{n}$ ，凑微分得 $\frac{1}{1 - n} \cdot \frac{dy^{1 - n}}{dx} + p(x)y^{1 - n} = q(x)$ ，这是关于 $y^{1 - n}$ 的一阶线性微分方程.

（2）若方程中含有未知函数的积分，常采用方程两边求导去掉积分号，化为微分方程求解。积分方程通常是定解问题，要留意用方程确定定解条件。

例9 设 $F(x) = f(x)g(x)$ ，其中函数 $f(x)$ ， $g(x)$ 在 $( - \infty, + \infty)$ 内满足条件： $f'(x) = g(x)$ ， $g'(x) = f(x)$ 且 $f(0) = 0$ ， $f(x) + g(x) = 2e^{x}$ ，求 $F(x)$ 的表达式.

分析 应先建立 $F(x)$ 所满足的微分方程. 为此, 只需对 $F(x)$ 求导, 再将其余部分用 $F(x)$ 表示即可.

解 由已知，在 $F(x) = f(x)g(x)$ 两边求导数，得

$$\begin{aligned}
F'(x) & = f'(x)g(x) + f(x)g'(x) = g^{2}(x) + f^{2}(x) \\
 & = \lbrack f(x) + g(x)\rbrack^{2} - 2f(x)g(x) = (2e^{x})^{2} - 2F(x)
\end{aligned}$$

即有方程

$$F'(x) + 2F(x) = 4e^{2x}$$

其通解为

$$F(x) = e^{- \int 2dx}\left\lbrack \int 4e^{2x} \cdot e^{\int 2dx}dx + C \right\rbrack = e^{2x} + Ce^{- 2x}$$

将 $F(0) = f(0)g(0) = 0$ 代入上式，得 $C = - 1$ ，故 $F(x) = e^{2x} - e^{- 2x}$

例10 设 $f(x)$ 在 $( - \infty, + \infty)$ 连续且有界，又设 $\int_{- \infty}^{0}e^{x}f(x)dx$ 收敛. 求证：

（1）方程 $y' + y = f(x)$ 只有一个解在 $( - \infty, + \infty)$ 有界.

(2) 若又有 $f(x)$ 以 T 为周期，则上述方程只有一个解是以 T 为周期的.

分析 这是一阶线性常系数微分方程的特解问题. 可先设出其解, 导出它的表达式. 再验证条件. 也可先求出通解, 再由题设条件确定常数.

证明 （1）方法 1 设 $y(x)$ 是所给方程的有界解. 方程两边乘以积分因子 $e^{\int dx} = e^{x}$ ，得 $(e^{x}y)' = e^{x}f(x)$ .

由于 $\int_{- \infty}^{0}e^{x}f(x)dx$ 收敛，将上式两边从 $- \infty$ 到 $x$ 积分，并注意到 $\lim_{x \rightarrow - \infty}(e^{x}y(x)) = 0$ ，得

$$e^{x}y = \int_{- \infty}^{x}e^{t}f(t)dt,\text{即}y = e^{- x}\int_{- \infty}^{x}e^{t}f(t)dt$$

易验证:

$1^{0}y' = e^{- x} \cdot e^{x}f(x) - e^{- x}\int_{- \infty}^{x}e^{t}f(t)dt = f(x) - y$ ，即 $y' + y = f(x)$ .

$2^{0} \mid y(x) \mid = \left| e^{- x}\int_{- \infty}^{x}e^{t}f(t)dt \right| \leq e^{- x}\int_{- \infty}^{x}e^{t}Mdt = M$ ，其中 $|f(x)| \leq M(x \in ( - \infty, + \infty))$

这就证明了 $y = e^{- x}\int_{- \infty}^{x}e^{t}f(t)dt$ 是所给方程的唯一有界解.

方法 2 先求所给方程的通解，只能定出一个常数，使之成为 $( - \infty, + \infty)$ 上的有界解.

由通解公式得所给方程的全部解为

$$y = e^{- x}\left\lbrack \int_{0}^{x}e^{t}f(t)dt + C \right\rbrack$$

对任一常数 C，当 $x \in \lbrack 0, + \infty)$ 时，有

$$|y(x)| \leq e^{- x}\left\lbrack \int_{0}^{x}e^{t}Mdt + |C| \right\rbrack = e^{- x}\left( M\left( e^{x} - 1 \right) + |C| \right) \leq M + |C|(\text{有界})$$

当 $x \in ( - \infty,0\rbrack$ 时，如果 $\int_{0}^{- \infty}e^{t}f(t)dt + C \neq 0$ ，即 $C \neq \int_{- \infty}^{0}e^{t}f(t)dt$ ，就有

$$\lim_{x \rightarrow - \infty}y(x) = \lim_{x \rightarrow - \infty}e^{- x}\left\lbrack \int_{0}^{x}e^{t}f(t)dt + C \right\rbrack = \infty$$

所以只有当 $C = \int_{- \infty}^{0}e^{t}f(t)dt$ 时，对应解 $y = e^{- x}\int_{- \infty}^{x}e^{t}f(t)dt\overset{\text{记}}{=}y^{*}$ 在 $( - \infty,0\rbrack$ 才有界.

综上，方程有且仅有一个解 $y^{*} = e^{- x}\int_{- \infty}^{x}e^{t}f(t)dt$ 在 $( - \infty, + \infty)$ 有界.

(2) 若 $y(x)$ 是所给方程的以 $T$ 为周期的解, 则它必是有界的, 故只可能是 $y^{*}$ .

下面验证如果 $f(x)$ 以 T 为周期，则 $y^{*}$ 也以 T 为周期.

由于

$$\begin{aligned}
y^{*}(x + T) & = e^{- (x + T)}\int_{- \infty}^{x + T}e^{t}f(t)dt = e^{- x}\int_{- \infty}^{x + T}e^{t - T}f(t)dt \\
 & = e^{- x}\int_{- \infty}^{x}e^{u}f(u + T)du = e^{- x}\int_{- \infty}^{x}e^{u}f(u)du = y^{*}(x)
\end{aligned}$$

由 $y^{*}(x)$ 的唯一性知原方程只有一个以 T 为周期的解.

评注 这是求微分方程满足某种性质（如有界性、周期性等）的特解，不是初值问题. 解决这类问题常用的两种方法是:

$1^{0}$ 先设出解具有这种性质，然后由方程导出这种解的表达式，再加以验证.

$2^{0}$ 先求出方程的通解，再根据题设条件确定其常数值.

例11 已知方程 $(6y + x^{2}y^{2})dx + (8x + x^{3}y)dy = 0$ 的两边乘以 $y^{3}f(x)$ 后便成为全微分方程，试求出可导函数 $f(x)$ ，并解此微分方程.

分析 $Pdx + Qdy = 0$ 是全微分方程的充要条件是 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ ，由此可求得 $f(x)$ 。

解 记 $P(x,y) = (6y^{4} + x^{2}y^{5})f(x)$ , $Q(x,y) = (8xy^{3} + x^{3}y^{4})f(x)$ , 由 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ 得

$$(8y^{3} + 3x^{2}y^{4})f(x) + (8xy^{3} + x^{3}y^{4})f'(x) = (24y^{3} + 5x^{2}y^{4})f(x)$$

化简为 $xf'(x) = 2f(x)$ ，解得 $f(x) = Cx^{2}$ ，且全微分方程为

$$(6y^{4} + x^{2}y^{5})x^{2}dx + (8xy^{3} + x^{3}y^{4})x^{2}dy = 0$$

全微分方程求解有以下几种常见的方法:

$1^{0}$ 曲线积分法

$$\begin{aligned}
u(x,y) & = \int_{(0,0)}^{(x,y)}(6y^{4} + x^{2}y^{5})x^{2}dx + (8xy^{3} + x^{3}y^{4})x^{2}dy \\
 & = \int_{0}^{x}0dx + \int_{0}^{y}(8xy^{3} + x^{3}y^{4})x^{2}dy = 2x^{3}y^{4} + \frac{1}{5}x^{5}y^{5}
\end{aligned}$$

故微分方程的通解为 $10x^{3}y^{4} + x^{5}y^{5} = C$

$2^{0}$ 凑微分法

由于

$$\begin{matrix}
(6y^{4} + x^{2}y^{5})x^{2}dx + (8xy^{3} + x^{3}y^{4})x^{2}dy \\
 = (6x^{2}y^{4}dx + 8x^{3}y^{3}dy) + (x^{4}y^{5}dx + x^{5}y^{4}dy) \\
 = 2d(x^{3}y^{4}) + \frac{1}{5}d(x^{5}y^{5}) = d(2x^{3}y^{4} + \frac{1}{5}x^{5}y^{5}) \\
2x^{3}y^{4} + \frac{1}{5}x^{5}y^{5} = C.
\end{matrix}$$

得方程的通解

$3^{0}$ 偏积分法

设原函数为 $u(x,y)$ ，则有

$$\frac{\partial u}{\partial x} = (6y^{4} + x^{2}y^{5})x^{2}$$

$$\frac{\partial u}{\partial y} = (8xy^{3} + x^{3}y^{4})x^{2}$$

①式对 $x$ 积分得

$$u = 2y^{4}x^{3} + \frac{1}{5}x^{5}y^{5} + \varphi(y) \Rightarrow \frac{\partial u}{\partial y} = 8y^{3}x^{3} + x^{5}y^{4} + \varphi'(y)$$

比较②、③两式得 $\varphi'(y) = 0 \Rightarrow \varphi(y) = C$ ，得方程的通解 $2x^{3}y^{4} + \frac{1}{5}x^{5}y^{5} = C$

例 12 设 S 是以 L 为边界的光滑曲面，试求可微函数 $\varphi(x)$ 使曲面积分

$$\iint_{S}^{}\left( 1 - x^{2} \right)\varphi(x)dydz + 4xy\varphi(x)dzdx + 4xzdxdy$$

与曲面 S 的形状无关.

分析 若曲面积分与曲面的形状无关，则任意闭曲面上的积分为 0，利用高斯公式得到三重积分的恒等式，可得到对应的微分方程.

解 以 L 为边界任作两个光滑曲面 $S_{1}$ ， $S_{2}$ ，它们的法向量指向同一侧，由题意有 $\iint_{S_{1}}^{} = \iint_{S_{2}}^{}$ 。记 $S^{*}$ 为 $S_{1}$ 与 $S_{2}$ 所围成的闭曲面，取外侧，所围立体为 $\Omega$ ，则 $\iint_{S^{*}}^{} = \iint_{S_{1}}^{} + \iint_{S_{2}^{-}}^{} = 0$ 。

由高斯公式得

$$\iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV = 0$$

由 $\Omega$ 的任意性得

$$\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} = 0 \Rightarrow - 2x\varphi(x) + \left( 1 - x^{2} \right)\varphi'(x) + 4x\varphi(x) + 4x = 0$$

即 $\varphi'(x) + \frac{2x}{1 - x^{2}}\varphi(x) = - \frac{4x}{1 - x^{2}}$ ，解出 $\varphi(x) = - Cx^{2} + C - 2$ .

评注 利用曲线积分与路径无关，曲面积分与曲面形状无关等条件可建立微分方程，确定被积式中的某些未知函数.

例 13 设级数 $\frac{x^{4}}{2 \cdot 4} + \frac{x^{6}}{2 \cdot 4 \cdot 6} + \frac{x^{8}}{2 \cdot 4 \cdot 6 \cdot 8} + \cdots( - \infty < x < + \infty)$ 的和函数为 $S(x)$ . 求 $S(x)$ 的表达式.

分析 对 $S(x)$ 求导，找出 $S'(x)$ 与 $S(x)$ 的关系，也就是找到 $S(x)$ 所满足的微分方程，解方程可得 $S(x)$ 的表达式.

解 （1） $S(x) = \frac{x^{4}}{2 \cdot 4} + \frac{x^{6}}{2 \cdot 4 \cdot 6} + \frac{x^{8}}{2 \cdot 4 \cdot 6 \cdot 8} + \cdots$ ，易见 $S(0) = 0$ ，

$$S'(x) = \frac{x^{3}}{2} + \frac{x^{5}}{2 \cdot 4} + \frac{x^{7}}{2 \cdot 4 \cdot 6} + \ldots = x\left( \frac{x^{2}}{2} + \frac{x^{4}}{2 \cdot 4} + \frac{x^{6}}{2 \cdot 4 \cdot 6} + \ldots \right) = x\left\lbrack \frac{x^{2}}{2} + S(x) \right\rbrack$$

因此 $S(x)$ 是初值问题 $\left\{ \begin{aligned}
y' & = xy + \frac{x^{3}}{2} \\
y(0) & = 0
\end{aligned} \right.\$ 的解.

方程的通解为

$$y = e^{\int xdx}\left\lbrack \int\frac{x^{3}}{2}e^{- \int xdx}dx + C \right\rbrack = - \frac{x^{2}}{2} - 1 + Ce^{\frac{x^{2}}{2}}$$

由初始条件 $y(0) = 0$ ，得 C=1。故 $S(x) = - \frac{x^{2}}{2} + e^{\frac{x^{2}}{2}} - 1$ 。

评注 若幂级数的系数为分式，且分母为阶乘形式时，其和函数通常会满足某个微分方程（不一定是一阶方程），找到对应的微分方程是求解的关键.

例14 考虑 $x$ 的两个可微的且不恒为零的函数，使得它们之商的导数等于它们的导数之商. 如果已知其中一个函数，试求出另一个函数的表达式，并给出这样两个具体函数的例子.
chars=11658 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第6章 多元向量值函数积分学 | part=9/11
$$y = \left( C_{1} + C_{2}x \right)e^{- ax} + \frac{1}{b^{2} + 2ab + a^{2}}e^{bx}$$

（2）当 $b = - a$ 时， $\lambda = b$ 是二重特征根，设非齐次方程的特解为 $y^{*} = Bx^{2}e^{bx}$ ，代入方程得 $B = \frac{1}{2}$ ，所以原非齐次方程通解为

$$y = \left( C_{1} + C_{2}x \right)e^{- ax} + \frac{1}{2}x^{2}e^{- ax}$$

评注 当方程中含有字母常数时，需留意它对特征根的影响，从而会影响到齐次方程的通解与非齐次方程的特解.

例 23 解方程 $y'' - 3y' + 2y = 2e^{- x}\cos x + e^{2x}(4x + 5)$ .

分析 方程右端非齐次项是两个不同类型的函数之和，要利用解的叠加原理分别求特解，两特解之和就是原方程的特解.

解 特征方程为 $r^{2} - 3r + 2 = 0$ ，两个特征根分别为 $r_{1} = 2,r_{2} = 1$ . 对应的齐次方程通解为 $Y = C_{1}e^{x} + C_{2}e^{2x}$ .

为求非齐次方程的一个特解，将原方程分解成两个方程

$$y^{''} - 3y' + 2y = 2e^{- x}\cos x\quad(1);\quad y^{''} - 3y' + 2y = e^{2x}(4x + 5)$$

对方程①， $\lambda + i\omega = - 1 + i$ 不是特征根，设方程的特解为 $y_{1} = e^{- x}(A\cos x + B\sin x)$ ，带入原方程可以求得 $A = \frac{1}{5}$ ， $B = - \frac{1}{5}$ ，即 $y_{1} = \frac{1}{5}e^{- x}(\cos x - \sin x)$ .

对方程②， $\lambda = 2$ 是单特征根，设方程特解为 $y_{2} = e^{2x}x(ax + b)$ ，带入原方程可以求得 $a = 2,b = 1$ ，即 $y_{2} = e^{2x}(2x^{2} + x)$ .

则 $y_{1} + y_{2}$ 是原方程的一个特解，得原方程的通解为

$$y = C_{1}e^{x} + C_{2}e^{2x} + \frac{1}{5}e^{- x}(\cos x - \sin x) + e^{2x}(2x^{2} + x)$$

评注 非齐次线性微分方程解的叠加原理:

设 $y_{1}$ 与 $y_{2}$ 分别为方程 $y'' + P(x)y' + Q(x)y = f_{1}(x)$ 与 $y'' + P(x)y' + Q(x)y = f_{2}(x)$ 的解，则 $y_{1} + y_{2}$ 就是方程 $y'' + P(x)y' + Q(x)y = f_{1}(x) + f_{2}(x)$ 的解.

例24 求 $y'' + 2y' - 3y = f(x)$ 满足 $y(0) = 0,y'(0) = 1$ 的特解，其中 $f(x) = \left\{ \begin{matrix}
x + 1, & x \geq 0 \\
e^{x}, & x < 0
\end{matrix} \right.\$ .

分析 由于自由项 $f(x)$ 是一个分段函数，所以求解方程时要分段进行.

解 易求得方程的通解为

$$y = \left\{ \begin{matrix}
C_{1}e^{- 3x} + C_{2}e^{x} - \frac{1}{3}x - \frac{5}{9},x \geq 0 \\
C_{3}e^{- 3x} + C_{4}e^{x} + \frac{1}{4}xe^{x},\quad x < 0
\end{matrix} \right.\ $$

在 $x = 0$ 点 $y$ 应连续可微，且满足初值答件，则有 $\left\{ \begin{matrix}
y( + 0) = y( - 0) = 0 \\
y_{-}'(0) = y_{+}'(0) = 1
\end{matrix} \right.\$ .

$$\text{由}\left\{ \begin{matrix}
C_{1} + C_{2} - \frac{5}{9} = C_{3} + C_{4} = 0 \\
 - 3C_{1} + C_{2} - \frac{1}{3} = - 3C_{3} + C_{4} + \frac{1}{4} = 1
\end{matrix} \right.\ $$

解出 $C_{1} = - \frac{7}{36},C_{2} = \frac{3}{4},C_{3} = - \frac{3}{16},C_{4} = \frac{3}{16}$ ，所以所求特解为

$$y = \left\{ \begin{matrix}
 - \frac{7}{36}e^{- 3x} + \frac{3}{4}e^{x} - \frac{1}{3}x - \frac{5}{9}, & x \geq 0 \\
 - \frac{3}{16}e^{- 3x} + \frac{3}{16}e^{x} + \frac{1}{4}xe^{x}, & x < 0
\end{matrix} \right.\ $$

评注 由于自由项函数在分段点两侧的表达式不同，对应的方程也就不同，所以对应齐次方程通解中的常数要用不同的字母表示，同时未知函数在分段点连续、可导，这些常数又存在一定的关系，在确定特解时要充分利用这些信息.

例25 设 $f(x)$ 在 $( - \infty, + \infty)$ 二阶可导，且对任意 $x,y$ 有 $f^{2}(x) - f^{2}(y) = f(x + y)f(x - y)$ ，求 $f(x)$

分析 要建立微分方程，需方程两边对 $x$ 或 $y$ 求偏导. 若求一阶导数不能化简方程，可求二阶.

解 取 x = y = 0, 可得 $f(0) = 0$ ，方程两边对 x 求偏导得

$$2f(x)f'(x) = f'(x + y)f(x - y) + f(x + y)f'(x - y)$$

上式两边对 $y$ 求偏导得

$$0 = f^{''}(x + y)f(x - y) - f(x + y)f^{''}(x - y)$$

令 $u = x + y,v = x - y$ 得

$$f^{''}(u)f(v) = f(u)f^{''}(v) \Rightarrow \frac{f^{''}(u)}{f(u)} = \frac{f^{''}(v)}{f(v)}$$

当 $f(x) \neq 0$ , 取一点 $v_{0}$ , 使 $f(v_{0}) \neq 0$ , 令 $C = f''(v_{0})/f(v_{0})$ , 有

解得

$$f^{''}(u) - Cf(u) = 0f(u) = \left\{ \begin{matrix}
C_{1}e^{\sqrt{Cu}} + C_{2}e^{- \sqrt{Cu}}, & C > 0 \\
C_{1}u + C_{2}, & C = 0 \\
C_{2}\cos\sqrt{- Cu} + C_{1}\sin\sqrt{- Cu}, & C < 0
\end{matrix} \right.\ $$

由 $f(0) = 0$ ,可得，当C\>0时， $C_{1} = - C_{2}$ ；当C=0时， $C_{2} = 0$ ；当C\<0时， $C_{2} = 0$ .

所以 $f(u) = \left\{ \begin{aligned}
C_{1}(e^{\sqrt{C}x} - e^{- \sqrt{C}x}), & C > 0 \\
C_{1}x, & C = 0 \\
C_{1}\sin\sqrt{- C}u, & C < 0
\end{aligned} \right.\$ ，其中 $C_{1}$ 为任意常数.

例 26 已知 $y_{1} = xe^{x} + e^{2x},y_{2} = xe^{x} - e^{- x},y_{3} = xe^{x} + e^{2x} - e^{- x}$ 都是某二阶线性非齐次微分方程的解，求此微分方程.

分析 由题设条件容易得到对应齐次方程的两个线性无关的解，从而可写出对应齐次微分方程。再由非齐次方程的一个特解就可确定非齐次项；也可根据线性非齐次方程解的结构写出通解，再消去通解中的任意常数得到微分方程。

解 方法1 因为 $y_{1},y_{2},y_{3}$ 是非齐次线性微分方程的解，则 $y_{3} - y_{1} = - e^{- x}$ 及 $y_{3} - y_{2} = e^{2x}$ 是对应齐次方程的解，由此可知该方程应为

$$y^{''} - y' - 2y = f(x)$$

由非齐次线性方程解的结构易知 $xe^{x}$ 也是非齐次线性方程的一个特解，代入方程得

$$f(x) = \left( xe^{x} \right)^{''} - \left( xe^{x} \right)' - 2xe^{x} = e^{x} - 2xe^{x}$$

因此所求方程为 $y'' - y' - 2y = e^{x} - 2xe^{x}$ .

方法 2 根据线性非齐次微分方程解的结构可得到其通解为

$$y = C_{1}e^{- x} + C_{2}e^{2x} + xe^{x}$$

求导得

$$y' = - C_{1}e^{- x} + 2C_{2}e^{2x} + (x + 1)e^{x}$$

$$y^{''} = C_{1}e^{- x} + 4C_{2}e^{2x} + (x + 2)e^{x}$$

从上面三式中消去 $C_{1}$ ， $C_{2}$ 即可得到所求的微分方程.

评注 如果已知微分方程的通解，求方程的常用方法是：对通解求导数（求导阶数与通解中任意常数的个数相同)，消去任意常数就可得到对应的微分方程；如果所求微分方程是线性的，也可根据解的结构来确定方程中的待定系数或待定函数.

例 27 设 $y'' + p(x)y' = f(x)$ 有一个特解为 $\frac{1}{x}$ ，对应的齐次方程有一个特解为 $x^{2}$ ，求该方程的通解.

分析 由所给的两个解可定出方程中的函数 $p(x)$ 与 $f(x)$ ；要求方程的通解，只需再找出对应齐次方程的一个特解.

解 由题设可得： $\left\{ \begin{aligned}
 & 2 + p(x)2x = 0 \\
 & \frac{2}{x^{3}} + p(x)\left( - \frac{1}{x^{2}} \right) = f(x)
\end{aligned} \right.\$ ，解此方程组，得

$$p(x) = - \frac{1}{x},\quad f(x) = \frac{3}{x^{3}}.$$

原方程为 $y'' - \frac{1}{x}y' = \frac{3}{x^{3}}$ . 显见 $y_{1} = 1$ , $y_{2} = x^{2}$ 是对应齐次方程的两个线性无关的特解，方程的通解为

$$y = C_{1} + C_{2}x^{2} + \frac{1}{x}.$$

评注 若对应的齐次方程是非常系数的，则不能用特征方程法求特解。如果另一个特解不易直接看出，则可用常数变易法计算（令另一特解为 $y = C(x)x^{2}$ ，代入齐次方程确定 $C(x)$ ）；另一方面该齐次微分方程也是不显含 $y$ 的可降阶方程；还可将其变形为欧拉方程，这些都是容易求解的。

例 28 将方程 $y'' + (x + e^{2y})y'^{3} = 0$ 中的 x 看成函数，y 看成自变量，试变换该方程并求此方程的解. 分析 由反函数的求导法则算出 $y'$ 与 $y''$ 代入方程即可.

解 $\frac{dy}{dx} = \frac{1}{\frac{dx}{dy}},\frac{d^{2}y}{{dx}^{2}} = \frac{d}{dy}\left( \frac{1}{\frac{dx}{dy}} \right) \cdot \frac{dy}{dx} = \frac{- \frac{d^{2}x}{{dy}^{2}}}{\left( \frac{dx}{dy} \right)^{2}} \cdot \frac{1}{\frac{dx}{dy}} = \frac{- x''}{x'^{3}}$ ，代入原方程得 $x'' - x = e^{2y}$ ，

易求得该方程的通解为 $x = C_{1}e^{y} + C_{2}e^{- y} + \frac{1}{3}e^{2y}$ .

例29 设 $u = u(\sqrt{x^{2} + y^{2}})$ 具有连续二阶偏导数，且满足 $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} - \frac{1}{x} \cdot \frac{\partial u}{\partial x} + u = x^{2} + y^{2}$ ，试求函数 $u$ 的表达式.

分析 设 $r = \sqrt{x^{2} + y^{2}}$ ，则 $u = u(r)$ 是一元函数。故只需按复合函数求导的链式法则分别求出 $\frac{\partial u}{\partial x},\frac{\partial^{2}u}{\partial x^{2}},\frac{\partial^{2}u}{\partial y^{2}}$ 代入方程，将方程化为常微分方程求解。

解 令 $r = \sqrt{x^{2} + y^{2}}$ ，则

$$\frac{\partial u}{\partial x} = \frac{du}{dr} \cdot \frac{\partial r}{\partial x} = \frac{x}{r} \cdot \frac{du}{dr},\quad\frac{\partial u^{2}}{\partial x^{2}} = \frac{x^{2}}{r^{2}} \cdot \frac{du^{2}}{dr^{2}} + \frac{1}{r} \cdot \frac{du}{dr} - \frac{x^{2}}{r^{3}} \cdot \frac{du}{dr}$$

同理 $\frac{\partial^{2}u}{\partial y^{2}} = \frac{y^{2}}{r^{2}} \cdot \frac{d^{2}u}{dr^{2}} + \frac{1}{r} \cdot \frac{du}{dr} - \frac{y^{2}}{r^{3}} \cdot \frac{du}{dr}$ ．代入原方程，即得

$$\frac{d^{2}u}{dr^{2}} + u = r^{2}$$

再解此二阶常系数线性非齐次微分方程，得其通解为 $u = C_{1}\cos r + C_{2}\sin r + r^{2} - 2$ ，

故函数 u 的表达式为 $u = C_{1}\cos\sqrt{x^{2} + y^{2}} + C_{2}\sin\sqrt{x^{2} + y^{2}} + x^{2} + y^{2} - 2$ ，其中 $C_{1},C_{2}$ 为任意常数.

例30 设曲线积 $\oint_{L}^{}2\lbrack xf(y) + g(y)\rbrack dx + \lbrack x^{2}g(y) + 2xy^{2} - 2xf(y)\rbrack dy = 0$ ，其中， $L$ 为任一条平面曲线，求可微函数 $f(y),g(y)$ . 已知 $f(0) = - 2,g(0) = 1$ .

分析 由积分与路径无关建立微分方程，再求特解.

解 由题设，曲线积分与路径无关，于是 $\frac{\partial P}{\partial y} \equiv \frac{\partial Q}{\partial x}$ ，即有

$$2\left\lbrack xf'(y) + g'(y) \right\rbrack \equiv 2xg(y) + 2y^{2} - 2f(y)$$

由于 $x,y$ 独立，所以

$$\left\{ \begin{matrix}
f'(y) = g(y) \\
g'(y) = y^{2} - f(y)
\end{matrix} \Rightarrow f^{''}(y) + f(y) = y^{2} \right.\ $$

$$f(y) = C_{1}\cos y + C_{2}\sin y + y^{2} - 2,g(y) = f'(y) = - C_{1}\sin y + C_{2}\cos y + 2y$$

将初值条件 $f(0) = - 2$ , $g(0) = 1$ 代入，得 $\left\{ \begin{matrix}
f(y) = \sin y + y^{2} - 2 \\
g(y) = \cos y + 2y
\end{matrix} \right.\$ .

例 31 解微分方程组 $\frac{dx}{dt} = x + y - 3,\quad\frac{dy}{dt} = - 2x + 3y + 1$ ，当 t=0 时，满足条件 x=y=0

分析 对所给线性微分方程组消元，化为一个未知函数的二阶线性微分方程求解.

解 由第一个方程解出 $y$ 得

$$y = \frac{dx}{dt} - x + 3$$

两边求导得

$$\frac{dy}{dt} = \frac{d^{2}x}{dt^{2}} - \frac{dx}{dt}$$

将①，②式代入原来的第二个方程中消去y得

$$\frac{d^{2}x}{dt^{2}} - \frac{dx}{dt} = - 2x + 3\left( \frac{dx}{dt} - x + 3 \right)$$

从而

$$\frac{d^{2}x}{dt^{2}} - 4\frac{dx}{dt} + 5x = 10$$

由条件 $x(0) = y(0) = 0$ 得 $\frac{dx}{dt}|_{t = 0} = - 3$ ，方程③满足该初值的解为

$$x = e^{2t}( - 2\cos t + \sin t) + 2$$

由①式得

$$y = e^{2t}( - \cos t + 3\sin t) + 1$$

容易验证方程④及⑤为已知方程组的解.

评注 常系数线性微分方程组的求解方法之一是消元转化为高阶常系数线性微分方程求解.

例32 求 $y'' - \frac{3}{x - 1}y' - \frac{5}{(x - 1)^{2}}y = 3$ 的通解.

分析 方程两边同乘以 $(x - 1)^{2}$ ，是欧拉方程。作变换 $x - 1 = e^{t}$ 转化为常系数线性非齐次方程。

解 方程为 $(x - 1)^{2}y'' - 3(x - 1)y' - 5y = 3(x - 1)^{2}$ ，这是一个欧拉方程.

令 $x - 1 = e^{t}$ ，或 $t = \ln(x - 1)$ ,记 $D = \frac{d}{dt}$ 方程化为

$$D(D - 1)y - 3Dy - 5y = 3e^{2t} \Rightarrow D^{2}y - 4Dy - 5y = 3e^{2t}$$

方程的通解为

$$y = C_{1}e^{5t} + C_{2}e^{- t} - \frac{1}{3}e^{2t} = C_{1}(x - 1)^{5} + C_{2}\frac{1}{x - 1} - \frac{1}{3}(x - 1)^{2}$$

例33 设 $f(x,y)$ 有二阶连续偏导数， $u(r) = \int_{0}^{2\pi}f(r\cos\theta,r\sin\theta)d\theta$ ，若 $f_{11} + f_{22} = \frac{1}{r}$ ，求函数 $u(r)$ 。分析 只需对函数 $u(r)$ 求导（一至二阶），将方程 $f_{11} + f_{22} = \frac{1}{r}$ 转化为 $u(r)$ 的常微分方程求解。

解 因为 $f(x,y)$ 有二阶连续偏导数，则

$$\frac{du}{dr} = \int_{0}^{2\pi}\frac{\partial}{\partial r}f(r\cos\theta,r\sin\theta)d\theta = \int_{0}^{2\pi}\left( f_{1} \cdot \cos\theta + f_{2} \cdot \sin\theta \right)d\theta$$

$$\begin{aligned}
\frac{d^{2}u}{dr^{2}} & = \int_{0}^{2\pi}\frac{\partial^{2}}{\partial r^{2}}f(r\cos\theta,r\sin\theta)d\theta \\
 & = \int_{0}^{2\pi}(f_{11} \cdot \cos^{2}\theta + 2f_{12} \cdot \sin\theta\cos\theta + f_{22} \cdot \sin^{2}\theta)d\theta
\end{aligned}$$

又

$$\begin{aligned}
\frac{du}{dr} & = \int_{0}^{2\pi}f_{1}d\sin\theta - \int_{0}^{2\pi}f_{2}d\cos\theta \\
 & = f_{1} \cdot \sin\theta|_{0}^{2\pi} - \int_{0}^{2\pi}\lbrack f_{11}( - r\sin\theta) + f_{12} \cdot r\cos\theta\rbrack\sin\theta d\theta - \\
 & f_{2} \cdot \cos\theta|_{0}^{2\pi} + \int_{0}^{2\pi}\lbrack f_{21}( - r\sin\theta) + f_{22} \cdot r\cos\theta\rbrack\cos\theta d\theta \\
 & = \int_{0}^{2\pi}r\lbrack f_{11} \cdot \sin^{2}\theta - 2f_{12} \cdot \sin\theta\cos\theta + f_{22} \cdot \cos^{2}\theta\rbrack d\theta
\end{aligned}$$

由①，②两式可得

$$r\frac{d^{2}u}{dr^{2}} + \frac{du}{dr} = r\int_{0}^{2\pi}\left( f_{11} + f_{22} \right)d\theta = \int_{0}^{2\pi}d\theta = 2\pi$$

即有

$$r^{2}\frac{d^{2}u}{dr^{2}} + r\frac{du}{dr} = 2\pi r(\text{欧拉方程})$$

令 $t = \ln r$ ，记 $D = \frac{d}{dt}$ ，则原方程化为

$$D(D - 1)u + Du = 2\pi e^{t}\quad\text{即}\quad D^{2}u = 2\pi e^{t}$$

方程通解为

$$u = 2\pi e^{t} + C_{1}t + C_{2} = 2\pi r + C_{1}\ln r + C_{2}$$

例34 求微分方程 $y'' + y = \frac{1}{\cos x}$ 的通解

分析 这是二阶常系数线性非齐次微分方程，但自由项不属于用待定系数法的类型，所以用常数变易法求解.

解 易知对应齐次方程的通解为

\$\$ y (x) = C \_ {1} \\cos x + C \_ {2} \\sin x\\tag{①} \$\$

用常数变易法，设非齐次方程的解为 $y(x) = C_{1}(x)\cos x + C_{2}(x)\sin x$ ，则

\$\$ y \^ {\\prime} = C \_ {1} \^ {\\prime} (x) \\cos x + C \_ {2} \^ {\\prime} (x) \\sin x - C \_ {1} (x) \\sin x + C \_ {2} (x) \\cos x\\tag{②} \$\$

令 $C_{1}'(x)\cos x + C_{2}'(x)\sin x = 0$

③

将③式代入②式再求导得

\$\$ y \^ {\\prime \\prime} = - C \_ {1} \^ {\\prime} (x) \\sin x + C \_ {2} \^ {\\prime} (x) \\cos x - C \_ {1} (x) \\cos x - C \_ {2} (x) \\sin x\\tag{④} \$\$

将①、④式代入原方程得

$$- C_{1}'(x)\sin x + C_{2}'(x)\cos x = \frac{1}{\cos x}$$

方程组③，⑤联立求解得 $C_{1}'(x) = - \frac{\sin x}{\cos x}$ ， $C_{2}'(x) = 1$ ，积分得 $C_{1}(x) = \ln|\cos x| + C_{1}$ ， $C_{2}(x) = x + C_{2}$ 。所以，原方程的通解为

$$y(x) = C_{1}\cos x + C_{2}\sin x + \cos x\ln|\cos x| + x\sin x$$

评注 常数变易法求二阶线性方程 $y'' + py' + qy = f(x)$ 的步骤为:

$1^{0}$ 求对应齐次方程的通解 $y(x) = C_{1}y_{1}(x) + C_{2}y_{2}(x)$ ;

$2^{0}$ 变换常数，令 $y(x) = C_{1}(x)y_{1}(x) + C_{2}(x)y_{2}(x)$ 是非齐次方程的解，计算

$$y'(x) = C_{1}'(x)y_{1}(x) + C_{2}'(x)y_{2}(x) + C_{1}(x)y_{1}'(x) + C_{2}(x)y_{2}'(x),$$

并设 $C_{1}'(x)y_{1}(x) + C_{2}'(x)y_{2}(x) = 0$ ，再求 $y''(x)$ 。将 $y(x)$ ， $y'(x)$ ， $y''(x)$ 代入原非齐次方程得

$$C_{1}'(x)y_{1}'(x) + C_{2}'(x)y_{2}'(x) = f(x);$$

$3^{0}$ 解方程组 $\left\{ \begin{matrix}
C_{1}'(x)y_{1}(x) + C_{2}'(x)y_{2}(x) = 0 \\
C_{1}'(x)y_{1}'(x) + C_{2}'(x)y_{2}'(x) = f(x)
\end{matrix} \right.\$ ，得 $C_{1}'(x),C_{2}'(x)$ ，积分后代入 $2^{0}$ 中所设就得到非齐次方程的通解.
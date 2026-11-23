chars=11422 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第6章 多元向量值函数积分学 | part=3/11
![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId50.jpg){width="3.875in" height="3.486111111111111in"}

方法 2 $L = \overline{OA} + \overline{AB} + \overline{BC} + \overline{CD}$ ，（如图 6.5 所示）直接积分可得：

$$\text{左边} = \left( \int_{\overline{OA}}^{} + \int_{\overline{AB}}^{} + \int_{\overline{BC}}^{} + \int_{\overline{CO}}^{} \right)xe^{\sin y}dy - ye^{- \sin x}dx$$

图6.5

$$\begin{aligned}
 & = 0 + \int_{0}^{\pi}\pi e^{\sin y}dy - \int_{\pi}^{0}\pi e^{- \sin x}dx + 0 = \pi\int_{0}^{\pi}(e^{\sin x} + e^{- \sin x})dx \\
 & \text{右边} = \left( \int_{\overline{OA}}^{} + \int_{\overline{AB}}^{} + \int_{\overline{BC}}^{} + \int_{\overline{CO}}^{} \right)xe^{- \sin y}dy - ye^{\sin x}dx \\
 & = 0 + \int_{0}^{\pi}\pi e^{- \sin y}dy - \int_{\pi}^{0}\pi e^{\sin x}dx + 0 = \pi\int_{0}^{\pi}(e^{\sin x} + e^{- \sin x})dx \\
 & \quad\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx = \oint_{L}^{}xe^{- \sin y}dy - ye^{\sin x}dx
\end{aligned}$$

所以

（2）由于 $\mathbf{e}^{t} + \mathbf{e}^{- t} = \sum_{n = 0}^{\infty}\frac{t^{n}}{n!} + \sum_{n = 0}^{\infty}\frac{( - t)^{n}}{n!} = 2\sum_{n = 0}^{\infty}\frac{t^{2n}}{(2n)!} \geq 2 + t^{2}$ ，由（1）及二重积分的轮换对称性知

$$\begin{aligned}
\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx & = \iint_{D}^{}(e^{\sin y} + e^{- \sin x})dxdy = \iint_{D}^{}(e^{\sin x} + e^{- \sin x})dxdy \\
 & \geq \iint_{D}^{}(2 + \sin^{2}x)dxdy = \frac{5}{2}\pi^{2}
\end{aligned}$$

或

$$\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx = \pi\int_{0}^{\pi}\left( e^{\sin x} + e^{- \sin x} \right)dx \geq \pi\int_{0}^{\pi}(2 + \sin^{2}x)dx = \frac{5}{2}\pi^{2}$$

评注 由于本例中的积分曲线为四条直线段，不能用一个解析式表示其方程，否则也可将第二型曲线积分转化为第一型，再用积分不等式作估计.

例11 设 $f(x,y)$ 为具有二阶连续偏导数的二次齐次函数，即对任何 $x,y,t$ 成立 $f(tx,ty) = t^{2}f(x,y)$ ，设 $D$ 是由 $L:x^{2} + y^{2} = 4$ 所围成的闭区域，求证：

$$\oint_{L}^{}f(x,y)ds = \iint_{D}^{}{div}(gradf(x,y))d\sigma.$$

分析 由于 $div(gradf(x,y)) = \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}}$ ，利用格林公式，有 $\iint_{D}^{}{div}\left( gradf(x,y) \right)d\sigma$

$= \oint_{L}^{}f_{x}(x,y)dy - f_{y}(x,y)dx$ ，所以只需证明 $\oint_{L}^{}f(x,y)ds = \oint_{L}^{}f_{x}(x,y)dy - f_{y}(x,y)dx$ ，这就需要将左边第一型曲线积分化为第二型曲线积分.

证明 在方程 $f(tx,ty) = t^{2}f(x,y)$ 两边对 t 求导，并取 t=1 得

$$xf_{x}(x,y) + yf_{y}(x,y) = 2f(x,y)$$

又 $L:\left\{ \begin{matrix}
x = 2\cos\theta \\
y = 2\sin\theta
\end{matrix} \right.\$ ， $L$ 沿逆时针方向的单位切向量为

$$\mathbf{e}_{\tau} = \frac{1}{\sqrt{{\dot{x}}^{2} + {\dot{y}}^{2}}}(\dot{x},\dot{y}) = ( - \sin\theta,\cos\theta) = \frac{1}{2}( - y,x)$$

再由 $e_{\tau}\, ds = (dx,dy)$ ，可得

$$\begin{aligned}
\oint_{L}^{}f(x,y)ds & = \frac{1}{2}\oint_{L}^{}\left\lbrack xf_{x}(x,y) + yf_{y}(x,y) \right\rbrack ds = \oint_{L}^{}f_{x}(x,y)dy - f_{y}(x,y)dx \\
 & = \iint_{D}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)dxdy = \iint_{D}^{}{div}(gradf(x,y))d\sigma
\end{aligned}$$

评注 两类曲线积分的关系：设 $F = (P(x,y),Q(x,y))$ ， $\mathbf{e}_{\tau} = (\cos\theta,\sin\theta)$ 是有向曲线 $L$ 的单位切向量，则

$$\int_{L}^{}\mathbf{F} \cdot \mathbf{ds} = \int_{L}^{}\mathbf{F} \cdot \mathbf{e}_{\tau}ds\quad\text{或}\quad\int_{L}^{}Pdx + Qdy = \int_{L}^{}(P\cos\theta + Q\sin\theta)ds$$

例12 设函数 $u(x,y)$ 在有界闭区域 $D$ 上有二阶连续偏导数，且满足

$$\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D.$$

记 D 的正向边界曲线为 $\partial D,\partial D$ 的外法线向量为 n. 若当 $(x,y) \in \partial D$ 时， $u(x,y) = A$ .

（1）求曲线积分 $\oint_{\partial D}^{}u\frac{\partial u}{\partial\mathbf{n}}ds$ 的值；

(2) 证明: $u(x,y) = A,(x,y) \in D$ .

分析 由于（1）中积分涉及 $u(x,y)$ 的方向导数，且知道 $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D$ ，所以需用格林公式将曲线积分转化为 $D$ 上的二重积分；要证明（2）中的结论，只需证明在 $D$ 上有 $\frac{\partial u}{\partial x} = 0,\frac{\partial u}{\partial y} = 0$ 这需利用（1）中的结论.

证明（1）令 $n = (\cos\alpha,\cos\beta)$ ，则 $\frac{\partial u}{\partial n} = \frac{\partial u}{\partial x}\cos\alpha + \frac{\partial u}{\partial y}\cos\beta$ ， $\partial D$ 的单位切向量 $\mathbf{\tau} = ( - \cos\beta,\cos\alpha)$ 于是

$$\begin{matrix}
I = \int_{\partial D}^{}u\frac{\partial u}{\partial\mathbf{n}}ds = A\int_{\partial D}^{}\left( \frac{\partial u}{\partial x}\cos\alpha + \frac{\partial u}{\partial y}\cos\beta \right)ds \\
 = A\int_{\partial D}^{}\frac{\partial u}{\partial x}dy - \frac{\partial u}{\partial y}dx = A\iint_{D}^{}\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} \right)dxdy
\end{matrix}$$

因为 $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D$ ，所以 $I = 0$

(2) 由于

$$\begin{matrix}
I = \oint_{\partial D}^{}u\frac{\partial u}{\partial\mathbf{n}}ds = \oint_{\partial D}^{}u\frac{\partial u}{\partial x}dy - u\frac{\partial u}{\partial y}dx = \iint_{D}^{}\left\lbrack u\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} \right) + \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma \\
 = \iint_{D}^{}\left\lbrack \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma\quad\left( \because\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D \right)
\end{matrix}$$

由（1）知 $I = 0$ ，所以 $\iint_{D}^{}\left\lbrack \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma = 0.$ 由于 $\left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2}$ 是 $D$ 上的非负连续函数，

从而 $\left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} = 0$ ．于是， $\frac{\partial u}{\partial x} = 0,\frac{\partial u}{\partial y} = 0$ ．因此， $u(x,y) =$ 常数， $(x,y) \in D$ ．又因为当 $(x,y) \in \partial D$ 时， $u(x,y) = A$ ，由连续性知， $u(x,y) = A$ ， $(x,y) \in D$ ．

例13 如图6.6所示, 设 $P(x,y),Q(x,y)$ 具有连续的偏导数, 且对以任意点 $(x_{0},y_{0})$ 为圆心, 以任意正数 r 为半径的上半圆 L: $x = x_{0} + r\cos\theta,y = y_{0} + r\sin\theta(0 \leq \theta \leq \pi)$ , 恒有

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId53.jpg){width="5.291666666666667in" height="3.986111111111111in"}

图 6.6

$$\int_{L}^{}P(x,y)dx + Q(x,y)dy = 0$$

证明： $P(x,y) = 0,\frac{\partial Q(x,y)}{\partial x} \equiv 0.$

分析 只要对平面任意点 $(x_{0},y_{0})$ 证 $P(x_{0},y_{0}) = 0$ 及 $\frac{\partial Q}{\partial x}|_{(x_{0},y_{0})} = 0$ 。为此可考虑用格林公式和积分中值定理.

证明 记上半圆周 $L$ 的直径为 $AB$ ，取 $AB + L$ 为逆时针方向；记 $D$ 为 $AB + L$ 所包围的区域。由于 $\int_{L}^{}P(x,y)\, dx + Q(x,y)\, dy = 0$ ，则有

$$\begin{aligned}
 & \int_{AB}^{}P(x,y)dx + Q(x,y)dy = \oint_{AB + L}^{}P(x,y)dx + Q(x,y)dy \\
 & \underline{\underline{\text{格林公式}}}\iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy\underline{\underline{\text{积分中值定理}}}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)|_{M_{1}}\iint_{D}^{}dxdy \\
 & = \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)|_{M_{1}} \cdot \frac{\pi r^{2}}{2}\quad(\text{其中}M_{1} \in D\text{为某一点})
\end{aligned}$$

另一方面

$$\begin{aligned}
 & \int_{AB}^{}P(x,y)dx + Q(x,y)dy = \int_{x_{0} - r}^{x_{0} + r}P(x,y_{0})dx \\
 & \underline{\text{积分中值定理}}P(\xi,y_{0}) \cdot 2r(x_{0} - r < \xi < x_{0} + r)
\end{aligned}$$

于是有

$$\left. \ \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right) \right|_{M_{1}} \cdot \frac{\pi r^{2}}{2} = P(\xi,y_{0}) \cdot 2r,\text{即}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)|_{M_{1}} \cdot \frac{\pi r}{2} = 2P(\xi,y_{0})$$

命 $r \rightarrow 0$ ，两边取极限，得到 $P(x_{0},y_{0}) = 0$ ，由 $(x_{0},y_{0})$ 的任意性知 $P(x,y) = 0$ ；且

$$\lim_{r \rightarrow 0}\frac{\partial Q(x,y)}{\partial x}|_{M_{1}} = 0,\text{即}\frac{\partial Q(x,y)}{\partial x}|_{(x_{0},y_{0})} = 0$$

所以 $\frac{\partial Q(x,y)}{\partial x} \equiv 0$ .

例14 一质量为 $m$ 的彗星，在地球引力的作用下，绕以地球球心为焦点的椭圆轨道运动。已知地球质量为 $M$ ，半径为 $R$ 。在彗星运动轨道平面内，以地球中心为极点，过近地点的射线为极轴，建立极坐标系（如图6.7所示），此时彗星的轨道方程为 $\rho = \frac{\varepsilon p}{1 - \varepsilon\cos\varphi}$ ，其中常数 $\varepsilon,p$ 满足 $0 < \varepsilon < 1,\frac{\varepsilon p}{1 + \varepsilon} > R$ 。彗星在地球引力作用下，按反时针方向绕地球旋转一周时，证明：地球引力所做的功为零。

分析 只需根据万有引力定律在所建立的坐标系中写出地球引力 F 的表达式，则彗星沿其轨道曲线 L 绕地球旋转一周所做的功为 $\oint_{L}^{}F \cdot ds$ .

证明 把彗星和地球看作质点，当彗星运动到点 P 时，在平面直角坐标系中写出其表达式.

$$\mathbf{F} = \frac{GmM}{x^{2} + y^{2}}\left( \frac{- x}{\sqrt{x^{2} + y^{2}}},\frac{- y}{\sqrt{x^{2} + y^{2}}} \right) = - \frac{GmM}{(x^{2} + y^{2})^{\frac{3}{2}}}(x,y),$$

对应位移为 $\mathbf{ds} = (dx,dy)$ 的功微元为

$$dW = \mathbf{F} \cdot \mathbf{ds} = - GmM\frac{xdx + ydy}{\left( x^{2} + y^{2} \right)^{\frac{3}{2}}}$$

在地球引力作用下，彗星沿其轨道曲线 L 绕地球旋转一周所做的功为

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId56.jpg){width="5.569444444444445in" height="3.4444444444444446in"}

图6.7

$$W = - GmM\oint_{L}^{}\frac{xdx + ydy}{\left( x^{2} + y^{2} \right)^{\frac{3}{2}}}$$

由 $P = \frac{x}{(x^{2} + y^{2})^{\frac{3}{2}}},Q = \frac{y}{(x^{2} + y^{2})^{\frac{3}{2}}}$ ，可得 $\frac{\partial Q}{\partial x} = - \frac{3xy}{(x^{2} + y^{2})^{\frac{5}{2}}} = \frac{\partial P}{\partial x}$

但由于 P, Q 在 L 所围的区域内有奇点 $O(0,0)$ ，所以不能直接使用格林公式。根据分母特点，取一个以 O 为圆心，充分小的正数 $a\left( 0 < a < \frac{\varepsilon p}{1 + e} \right)$ 为半径的反时针方向的圆周

$$l:x = a\cos t,y = a\sin t,t:0 \rightarrow 2\pi.$$

则

$$W = - GmM\oint_{l}^{}\frac{xdx + ydy}{\left( x^{2} + y^{2} \right)^{\frac{3}{2}}} = - \frac{GmM}{a}\int_{0}^{2\pi}( - \cos t\sin t + \sin t\cos t)dt = 0$$

例 15 设函数 $f(x,y)$ 在全平面具有一阶连续的偏导数，且 $f(0,0) = 0,\quad\left| \frac{\partial f}{\partial x} \right| \leq 2|x - y|$ $\left| \frac{\partial f}{\partial y} \right| \leq 2|x - y|$ ，求证： $|f(5,4)| \leq 1.$

分析 因为 $f(5,4) - f(0,0) = \int_{(0,0)}^{(5,4)}df(x,y) = \int_{(0,0)}^{(5,4)}\frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy$ ，故只需证明 $\left| \int_{(0,0)}^{(5,4)}\frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy \right| \leq 1$ ，对此可取积分路径为折线段： $O(0,0) \rightarrow A(4,4) \rightarrow B(5,4)$ （如图6.8所示）.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId59.jpg){width="3.3194444444444446in" height="3.375in"}

证明 由题设条件知 $f(x,y)$ 在全平面可微，由于 $df = \frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy$ ，故曲线积分 $\int_{L}^{}\frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy$ 与路径无关.

图6.8

设 $O(0,0),A(4,4),B(5,4)$ ，由条件 $\left| \frac{\partial f}{\partial x} \right| \leq 2|x - y|$ ， $\left| \frac{\partial f}{\partial y} \right| \leq 2|x - y|$ ，在直线 $\overline{OA}$ ： $y = x$ 上， $\frac{\partial f}{\partial x} = \frac{\partial f}{\partial y} = 0$ ，所以

$$\begin{aligned}
f(5,4) - f(0,0) & = \int_{(0,0)}^{(5,4)}df(x,y) = \int_{(0,0)}^{(5,4)}\frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy \\
 & = \int_{\overline{OA}}^{}\frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy + \int_{\overline{AB}}^{}\frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy = 0 + \int_{4}^{5}\frac{\partial f(x,4)}{\partial x}dx
\end{aligned}$$

而 $f(0,0) = 0$ ，故

$$\mid f(5,4) \mid = \left| \int_{4}^{5}\frac{\partial f(x,4)}{\partial x}dx \right| \leq \int_{4}^{5}2 \mid x - 4 \mid dx = 1$$

评注 由于 $f(x,y) - f(x_{0},y_{0}) = \int_{(x_{0},y_{0})}^{(x,y)}\frac{\partial f}{\partial x}\, dx + \frac{\partial f}{\partial y}\, dy$ ，借助于对偏导数的某些估计可得到对函数值一定程度的估计.

例16 计算 $\oint_{\Gamma}^{}x^{2}yzdx + (x^{2} + y^{2})dy + (x + y + 1)dz$ ，其中 $\Gamma$ 为曲面 $x^{2} + y^{2} + z^{2} = 5$ 和 $z = x^{2} + y^{2} + 1$ 的交线，取 $\Gamma$ 的方向为面对 $z$ 轴正向看去是顺时针方向.

分析 空间曲线积分，需将曲线方程参数化，在此过程中要尽量先将曲线方程化简. 由于这里是闭曲线的积分，也可以考虑用斯托克斯公式化为曲面积分计算.
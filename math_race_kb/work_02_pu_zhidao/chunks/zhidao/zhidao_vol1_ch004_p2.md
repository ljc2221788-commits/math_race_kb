chars=11407 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 曲线积分与曲面积分 第3讲 | part=2/6
$$\oint_{L + \overline{BO}}^{} = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)d\sigma = \iint_{D}^{}xd\sigma = \int_{0}^{1}dx\int_{x^{2}}^{2 - x}xdy = \int_{0}^{1}(2x - x^{2} - x^{3})dx = \frac{5}{12}.$$

又 BO: x=0, y: $2 \rightarrow 0$ , 则

$$\int_{\overline{BO}}^{} = \int_{2}^{0}\sin ydy = \cos 2 - 1.$$

所以， $W = \frac{5}{12} - (\cos 2 - 1) = \frac{17}{12} - \cos 2.$

例3.7 设 $f(x,y)$ 为具有二阶连续偏导数的二次齐次函数，即对任何 $x,y,t$ 成立

$$f(tx,ty) = t^{2}f(x,y).$$

(1) 证明： $\left( x\frac{\partial}{\partial x} + y\frac{\partial}{\partial y} \right)^{2}f(x,y) = 2f(x,y)$ ;

(2) 设 D 是由 $L:x^{2} + y^{2} = 4$ 所围成的闭区域, 证明:

$$\oint_{L}^{}f(x,y)ds = \iint_{D}^{}{div}(gradf(x,y))d\sigma.$$

证（1）由方程 $f(tx,ty) = t^{2}f(x,y)$ 两边对 $t$ 求导数得

$$xf_{1}'(tx,ty) + yf_{2}'(tx,ty) = 2tf(x,y),$$

继续对 $t$ 求导数得

$$x\left\lbrack xf_{11}^{''}(tx,ty) + yf_{12}^{''}(tx,ty) \right\rbrack + y\left\lbrack xf_{21}^{''}(tx,ty) + yf_{22}^{''}(tx,ty) \right\rbrack = 2f(x,y).$$

有

$$\begin{aligned}
 & tx\left\lbrack txf_{11}^{''}(tx,ty) + tyf_{12}^{''}(tx,ty) \right\rbrack + ty\left\lbrack txf_{21}^{''}(tx,ty) + tyf_{22}^{''}(tx,ty) \right\rbrack \\
 & = 2t^{2}f(x,y) = 2f(tx,ty),
\end{aligned}$$

由此得

$$x^{2}f_{xx}^{''}(x,y) + 2xyf_{xy}^{''}(x,y) + y^{2}f_{yy}^{''}(x,y) = 2f(x,y),$$

即结论成立.

(2) 由式 $xf_{1}'(tx,ty) + yf_{2}'(tx,ty) = 2tf(x,y)$ 得

$$txf_{1}'(tx,ty) + tyf_{2}'(tx,ty) = 2t^{2}f(x,y),$$

即

$$xf_{x}'(x,y) + yf_{y}'(x,y) = 2f(x,y).$$

又 $div(gradf(x,y)) = \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}}$ 故

$$\begin{aligned}
\oint_{L}^{}f(x,y)ds & = \frac{1}{2}\oint_{L}^{}\lbrack xf_{x}'(x,y) + yf_{y}'(x,y)\rbrack ds \\
 & = \oint_{L}^{}\lbrack f_{x}'(x,y),f_{y}'(x,y)\rbrack \cdot n^{0}ds \\
 & = \iint_{D}^{}\left( \frac{\partial f_{x}'}{\partial x} + \frac{\partial f_{y}'}{\partial y} \right)d\sigma = \iint_{D}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)d\sigma \\
 & = \iint_{D}^{}{div}(gradf(x,y))d\sigma.
\end{aligned}$$

注 设 $L$ 是光滑或分段光滑正向闭曲线, 其所围成的闭区域为 $D$ , 函数 $P(x,y),Q(x,y)$ 在闭区域 $D$ 上有一阶连续偏导数, $\mathbf{\tau}$ 是其沿 $L$ 正向的单位切线向量, $\mathbf{n}$ 为单位外法线向量, 记 $\mathbf{v} = \lbrack P,Q\rbrack$ , 则有如下两种形式的格林公式.

(1) 环量格林公式

$$\oint_{L}^{}\mathbf{v} \cdot \mathbf{\tau}ds = \oint_{L}^{}Pdx + Qdy = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)d\sigma.$$

(2) 流量格林公式

$$\oint_{L}^{}\mathbf{v} \cdot \mathbf{n}ds = \oint_{L}^{} - Qdx + Pdy = \iint_{D}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} \right)d\sigma.$$

环量格林公式可以看作是斯托克斯公式在二维情形的特例,流量格林公式可以看作是高斯公式在二维情形的特例.

例3.8 已知函数 $f(x,y,z) = \left\{ \begin{matrix}
x^{2} + y^{2}, & z \geq x^{2} + y^{2}, \\
0, & z < x^{2} + y^{2},
\end{matrix} \right.\$ 计算曲面积分 $\iint_{\Sigma}^{}f(x,y,z)dS,$ 其中 $\Sigma$ 是球面 $x^{2} + y^{2} + z^{2} = 2.$

解 球面 $\Sigma:x^{2} + y^{2} + z^{2} = 2$ 与抛物面 $z = x^{2} + y^{2}$ 的交线为 $\left\{ \begin{matrix}
x^{2} + y^{2} = 1, \\
z = 1,
\end{matrix} \right.\$ $\Sigma$ 夹在抛物面内的部分记作 $\Sigma_{1}:z = \sqrt{2 - x^{2} - y^{2}},(x,y) \in D:x^{2} + y^{2} \leq 1$ . 则

$$dS = \sqrt{1 + \left( \frac{\partial z}{\partial x} \right)^{2} + \left( \frac{\partial z}{\partial x} \right)^{2}}d\sigma = \frac{\sqrt{2}}{\sqrt{2 - x^{2} - y^{2}}}d\sigma,$$

于是

$$\begin{aligned}
 & \iint_{\Sigma}^{}f(x,y,z)dS = \iint_{\Sigma_{1}}^{}(x^{2} + y^{2})dS = \iint_{D}^{}(x^{2} + y^{2})\frac{\sqrt{2}}{\sqrt{2 - x^{2} - y^{2}}}d\sigma \\
 & \quad\quad = \int_{0}^{2\pi}d\theta\int_{0}^{1}\frac{\sqrt{2}r^{2}}{\sqrt{2 - r^{2}}}rdr = 8\pi\int_{0}^{\frac{\pi}{4}}\sin^{3}tdt = \frac{2}{3}\pi(8 - 5\sqrt{2}).
\end{aligned}$$

例3.9 计算曲面积分

$$I = \iint_{\Sigma}^{}(y^{2} - 2y)dzdx + (z + 1)^{2}dxdy,$$

其中， $\Sigma$ 为曲面 $z = x^{2} + y^{2}$ 被平面 $z = 1$ 与 $z = 2$ 截下的那部分的外侧.

解 记 $P = 0,Q = y^{2} - 2y,R = (z + 1)^{2}$ ，则 $\frac{\partial P}{\partial x} = 0,\frac{\partial Q}{\partial y} = 2y - 2,\frac{\partial R}{\partial z} = 2(z + 1)$ ，补面 $\Sigma_{1}:z = 1(x^{2} + y^{2} \leq 1)$ ，下侧； $\Sigma_{2}:z = 2(x^{2} + y^{2} \leq 2)$ ，上侧。由高斯公式知

$$\begin{matrix}
I_{0} = \iint_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{}(y^{2} - 2y)dzdx + (z + 1)^{2}dxdy \\
 = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV = \iiint_{\Omega}^{}(2y + 2z)dV.
\end{matrix}$$

由对称性知， $\iiint_{\Omega}^{}ydV = 0$ ，且利用截面法得

$$\iiint_{\Omega}^{}zdV = \int_{1}^{2}zdz\iint_{D_{z},x^{2} + y^{2} \leq z}^{}d\sigma = \pi\int_{1}^{2}z^{2}dz = \frac{7}{3}\pi,$$

故

$$∯_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{} = \frac{14}{3}\pi.$$

又

$$I_{1} = \iint_{\Sigma_{1}}^{}(y^{2} - 2y)dzdx + (z + 1)^{2}dxdy = \iint_{\Sigma_{1}}^{}4dxdy = - \iint_{D}^{}4dxdy = - 4\pi,$$

$$I_{2} = \iint_{\Sigma_{2}}^{}(y^{2} - 2y)dzdx + (z + 1)^{2}dxdy = \iint_{\Sigma_{2}}^{}9dxdy = \iint_{D}^{}9dxdy = 18\pi,$$

所以， $I = I_{0} - I_{1} - I_{2} = \frac{14}{3}\pi - ( - 4\pi) - 18\pi = - \frac{28}{3}\pi.$

例3.10 计算 $\oint_{L}^{}(y^{2} + z^{2})dx + (z^{2} + x^{2})dy + (x^{2} + y^{2})dz$ ，其中 $L$ 是上半球面 $x^{2} + y^{2} + z^{2} = 2bx(z \geq 0)$ 与柱面 $x^{2} + y^{2} = 2ax(0 < a < b)$ 的交线， $L$ 的方向规定为从 $z$ 轴正向看是逆时针。

解 由斯托克斯公式知

$$\begin{matrix}
I = \iint_{\Sigma}^{}\left| \begin{matrix}
dydz & dzdx & dxdy \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
y^{2} + z^{2} & z^{2} + x^{2} & x^{2} + y^{2}
\end{matrix} \right| \\
 = \iint_{\Sigma}^{}(y - z)dydz + (z - x)dzdx + (x - y)dxdy,
\end{matrix}$$

其中， $\Sigma$ 为上半球面的一部分： $x^{2} + y^{2} + z^{2} = 2bx,z \geq 0,(x,y) \in D:x^{2} + y^{2} \leq 2ax$ ，它的法向量为

$$\mathbf{n} = \left\lbrack \cos\alpha,\cos\beta,\cos\gamma \right\rbrack = \left\lbrack \frac{x - b}{b},\frac{y}{b},\frac{z}{b} \right\rbrack,$$

$$I = 2\iint_{\Sigma}^{}\left\lbrack \frac{x - b}{b}(y - z) + \frac{y}{b}(z - x) + \frac{z}{b}(x - y) \right\rbrack dS = 2\iint_{\Sigma}^{}(z - y)dS.$$

由于曲面关于 $xOz$ 面对称，故 $\iint_{\Sigma}^{}y\, dS = 0$ ，故

$$I = 2\iint_{\Sigma}^{}zdS = 2\iint_{\Sigma}^{}\frac{z}{\cos\gamma}dxdy = 2\iint_{\Sigma}^{}bdxdy = 2b\iint_{D}^{}d\sigma = 2\pi a^{2}b.$$

例3.11 计算 $\oint_{L}^{}\frac{(x - y)dx + (x + 4y)dy}{x^{2} + 4y^{2}}$ ，其中 $L$ 为不通过原点 $O(0,0)$ 的简单光滑闭曲线， $L$ 为逆时针方向。

解 记 $P = \frac{x - y}{x^{2} + 4y^{2}},Q = \frac{x + 4y}{x^{2} + 4y^{2}}$ , 则 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y} = \frac{4y^{2} - x^{2} - 8xy}{(x^{2} + 4y^{2})^{2}}$ .

(1) 当 L 包含原点时, 由格林公式, 得

$I = \oint_{L}^{}P\, dx + Q\, dy = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)\, d\sigma = 0,$ 其中 $D$ 为 $L$ 所包含的闭区域.

(2) 当 L 包含原点时, P, Q, $\frac{\partial P}{\partial y}$ 与 $\frac{\partial Q}{\partial x}$ 在 (0,0) 点不连续, 不满足格林公式条件. 为此, 作一充分小的椭圆

$$L_{\epsilon}:x = \varepsilon cos\theta,\quad y = \frac{1}{2}\varepsilon sin\theta,\quad\theta:2\pi \rightarrow 0,$$

$L_{\epsilon}$ 为顺时针方向， $L$ 与 $L_{\epsilon}$ 所围闭区域记为 $D_{1}$ ，则

$$\oint_{L + L_{\epsilon}}^{}Pdx + Qdy = \iint_{D_{1}}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)d\sigma = 0.$$

于是

$$\begin{matrix}
I = 0 - \oint_{L_{\varepsilon}}^{}Pdx + Qdy \\
 = 0 - \int_{2\pi}^{0}\frac{\left( \varepsilon\cos\theta - \frac{1}{2}\varepsilon\sin\theta \right) \cdot ( - \varepsilon\sin\theta) + (\varepsilon\cos\theta + 2\varepsilon\sin\theta) \cdot \frac{1}{2}\varepsilon\cos\theta}{\varepsilon^{2}}d\theta \\
 = \int_{0}^{2\pi}\frac{1}{2}d\theta = \pi.
\end{matrix}$$

注（1）当封闭积分曲线 $L$ 包含奇点 $M$ 时，通常用含于 $L$ 内且包含 $M$ 的一条合适的封闭积分曲线 $L_{\epsilon}$ 来"挖奇点"，使得在 $L + L_{\epsilon}$ 所包含的闭区域 $D_{1}$ 上能应用格林公式。通常，要求二重积分 $\iint_{D_{1}}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)d\sigma$ 与新路径上的曲线积分 $\oint_{L_{\epsilon}}^{}P\ dx + Q\ dy$ 都容易计算，以达到能计算或易计算的目的。一般地，如果 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$ ，那么只要求 $\oint_{L_{\epsilon}}^{}P\ dx + Q\ dy$ 容易计算即可。在这里，根据被积函数选好 $L_{\epsilon}$ 是关键。

例如，计算曲线积分 $\oint_{L}^{}\frac{- y\ dx + x\ dy}{x^{2} + y^{2}}$ ， $L$ 为 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ ，取逆时针方向为正向。记 $P = \frac{- y}{x^{2} + y^{2}}$ ， $Q = \frac{x}{x^{2} + y^{2}}$ ，则 $\frac{\partial P}{\partial y} = \frac{y^{2} - x^{2}}{(x^{2} + y^{2})^{2}} = \frac{\partial Q}{\partial x}$ 。根据被积函数分母的特点，在 $L$ 内取圆周 $L_{\epsilon}:x^{2} + y^{2} = \epsilon^{2}(\epsilon > 0)$ "挖奇点"。由格林公式，有

$$\begin{aligned}
\oint_{L}^{}\frac{- ydx + xdy}{x^{2} + y^{2}} & = \oint_{L_{\varepsilon}}^{}\frac{- ydx + xdy}{x^{2} + y^{2}} \\
 & = \int_{0}^{2\pi}\frac{- \varepsilon\sin t \cdot ( - \varepsilon\sin t) + \varepsilon\cos\varepsilon \cdot \varepsilon\cos t}{\varepsilon^{2}}dt = 2\pi.
\end{aligned}$$

(2) 对于 $\oint_{L_{\varepsilon}}^{}\frac{(x - y)dx + (x + 4y)dy}{x^{2} + 4y^{2}}$ , 可以先将曲线 $L_{\varepsilon}$ 的方程 $x^{2} + 4y^{2} = \varepsilon^{2}$ 代入化简得

$$I_{\varepsilon} = \oint_{L_{\varepsilon}}^{}\frac{(x - y)dx + (x + 4y)dy}{x^{2} + 4y^{2}} = \frac{1}{\varepsilon^{2}}\oint_{L_{\varepsilon}}^{}(x - y)dx + (x + 4y)dy.$$

此时，右端对坐标的曲线积分满足格林公式的条件（但要注意格林公式要求正向封闭曲线），那么有

$$I_{\varepsilon} = - \frac{1}{\varepsilon^{2}}\oint_{L_{\varepsilon}^{+}}^{}(x - y)dx + (x + 4y)dy = - \frac{1}{\varepsilon^{2}}\iint_{D}^{}2d\sigma = - \frac{2}{\varepsilon^{2}} \cdot \frac{\pi}{2}\varepsilon^{2} = - \pi.$$

例3.12 设函数 $f(x,y)$ 在闭区域 $D:x^{2} + y^{2} \leq 1$ 上有二阶连续偏导数，且

$$\frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} = e^{- (x^{2} + y^{2})},$$

证明： $\iint_{D}^{}\left( x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} \right)dxdy = \frac{\pi}{2e}.$

证 方法1 在极坐标下,有

$$\begin{matrix}
I = \iint_{D}^{}\left( x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} \right)dxdy = \int_{0}^{2\pi}d\theta\int_{0}^{1}(r\cos\theta f_{x}' + r\sin\theta f_{y}')rdr \\
 = \int_{0}^{1}rdr\int_{0}^{2\pi}(r\cos\theta f_{x}' + r\sin\theta f_{y}')d\theta.
\end{matrix}$$

将上式内层积分看作沿闭曲线 $L_{r}:x^{2} + y^{2} = r^{2}$ 逆时针方向的曲线积分 $\oint_{L_{r}}^{} - f_{y}'dx + f_{x}'dy$ （注意：因为 $x = r\cos\theta,y = r\sin\theta$ ，则对应有 $dx = - r\sin\theta d\theta,dy = r\cos\theta d\theta$ ），那么，由格林公式，得

$$\begin{aligned}
\oint_{L_{r}}^{} - f_{y}'dx + f_{x}'dy & = \iint_{D_{\rho}:x^{2} + y^{2} \leq r^{2}}^{}(f_{xx}^{''} + f_{yy}^{''})d\sigma = \iint_{D_{r}}^{}e^{- (x^{2} + y^{2})}d\sigma \\
 & = \int_{0}^{2\pi}d\varphi\int_{0}^{r}e^{- \rho^{2}}\rho d\rho = \pi(1 - e^{- r^{2}}).
\end{aligned}$$

于是， $I = \int_{0}^{1}\pi(1 - e^{- r^{2}})rdr = \frac{\pi}{2e}.$

方法 2 由格林公式, 可导出二重积分的分部积分公式:

$$\iint_{D}^{}u\frac{\partial v}{\partial x}dxdy = \oint_{\partial D}^{}uvdy - \iint_{D}^{}v\frac{\partial u}{\partial x}dxdy\quad\text{及}$$

$$\iint_{D}^{}u\frac{\partial v}{\partial y}dxdy = - \oint_{\partial D}^{}uvdx - \iint_{D}^{}v\frac{\partial u}{\partial y}dxdy,$$

其中 $\partial D$ 为闭区域 $D$ 的正向边界，它是一条分段光滑闭曲线，函数 $u(x,y)$ 和 $v(x,y)$ 在闭区域 $D$ 上有一阶连续偏导数.因为

$$I = \iint_{D}^{}\left( x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} \right)dxdy = \frac{1}{2}\iint_{D}^{}\left( f_{x}'\frac{\partial(x^{2} + y^{2})}{\partial x} + f_{y}'\frac{\partial(x^{2} + y^{2})}{\partial x} \right)dxdy,$$

依据这两个二重积分的分部积分公式, 得

$$I = \frac{1}{2}\oint_{\partial D}^{}(x^{2} + y^{2})f_{x}'dy - (x^{2} + y^{2})f_{y}'dx - \frac{1}{2}\iint_{D}^{}(x^{2} + y^{2})(f_{xx}^{''} + f_{yy}^{''})dxdy.$$

本题中 $D:x^{2} + y^{2} \leq 1$ 的边界为 $\partial D:x^{2} + y^{2} = 1$ ，所以

$$I = \frac{1}{2}\oint_{\partial D}^{}f_{x}'dy - f_{y}'dx - \frac{1}{2}\iint_{D}^{}(x^{2} + y^{2})(f_{xx}^{''} + f_{yy}^{''})dxdy.$$

由格林公式,知
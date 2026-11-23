chars=11599 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第5章 多元数量值函数积分学 | part=3/5
例15 证明： $\frac{\pi(R^{2} - r^{2})}{R + K} \leq \iint\frac{d\sigma}{D\sqrt{(x - a)^{2} + (y - b)^{2}}} \leq \frac{\pi(R^{2} - r^{2})}{r - K}$ , 其中， $0 < K = \sqrt{a^{2} + b^{2}} < r < R$ $D:\ r^{2} \leq x^{2} + y^{2} \leq R^{2}$

分析 只需找出被积函数在积分区域中的最大与最小值，利用积分估值定理就可得到所证不等式证明 易知 $\sqrt{(x - a)^{2} + (y - b)^{2}}$ 是两点间的距离函数，如图 5.13 所示，由几何直观可见，环形域$D:\ r^{2} \leq x^{2} + y^{2} \leq R^{2}\ u_{\cdot}$ 中的点到点( , )a b 的最小距离为r K- ，最大距离为 $R + K$ ，所以有

$$\frac{1}{R + K} \leq \frac{1}{\sqrt{(x - a)^{2} + (y - b)^{2}}} \leq \frac{1}{r - K},(x,y) \in D$$

由积分估值定理可得

$$\frac{1}{R + K}\iint_{D}^{}d\sigma \leq \iint_{D}^{}\frac{d\sigma}{\sqrt{(x - a)^{2} + (y - b)^{2}}} \leq \frac{1}{r - K}\iint_{D}^{}d\sigma$$

由于 $\iint_{D}^{}d\sigma = \pi(R^{2} - r^{2})$ ，所以原不等式成立.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId187.jpg){width="4.805555555555555in" height="4.527777777777778in"}

评注 利用被积函数在积分区域上的最值来估计积分值的大小是比较常用的方法，但这种估计比较粗略，只有当函数的最大与最小值相差不大时这种估计才较好.

图 5.13

例 16 设 $f(x) \notin \lbrack a,b\rbrack$ 上连续，证明： $\lbrack\int_{a}^{b}f(x)dx\rbrack^{2} \leq (b - a)\int_{a}^{b}f^{2}(x)dx$

分析 左端可视为二重积分 $\int_{a}^{b}dx\int_{a}^{b}f(x)f(y)dy$ ，对被积函数利用均值不等式就可得到相应的估计.

证明 由于 $f^{2}(x) + f^{2}(y) \geq 2f(x)f(y)$ ，则

$$\begin{aligned}
\left\lbrack \int_{a}^{b}f(x)dx \right\rbrack^{2} & = \int_{a}^{b}f(x)dx\int_{a}^{b}f(y)dy = \int_{a}^{b}dx\int_{a}^{b}f(x)f(y)dy \\
 & \leq \int_{a}^{b}dx\int_{a}^{b}\frac{1}{2}\left\lbrack f^{2}(x) + f^{2}(y) \right\rbrack dy \\
 & = \frac{1}{2}(b - a)\left\lbrack \int_{a}^{b}f^{2}(x)dx + \int_{a}^{b}f^{2}(y)dy \right\rbrack \\
 & = (b - a)\int_{a}^{b}f^{2}(x)dx
\end{aligned}$$

评注 该题还有其他方法证明，如

（1）令 $F(t) = \left\lbrack \int_{a}^{t}f(x)dx \right\rbrack^{2} - (t - a)\int_{a}^{t}f^{2}(x)dx$ ，用函数的单调性证明.

（2）利用柯西不等式

$$\begin{aligned}
\left\lbrack \int_{a}^{b}f(x)dx \right\rbrack^{2} & = \int_{a}^{b}{\int_{a}^{b}f}(x)f(y)dxdy \leq \left( \int_{a}^{b}{\int_{a}^{b}f^{2}}(x)dxdy \right)^{\frac{1}{2}}\left( \int_{a}^{b}{\int_{a}^{b}f^{2}}(y)dxdy \right)^{\frac{1}{2}} \\
 & = \int_{a}^{b}{\int_{a}^{b}f^{2}}(x)dxdy = (b - a)\int_{a}^{b}f^{2}(x)dx
\end{aligned}$$

例 17 设 $u(x) \in C\lbrack 0,1\rbrack$ 且 $u(x) = 1 + \lambda\int_{x}^{1}u(y)u(y - x)dy,$ ，试证： $\lambda \leq \frac{1}{2}$

分析 记 $a = \int_{0}^{1}u(x)dx$ ，将已知等式的两边在\[0,1\]上积分可得关于a的一个二次方程，根据二次方程有实根的判别式便可得到λ的范围.

证明 记 $a = \int_{0}^{1}u(x)dx$ ，对已知等式积分得

$$\begin{aligned}
 & a = 1 + \lambda\int_{0}^{1}dx\int_{x}^{1}u(y)u(y - x)dy = 1 + \lambda\int_{0}^{1}u(y)dy\int_{0}^{y}u(y - x)dx(\text{积分换序}) \\
 & \overset{y - x = t}{=}1 + \lambda\int_{0}^{1}u(y)dy\int_{0}^{y}u(t)dt = 1 + \frac{\lambda}{2}\int_{0}^{1}u(y)dy\int_{0}^{1}u(t)dt(\text{对称性，见例4评注（2）}) \\
 & = 1 + \frac{\lambda}{2}a^{2}
\end{aligned}$$

方程 $\frac{\lambda}{2}x^{2} - x + 1 = 0$ 有实根，则判别式 $1 - 2\lambda \geq 0$ ，即 $\lambda \leq \frac{1}{2}$

例 18 设四次可微函数 $f(x,\ y)$ 在平面区域 $D:0 \leq x,y \leq 1$ 的边界为零，且 $\left| \frac{\partial^{4}f}{\partial x^{2}\partial y^{2}} \right| \leq b,$ 证明：$\left| \int_{D}^{}f(x,y)dxdy \right| \leq \frac{b}{144}$

分析 因为 $g(x,y) = x(1 - x)y(1 - y)$ 是最简单的在D 的边界为零的四次可微函数，由定积分的分部积分法易得

$$\iint_{D}^{}\frac{\partial^{4}f}{\partial x^{2}\partial y^{2}}g(x,y)dxdy = \iint_{D}^{}\frac{\partial^{2}f}{\partial y^{2}}\frac{\partial^{2}g}{\partial x^{2}}dxdy = \iint_{D}^{}\frac{\partial^{4}g}{\partial x^{2}\partial y^{2}}f(x,y)dxdy$$

由上面等式及条件 $\left| \frac{\partial^{4}f}{\partial x^{2}{\partial y}^{2}} \right| \leq b$ ，就很容易得到所证明的不等式.

证明 令 $\cdot g(x,y) = x(1 - x)y(1 - y)$ ，由 g 在D的边界为零，利用分部积分可得

$$\iint_{D}^{}\frac{\partial^{4}f}{\partial x^{2}\partial y^{2}}g(x,y)dxdy = \int_{0}^{1}dy\int_{0}^{1}\frac{\partial^{4}f}{\partial x^{2}\partial y^{2}}g(x,y)dx = \int_{0}^{1}dy\int_{0}^{1}\frac{\partial^{2}f}{\partial y^{2}}\frac{\partial^{2}g}{\partial x^{2}}dx = \iint_{D}^{}\frac{\partial^{2}f}{\partial y^{2}}\frac{\partial^{2}g}{\partial x^{2}}dxdy$$

同理

$$\iint_{D}^{}\frac{\partial^{4}g}{\partial x^{2}\partial y^{2}}f(x,y)dxdy = \iint_{D}^{}\frac{\partial^{2}f}{\partial y^{2}}\frac{\partial^{2}g}{\partial x^{2}}dxdy$$

由于 $\frac{{\widehat{\sigma}}^{4}g}{\widehat{\sigma}x^{2}\widehat{\sigma}y^{2}} = 4$ ，所以

$$\begin{aligned}
\left| \iint_{D}^{}f(x,y)dxdy \right| & = \frac{1}{4}\left| \iint_{D}^{}\frac{\partial^{4}g}{\partial x^{2}\partial y^{2}}f(x,y)dxdy \right| = \frac{1}{4}\left| \iint_{D}^{}\frac{\partial^{4}f}{\partial x^{2}\partial y^{2}}g(x,y)dxdy \right| \\
 & \leq \frac{1}{4}\iint_{D}^{}\left| \frac{\partial^{4}f}{\partial x^{2}\partial y^{2}} \right|g(x,y)dxdy \leq \frac{b}{4}\iint_{D}^{}g(x,y)dxdy
\end{aligned}$$

而 $\iint g(x,y)dxdy = \left( \int_{0}^{1}x(1 - x)dx \right)^{2} = \frac{1}{36}$ ，所以原不等式成立.

评注 该题的关键是利用被积函数在区域边界为零的特点，通过分部积分将其转化为（简单的）已知函数的相关问题来处理，这是一种值得学习的方法.

例19 设函数 $f(x,y)$ 在 $0 \leq x,y \leq 1$ 内连续， $\begin{matrix}
f(0,0) = 0,
\end{matrix}$ , 且在(0,0)处可微， $f_{y}'(0,0) = 1_{;}$ , 证明：\$ \_ { x \^ { + } } { { 1 - \^ { - { { 4 } } } } } = - 1 \$

分析 只需将左边极限算出. 易知该极限是 $\frac{0}{0}$ 型，为便于用洛必达法则，需将分子内层积分限中的x去掉. 这可通过交换积分次序来完成.

解 利用等价无穷小 $1 - \mathsf{e}^{- \frac{x^{4}}{4}} \sim \frac{x^{4}}{4}$ ，并将分子交换积分次序，有

原极限 $= \lim_{x \rightarrow 0^{+}}\frac{- \int_{0}^{x}du\int_{0}^{u^{2}}f(t,u)dt}{\frac{x^{4}}{4}} = \lim_{x \rightarrow 0^{+}}\frac{- \int_{0}^{x^{2}}f(t,x)dt}{x^{3}}\underset{x}{\overset{\overset{gr,\widehat{\mathcal{H}} \neq \widehat{\mathcal{H}} \neq \widehat{\mathcal{H}}}{\rightarrow}}{\rightarrow}}\lim_{x \rightarrow 0^{+}}\frac{f(\xi,x)}{x}\left( 0 < \xi < x^{2} \right)$

由 $f(x,y)$ 在(0,0)处可微， $f(0,0) = 0,f_{\nu}'(0,0) = 1$ ，得

$$f(\xi,x) = f(0,0) + f_{x}'(0,0)\xi + f_{y}'(0,0)x + o(\sqrt{\xi^{2} + x^{2}}) = f_{x}'(0,0)\xi + x + o(x)$$

所以

$$\text{原极限} = - \lim_{x \rightarrow 0^{+}}\frac{f_{x}'(0,0)\xi + x + o(x)}{x} = - 1$$

例 20 设 $f(x,y)$ 在单位圆上有连续的偏导数，且在边界上取值为零，求证：

$\lim_{\varepsilon \rightarrow 0^{+}}\iint\frac{x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}}{x^{2} + y^{2}}dxdy = - 2\pi f(0,0)$ . 其中D为圆环域： $\varepsilon^{2} \leq x^{2} + y^{2} \leq 1$

分析 只需算出右边的积分. D为圆环域，选极坐标为好. 关键是将被积函数的分子化为极坐标形式. 由于被积函数中有抽象函数符号，积分有困难时可考虑用积分中值定理

证明 方法 1 令 $x = \rho\cos\varphi,y = \rho\sin\varphi$ ，则

$$\frac{\partial f}{\partial\rho} = \frac{\partial f}{\partial x} \cdot \frac{\partial x}{\partial\rho} + \frac{\partial f}{\partial y} \cdot \frac{\partial y}{\partial\rho} = \frac{\partial f}{\partial x}\cos\varphi + \frac{\partial f}{\partial y}\sin\varphi,\text{即}\rho\frac{\partial f}{\partial\rho} = x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}.$$

由已知当 $\rho = 1$ 时， $f(\cos\varphi,\sin\varphi) = 0$ ，则

$$\begin{aligned}
I & = \iint_{D}^{}\frac{xf_{x} + yf_{y}}{x^{2} + y^{2}}dxdy = \iint_{D}^{}\frac{\rho\frac{\partial f}{\partial\rho}}{\rho^{2}}\rho d\rho d\varphi = \int_{0}^{2\pi}d\varphi\int_{\varepsilon}^{1}\frac{\partial f}{\partial\rho}d\rho \\
 & = \int_{0}^{2\pi}f(\cos\varphi,\sin\varphi)d\varphi - \int_{0}^{2\pi}f(\varepsilon\cos\varphi,\varepsilon\sin\varphi)d\varphi \\
 & = 0 - 2\pi f(\varepsilon\cos\varphi^{*},\varepsilon\sin\varphi^{*})(\text{积分中值定理，}\varphi^{*} \in \lbrack 0,2\pi\rbrack) \\
 & \lim_{\varepsilon \rightarrow 0^{+}}I = - 2\pi f(0,0).
\end{aligned}$$

故

方法2 记 $P = - \frac{yf(x,y)}{x^{2} + y^{2}},Q = \frac{xf(x,y)}{x^{2} + y^{2}}$ ， 则 $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = \frac{x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}}{x^{2} + y^{2}}$

记 $L_{1}:\ x^{2} + y^{2} = 1$ （逆时针方向）， $L_{2}:\ x^{2} + y^{2} = \varepsilon^{2}$ （顺时针方向）. 注意到 $f(x,y)$ 在 $L_{1}$ 上恒为零，由格林公式，有

$$\begin{aligned}
\iint_{D}^{}\frac{x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}}{x^{2} + y^{2}}dxdy & = \oint_{L_{1}}^{}Pdx + Qdy + \oint_{L_{2}}^{}Pdx + Qdy \\
 & = \oint_{L_{1}}^{}\frac{- yf(x,y)dx + xf(x,y)dy}{x^{2} + y^{2}} + \oint_{L_{2}}^{}\frac{- yf(x,y)dx + xf(x,y)dy}{x^{2} + y^{2}} \\
 & = \oint_{L_{1}}^{} - yf(x,y)dx + xf(x,y)dy + \frac{1}{\varepsilon^{2}}\oint_{L_{2}}^{} - yf(x,y)dx + xf(x,y)dy \\
 & = 0 + \frac{1}{\varepsilon^{2}}\int_{2\pi}^{0}\lbrack( - \varepsilon\sin\theta)( - \varepsilon\sin\theta) + \varepsilon\cos\theta \cdot \varepsilon\cos\theta\rbrack f(\varepsilon\cos\theta,\varepsilon\sin\theta)d\theta \\
 & = - \int_{0}^{2\pi}f(\varepsilon\cos\theta,\varepsilon\sin\theta)d\theta \\
 & = - 2\pi f(\varepsilon\cos\theta^{*},\varepsilon\sin\theta^{*})(\text{积分中值定理，}\theta^{*} \in \lbrack 0,2\pi\rbrack) \\
 & \lim_{\varepsilon \rightarrow 0^{+}}I = - 2\pi f(0,0).
\end{aligned}$$

故

评注 格林公式及其应用将在第6章中讨论.

例 21 设函数 f( , )x y 在区域 $D:\ x^{2} + y^{2} \leq 1$ 上有二阶连续偏导数，且 $\frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} = e^{- (x^{2} + y^{2})}$ ，证明：\$\\iint \_ { \\cal D } \\left( \\frac { \\partial f } { \\partial x } + y \\frac { \\partial f } { \\partial y } \\right) \\mathrm { d } x \\mathrm { d } y = \\frac { \\pi } { 2 \\mathrm { e } } .\$

分析 积分区域是圆形域采用极坐标. 关键利用所给等式化简被积函数，为此可在半径为$\rho(0 \leq \rho \leq 1)$ 的圆周 $L_{\rho}$ 上运用格林公式；另一个方法是利用二重积分的分部积分公式.

证明 方法1 采用极坐标 $x = \rho\cos\varphi,y = \rho\sin\varphi$ ，则左端积分

$$I = \int_{0}^{1}\rho d\rho\int_{0}^{2\pi}\left( \rho\cos\varphi \cdot \frac{\partial f}{\partial x} + \rho\sin\varphi \cdot \frac{\partial f}{\partial y} \right)d\varphi = \int_{0}^{1}\rho d\rho\int_{x^{2} + y^{2} = \rho^{2}}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right)$$

记 $L_{\rho}:\ x = \rho\cos\varphi,y = \rho\sin\varphi$ （逆时针方向）是半径为 $\rho(0 \leq \rho \leq 1)$ 的圆，则

$$\rho\cos\varphi d\varphi = dy,\rho\sin\varphi d\varphi = - dx$$

$$I = \int_{0}^{1}\rho d\rho\int_{L\rho}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right)$$

对曲线积分利用格林公式有

$$\begin{aligned}
\int_{L\rho}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right) & = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)dxdy \\
 & = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}e^{- (x^{2} + y^{2})}dxdy = \int_{0}^{2\pi}d\theta\int_{0}^{\rho}e^{- r^{2}}rdr = \pi(1 - e^{- \rho^{2}})
\end{aligned}$$

所以

$$I = \int_{0}^{1}\pi\rho(1 - e^{- \rho^{2}})d\rho = \frac{\pi}{2e}$$

方法2 由格林公式，可导出二重积分的分部积分公式：

$$\iint_{D}^{}u\frac{\partial v}{\partial x}dxdy = \oint_{\partial D}^{}uvdy - \iint_{D}^{}v\frac{\partial u}{\partial x}dxdy\text{及}\iint_{D}^{}u\frac{\partial v}{\partial y}dxdy = - \oint_{\partial D}^{}uvdx - \iint_{D}^{}v\frac{\partial u}{\partial y}dxdy$$

其中 $\partial D$ 为闭区域D的正向边界，它是一条分段光滑闭曲线，函数 $u(x,y)$ 和 $\nu(x,y)$ 在闭区域 $D$ 上有一阶连续偏导数，因为

$$I = \iint_{D}^{}\left( x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} \right)dxdy = \frac{1}{2}\iint_{D}^{}\left( f_{x}\frac{\partial\left( x^{2} + y^{2} \right)}{\partial x} + f_{y}\frac{\partial\left( x^{2} + y^{2} \right)}{\partial y} \right)dxdy,$$

依据这两个二重积分的分部积分公式，得

$$I = \frac{1}{2}\oint_{\partial D}^{}\left( x^{2} + y^{2} \right)f_{x}dy - \left( x^{2} + y^{2} \right)f_{y}dx - \frac{1}{2}\iint_{D}^{}\left( x^{2} + y^{2} \right)\left( f_{xx} + f_{yy} \right)dxdy$$

本题中 $D:\ x^{2} + y^{2} \leq 1$ 的边界为 $\widehat{o}D:\ x^{2} + y^{2} = 1$ ，所以

$$\begin{aligned}
 & I = \frac{1}{2}\oint_{\partial D}^{}f_{x}dy - f_{y}dx - \frac{1}{2}\iint_{D}^{}(x^{2} + y^{2})(f_{xx} + f_{yy})dxdy \\
 & \overset{\text{格林公式}}{=}\frac{1}{2}\iint_{D}^{}(f_{xx} + f_{yy})dxdy - \frac{1}{2}\iint_{D}^{}(x^{2} + y^{2})(f_{xx} + f_{yy})dxdy \\
 & = \frac{1}{2}\iint_{D}^{}(1 - x^{2} - y^{2})e^{- (x^{2} + y^{2})}dxdy = \frac{1}{2}\int_{0}^{2\pi}d\varphi\int_{0}^{1}(1 - \rho^{2})e^{- \rho^{2}}\rho d\rho = \frac{\pi}{2e}
\end{aligned}$$

例22 证明：积分方程 $f(x,y) = 1 + \int_{0}^{x}{\int_{0}^{y}f}(u,\nu)dud\nu$ 在 $0 \leq x \leq 1,0 \leq y \leq 1$ 中至多有一个连续解.
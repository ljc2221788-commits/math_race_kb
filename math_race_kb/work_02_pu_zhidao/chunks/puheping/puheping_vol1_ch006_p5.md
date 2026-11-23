chars=4331 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第5章 多元数量值函数积分学 | part=5/5
$$J = \frac{\partial(x,y,z)}{\partial(u,v,z)} = \left| \begin{matrix}
0 & - \frac{z}{v^{2}} & \frac{1}{v} \\
 - \frac{1}{2}\sqrt{\frac{z}{u^{3}}} & 0 & \frac{1}{2}\sqrt{\frac{1}{uz}} \\
0 & 0 & 1
\end{matrix} \right| = - \frac{z}{2v^{2}}\left( \frac{z}{u} \right)^{3/2}$$

所以

$$\begin{matrix}
I_{2} = \iiint_{\Omega}^{}(u)^{3/2}\cos u|J|dudvdz = \iiint_{\Omega}^{}(u)^{3/2}\cos u \cdot \frac{z}{2v^{2}}\left( \frac{z}{u} \right)^{3/2}dudvdz \\
 = \frac{1}{2}\int_{1}^{4}\cos udu\int_{1}^{2}\frac{1}{v^{2}}dv\int_{0}^{2}z^{5/2}dz = \frac{4\sqrt{2}}{7}(\sin 4 - \sin 1)
\end{matrix}$$

评注 （1）若空间积分区域作图有困难，可画出它在坐标平面上的投影区域，以帮助正确定出积分限.

（2）作换元积分要兼顾被积函数与积分区域，使积分容易计算. 柱面坐标与球面坐标均属于换元积分法的特例.

例6 证明 $\int_{0}^{x}\left\lbrack \int_{0}^{\nu}\left( \int_{0}^{u}f(t)dt \right)du \right\rbrack d\nu = \frac{1}{2}\int_{0}^{x}(x - t)^{2}f(t)dt.$

分析 将左端积分两次就会得到右端. 直接积分有困难，需先交换积分次序.

证明 改变二次积分的次序有

$$\int_{0}^{v}du\int_{0}^{u}f(t)dt = \int_{0}^{v}dt\int_{t}^{v}f(t)du = \int_{0}^{v}(v - t)f(t)dt$$

所以

$$\begin{aligned}
\int_{0}^{x} & \left\lbrack \int_{0}^{v}\left( \int_{0}^{u}f(t)dt \right)du \right\rbrack dv = \int_{0}^{x}dv\int_{0}^{v}(v - t)f(t)dt \\
 & = \int_{0}^{x}dt\int_{t}^{x}(v - t)f(t)dv = \frac{1}{2}\int_{0}^{x}(x - t)^{2}f(t)dt
\end{aligned}$$

评注 交换三次积分顺序的关键是正确定出交换后的积分限，这可通过空间区域的图形来确定，也可仿照本例的方法，通过改变二次积分的顺序来达到改变三次积分顺序的目的，而且这样做会更容易些.

例7 设Ω： $x^{2} + y^{2} + z^{2} \leq 1$ ，证明 $\frac{4\sqrt[3]{2\pi}}{3} \leq \int\int\int\int \supset \sqrt[3]{x + 2y - 2z + 5}dV \leq \frac{8\pi}{3}.$

分析 只需求出被积函数在积分区域上的最大与最小值，再利用积分的不等式性质就可得证.

证明 设 $f(x,y,z) = x + 2y - 2z + 5$ . 由于 $f_{x}' = 1 \neq 0,f_{\nu}' = 2 \neq 0,f_{z}' = - 2 \neq 0$ ，所以函数 $f(x)$ 在区域Ω 内部无驻点，必在边界上取得最值

令 $L(x,y,z,\lambda) = x + 2y - 2z + 5 + \lambda(x^{2} + y^{2} + z^{2} - 1)$ ，由

$$L_{x} = 1 + 2\lambda x = 0,L_{y} = 2 + 2\lambda y = 0,L_{z} = - 2 + 2\lambda z = 0,L_{\lambda} = x^{2} + y^{2} + z^{2} - 1 = 0.$$

得驻点： $P_{1}\left( \frac{1}{3},\frac{2}{3},\frac{- 2}{3} \right),P_{2}\left( - \frac{1}{3}, - \frac{2}{3},\frac{2}{3} \right).$

而 $f(P_{1}) = 8,f(P_{2}) = 2$ ，所以函数 $f(x,y,z)$ 在闭域Ω 上的最大值为8，最小值为2.

由于 $f(x,y,z)$ 与 $\sqrt[3]{f(x,y,z)}$ 有相同的极值点，所以函数 $\sqrt[3]{f(x,y,z)}$ 的最大值为2，最小值为 $\sqrt[3]{2}$

所以有

$$\frac{4\sqrt[3]{2\pi}}{3} = \iiint_{\Omega}^{}\sqrt[3]{2\pi}dV \leq \iiint_{\Omega}^{}\sqrt[3]{x + 2y - 2z + 5}dV \leq \iiint_{\Omega}^{}2dV = \frac{8\pi}{3}$$

例 8 设一球面的方程为 $x^{2} + y^{2} + (z + 1)^{2} = 4$ ，从原点向球面上任一点 Q 处的切平面作垂线，垂足为点P，当点Q在球面上变动时，点P的轨迹形成一封闭曲面S，求此封闭曲面S所围成的立体Ω的体积.

分析 问题的关键是求闭曲面S的方程，计算体积时再根据方程的特点选取适当的坐标系.

解 过球面上点 $Q(x_{0},y_{0},z_{0})$ 的切平面方程为

$$\pi:x_{0}(x - x_{0}) + y_{0}(y - y_{0}) + (z_{0} + 1)(z - z_{0}) = 0,\text{即}x_{0}x + y_{0}y + (z_{0} + 1)(z + 1) = 4$$

过原点向该切平面作垂线l，其参数方程为： $x = x_{0}t,y = y_{0}t,z = (z_{0} + 1)t$

则 $x_{0} = \frac{x}{t},y_{0} = \frac{y}{t},z_{0} = \frac{z}{t} - 1$ ，将此代入球面方程与且平面方程，得

$$x^{2} + y^{2} + z^{2} = 4t^{2},\quad x^{2} + y^{2} + z^{2} + z = 4t$$

两式消去t得l与切平面π的交点（垂足P）的轨迹方程

$$(x^{2} + y^{2} + z^{2} + z)^{2} = 4(x^{2} + y^{2} + z^{2})$$

化为球坐标方程得 $r = 2 - \cos\theta$ . 所求体积为

$$V = \int_{0}^{2\pi}d\varphi\int_{0}^{\pi}\sin\theta d\theta\int_{0}^{2 - \cos\theta}r^{2}dr = \frac{2\pi}{3}\int_{0}^{\pi}(2 - \cos\theta)^{3}d(2 - \cos\theta) = \frac{40\pi}{3}$$

例9 某仪器上有一只圆柱形的无盖水桶，桶高6 cm，半径为1 cm，在桶壁上钻有两个小孔，用于安装支架，使水桶可以自由倾斜，两个小孔距桶底2 cm，且两孔连线恰为直径，水可以从两个小孔向外流出，当水桶以不同角度倾斜放置且没有水漏出时，这时水桶最多可装多少水？

分析 记两个小孔为A ,B. 显然，要使倾斜后桶中的水最多，必须使A ,B点均在倾斜后的液面上由于A ,B两点距桶底等高，且两点连线恰为直径，所以桶的倾斜方向只能向着线段AB的垂直方向. 这样就可算出倾斜后桶中水的体积及其最大值.

解 建立如图5.18所示坐标系，设两孔位置为A(1,0,2)， $B( - 1,0,2)$ . 桶向y轴正方向倾斜时，水面所在平面经过A,B及点 $M(0,1,t)(2 \leq t \leq 6)$ ，经过此三点的平面方程为

$$(t - 2)y - z + 2 = 0$$

由于 $z \geq 0$ ，故有 $y \geq \frac{2}{2 - t}$

设水桶中水的容积为 $V(t)$ ，则当 $2 \leq t \leq 6$ 时， $V(t)$ 是以$z = (t - 2)y + 2$ 为顶面的曲顶柱体，该柱体在 $xOy$ 面的投影区域为D： $\left\{ \begin{matrix}
x^{2} + y^{2} \leq 1 \\
y \geq \frac{2}{2 - t}
\end{matrix} \right.\$ ，所以

$$\begin{matrix}
V(t) = \iint_{D}^{}\lbrack(t - 2)y + 2\rbrack dxdy = \int_{\frac{2}{2 - t}}^{1}dy\int_{- \sqrt{1 - y^{2}}}^{\sqrt{1 - y^{2}}}\lbrack(t - 2)y + 2\rbrack dx \\
 = 2\int_{\frac{2}{2 - t}}^{1}\lbrack(t - 2)y + 2\rbrack\sqrt{1 - y^{2}}dy \\
 = 2t\int_{\frac{2}{2 - t}}^{1}y\sqrt{1 - y^{2}}dy + 4\int_{\frac{2}{2 - t}}^{1}(1 - y)\sqrt{1 - y^{2}}dy
\end{matrix}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId205.jpg){width="4.5in" height="5.902777777777778in"}

图 5.18
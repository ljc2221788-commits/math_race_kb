chars=11666 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=9/14
$$2 = \left\lbrack \frac{x^{2}}{(a^{2} + u)^{2}} + \frac{y^{2}}{(b^{2} + u)^{2}} + \frac{z^{2}}{(c^{2} + u)^{2}} \right\rbrack(xu_{x} + yu_{y} + zu_{z})$$

由④，⑤两式可得

$$u_{x}^{2} + u_{y}^{2} + u_{z}^{2} = 2\left( xu_{x} + yu_{y} + zu_{z} \right)$$

5.  解 记 $x = f(y,z)$ ， $F(x,y,z) = f(y,z) - x$ ，则 $F_{x} = - 1$ ， $F_{y} = f_{y}$ ， $F_{z} = f_{z}$ ，由隐函数的偏导公式得

$$\frac{\partial z}{\partial x} = - \frac{F_{x}}{F_{z}} = \frac{1}{f_{z}},\frac{\partial z}{\partial y} = - \frac{F_{y}}{F_{z}} = \frac{f_{y}}{f_{z}}$$

对上式再求偏导数得

$$\frac{\partial^{2}z}{\partial x^{2}} = - \frac{f_{zz}\frac{\partial z}{\partial x}}{\left( f_{z} \right)^{2}} = - \frac{f_{zz}}{\left( f_{z} \right)^{3}},\frac{\partial^{2}z}{\partial x\partial y} = - \frac{f_{zy} + f_{zz}\frac{\partial z}{\partial x}}{\left( f_{z} \right)^{2}} = \frac{f_{zz}f_{y} - f_{zy}f_{z}}{\left( f_{z} \right)^{3}}$$

$$\frac{\partial^{2}z}{\partial y^{2}} = - \frac{\left( f_{yy} + f_{yz}\frac{\partial z}{\partial x} \right)f_{z} - \left( f_{zy} + f_{zz}\frac{\partial z}{\partial y} \right)f_{y}}{\left( f_{z} \right)^{2}} = \frac{- 2f_{yz}f_{z}f_{y} - f_{zz}\left( f_{y} \right)^{2} - f_{yy}\left( f_{z} \right)^{2}}{\left( f_{z} \right)^{3}}$$

将以上各式代入方程化简得 $f_{yy} = 0$ ，方程的解为 $x = g(z)y + h(z)$ ，其中 g, h 是任意二阶连续可导函数.

6.  解 由 $z_{x} = 2x - 2 = 0,z_{y} = 2y - 1 = 0$ ，得驻点为 $\left( 1,\frac{1}{2} \right)$ . 在驻点处，有

$A = z_{xx} = 2,B = z_{xy} = 0,C = z_{yy} = 2,AC - B^{2} = 4 > 0$ ，且 A \> 0，所以 $z\left( 1,\frac{1}{2} \right) = - \frac{5}{4}$ 为极小值，由于驻点唯一，故 $P\left( 1,\frac{1}{2}, - \frac{5}{4} \right)$ 是曲面的最低点，曲面在点 P 处的切平面 $\pi$ 的方程为 $z = - \frac{5}{4}$ .

曲线 $\left\{ \begin{matrix}
x^{2} + y^{2} + z^{2} = 6 \\
x + y + z = 0
\end{matrix} \right.\$ 在点 $Q(1,1, - 2)$ 处的切向量为 $\mathbf{\tau} = \left| \begin{matrix}
i & j & k \\
2x & 2y & 2z \\
1 & 1 & 1
\end{matrix} \right|_{(1,1, - 2)} = 6(1, - 1,0)$ ，切线 $l$ 的方程为 $\frac{x - 1}{1} = \frac{y - 1}{- 1} = \frac{z + 2}{0}$ ，其一般式方程为 $\left\{ \begin{matrix}
x + y - 2 = 0 \\
z + 2 = 0
\end{matrix} \right.\$ ，过 $l$ 的平面束方程为 $(x + y - 2) + \lambda(z + 2) = 0$ ，即 $x + y + \lambda z + 2(\lambda - 1) = 0$ ，该平面与平面 $\pi$ 垂直有 $\lambda = 0$ ，所以直线 $l$ 在平面 $\pi$ 上的投影 $l'$ 的方程为 $\left\{ \begin{matrix}
x + y - 2 = 0 \\
z + \frac{5}{4} = 0
\end{matrix} \right.\$ ，点 $P\left( 1,\frac{1}{2}, - \frac{5}{4} \right)$ 到直线 $l'$ 的距离为

$$d = \frac{\left| 1 + \frac{1}{2} - 2 \right|}{\sqrt{1 + 1}} = \frac{1}{2\sqrt{2}}$$

7.  解 先求驻点：令 $\left\{ \begin{aligned}
    w_{x} & = 0 \\
    w_{y} & = 0 \\
    w_{z} & = 0
    \end{aligned} \right.\$ ，即 $\left\{ \begin{aligned}
    2x(ax + by + cz) & = a \\
    2y(ax + by + cz) & = b \\
    2z(ax + by + cz) & = c
    \end{aligned} \right.\$ 。根据对称性，令 $\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = t$ ，解得驻点 $P_{1}\left( \frac{a}{\sqrt{2}R},\frac{b}{\sqrt{2}R},\frac{c}{\sqrt{2}R} \right)$ 与 $P_{2}\left( - \frac{a}{\sqrt{2}R}, - \frac{b}{\sqrt{2}R}, - \frac{c}{\sqrt{2}R} \right)$ ，其中， $R = \sqrt{a^{2} + b^{2} + c^{2}}$ 。

$$w\left( P_{1} \right) = \frac{R}{\sqrt{2}}e^{- \frac{1}{2}},\quad w\left( P_{2} \right) = - \frac{R}{\sqrt{2}}e^{- \frac{1}{2}}.$$

考虑函数在球面 $S_{r}$ ： $x^{2} + y^{2} + z^{2} = r^{2}(r > R)$ 上的取值，利用球面坐标，令

$$x = r\cos\theta\sin\varphi,y = r\sin\theta\sin\varphi,z = r\cos\varphi$$

则 $|w|_{S_{r}} = |a\cos\theta\sin\varphi + b\sin\theta\sin\varphi + \cos\varphi|re^{- r^{2}}$ ，因此， $\lim_{r \rightarrow + \infty}|w|_{S_{r}} = 0$ 。

所以，存在 $M > 0$ ，当 $r \geq M$ 时， $|W|_{S_{r}} < \frac{R}{\sqrt{2}}e^{- \frac{1}{2}}$ .而 $w$ 在 $x^{2} + y^{2} + z^{2} \leq M^{2}$ 上，有

$$w_{\max} = \frac{R}{\sqrt{2}}e^{- \frac{1}{2}},\quad w_{\min} = - \frac{R}{\sqrt{2}}e^{- \frac{1}{2}}$$

因而 $\pm \frac{R}{\sqrt{2}}e^{- \frac{1}{2}}$ 也是 $w$ 在整个空间上的最大值与最小值.

8.  证明 要证 $a^{b^{a}} > b^{a^{b}}$ ，即证 $b^{a}\ln a > a^{b}\ln b$ ，即证

\$\$ a \\ln b + \\ln \\ln a \> b \\ln a + \\ln \\ln b\\tag{①} \$\$

令 $\ln b = y,\frac{\ln a}{\ln b} = x$ ，则 $b = e^{y}(y > 0)$ ， $a = e^{xy}(x > 1)$ 。①式即为

$$\ln x > y\left( xe^{y} - e^{xy} \right)$$

记 $\varphi(x,y) = xe^{y} - e^{xy}$ . 当 $\varphi(x,y) \leq 0$ 时，由于 $\ln x > 0,y > 0$ ，所以

$$\ln x > y\varphi(x,y) = y\left( xe^{y} - e^{xy} \right)$$

故②式成立.

当 $\varphi(x,y) > 0$ 时，即 $e^{y}(x - e^{(x - 1)y}) = e^{y}(e^{\ln x} - e^{(x - 1)y}) > 0$ ，所以 $\ln x > (x - 1)y$

由于 $\varphi_{y}(x,y) = x(e^{y} - e^{xy}) < 0$ ，所以 $\varphi(x,y) < \varphi(x,0) = x - 1$ ，因此

$$\ln x > (x - 1)y > y\varphi(x,y) = y\left( xe^{y} - e^{xy} \right)$$

故②式成立.

9.  解 由于平面过原点，故椭圆中心在原点. 因此椭圆上的点到原点距离的最大值与最小值为椭圆的两个半轴的长. 设 $(x,y,z)$ 为椭圆上的任一点，下面在条件

$$\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1,Ax + By + Cz = 0$$

下求 $d^{2} = x^{2} + y^{2} + z^{2}$ 的最大值与最小值. 设

$$L = x^{2} + y^{2} + z^{2} + \lambda\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} - 1 \right) + \mu(Ax + By + Cz)$$

$$\left( L_{x} = 2x + \frac{2\lambda}{a^{2}}x + \mu A = 0 \right.\ $$

$$\left| L_{y} = 2y + \frac{2\lambda}{b^{2}}y + \mu B = 0 \right.\ $$

解方程组

$$\left\{ L_{z} = 2z + \frac{2\lambda}{c^{2}}z + \mu C = 0 \right.\ $$

$$\left| \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1 \right.\ $$

$$Ax + By + Cz = 0$$

由 ① $x + ②y + ③z$ 得

$$2\left( x^{2} + y^{2} + z^{2} \right) + 2\lambda\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} \right) + \mu(Ax + By + Cz) = 0$$

利用④，⑤式得

$$2d^{2} + 2\lambda = 0,\lambda = - d^{2}$$

代入①，②，③式解得

$$x = - \mu\frac{Aa^{2}}{2\left( a^{2} - d^{2} \right)},y = - \mu\frac{Bb^{2}}{2\left( b^{2} - d^{2} \right)},z = - \mu\frac{Cc^{2}}{2\left( c^{2} - d^{2} \right)}$$

代入⑤式得

$$\frac{Aa^{2}}{a^{2} - d^{2}} + \frac{Bb^{2}}{b^{2} - d^{2}} + \frac{Cc^{2}}{c^{2} - d^{2}} = 0$$

即

$$(A^{2}a^{2} + B^{2}b^{2} + C^{2}c^{2})d^{4} + (A^{2}a^{2}b^{2} + A^{2}a^{2}c^{2} + B^{2}a^{2}b^{2} + B^{2}b^{2}c^{2}$$

$$+ C^{2}a^{2}c^{2} + C^{2}b^{2}c^{2})d^{2} + (A^{2} + B^{2} + C^{2})a^{2}b^{2}c^{2} = 0$$

由此可确定两个极值 $d_{1}^{2}$ 与 $d_{2}^{2}$ . 因此椭圆的面积为 $S = \pi d_{1}d_{2}$ .

由韦达定理可得

$$S = \pi\sqrt{d_{1}^{2}d_{2}^{2}} = \pi\sqrt{\frac{(A^{2} + B^{2} + C^{2})a^{2}b^{2}c^{2}}{A^{2}a^{2} + B^{2}b^{2} + C^{2}c^{2}}} = \pi abc\sqrt{\frac{A^{2} + B^{2} + C^{2}}{A^{2}a^{2} + B^{2}b^{2} + C^{2}c^{2}}}$$

10. 解 如附图 2.6 所示，三棱锥 H-ABC 的高为 HO = h，做 $OD \perp BC$ ， $OE \perp CA$ ， $OF \perp AB$ ，并记 $|OD| = x$ ， $|OE| = y$ ， $|OF| = z$ ，则侧面积为

$$S = \frac{1}{2}a\sqrt{x^{2} + h^{2}} + \frac{1}{2}b\sqrt{y^{2} + h^{2}} + \frac{1}{2}c\sqrt{z^{2} + h^{2}}$$

约束条件为： $ax + by + cz = 2S_{\bigtriangleup ABC} = q$ ，其中 $S_{\bigtriangleup ABC} = \sqrt{p(p - a)(p - b)(p - c)}$ ， $p = \frac{1}{2}(a + b + c)$ .做Lagrange函数，设

$$L = \frac{1}{2}a\sqrt{x^{2} + h^{2}} + \frac{1}{2}b\sqrt{y^{2} + h^{2}} + \frac{1}{2}c\sqrt{z^{2} + h^{2}} - \lambda(ax + by + cz - q)$$

$$\text{由}\left\{ \begin{matrix}
L_{x} = \frac{ax}{\sqrt{x^{2} + h^{2}}} - \lambda a = 0 \\
L_{y} = \frac{ay}{\sqrt{y^{2} + h^{2}}} - \lambda b = 0 \\
L_{z} = \frac{cx}{\sqrt{z^{2} + h^{2}}} - \lambda c = 0 \\
L_{\lambda} = - (ax + by + cz - q) = 0
\end{matrix}, \right.\ $$

易得 $\frac{x}{\sqrt{x^{2} + h^{2}}} = \frac{y}{\sqrt{y^{2} + h^{2}}} = \frac{z}{\sqrt{z^{2} + h^{2}}} = \lambda$ (\*)

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId172.jpg){width="5.027777777777778in" height="4.527777777777778in"}

附图 2.6

根据实际意义，侧面积必有最小值，即（\*）式表示为

$$\angle HDO = \angle HEO = \angle HFO$$

即侧面积的最小值发生在三侧面与底面成等角的情形. 由（\*）式又可解出

$$x = y = z = \frac{\sqrt{p(p - a)(p - b)(p - c)}}{p}$$

(此时 O 恰为 $\bigtriangleup ABC$ 的内心)，并求得

$$S_{\min} = \frac{1}{2}(a + b + c)\sqrt{x^{2} + h^{2}} = \sqrt{p(p - a)(p - b)(p - c) + p^{2}h^{2}}$$

11. 解 （1）设 $P_{0}(x(t_{0}),y(t_{0}),z(t_{0}))$ ，即 $u = f(x(t),y(t),z(t))$ 在 $t_{0}$ 取得极值，则

$$\begin{matrix}
\frac{du}{dt}|_{P_{0}} = f_{x}(P_{0})x'(t_{0}) + f_{y}(P_{0})x'(t_{0}) + f_{z}(P_{0})x'(t_{0}) \\
 = \sqrt{x^{'2}(t_{0}) + y^{'2}(t_{0}) + z^{'2}(t_{0})}\lbrack f_{x}(P_{0})\cos\alpha + f_{y}(P_{0})\cos\beta + f_{z}(P_{0})\cos\gamma\rbrack \\
 = \sqrt{x^{'2}(t_{0}) + y^{'2}(t_{0}) + z^{'2}(t_{0})}\frac{\partial f(P_{0})}{\partial\tau} = 0
\end{matrix}$$

其中， $\tau = (\cos\alpha,\cos\beta,\cos\gamma) = \frac{1}{\sqrt{x'^{2}(t_{0}) + y'^{2}(t_{0}) + z'^{2}(t_{0})}}(x'(t_{0}),y'(t_{0}),z'(t_{0}))$

(2) 由 $\frac{\partial f(P_{0})}{\partial\tau} = gradf(P_{0}) \cdot \tau = 0$ ，知 $gradf(P_{0}) \perp \tau$ .

$gradf(P_{0})$ 是等值面 $f(x,y,z) = f(P_{0})$ 在 $P_{0}$ 点的法向量， $\tau$ 是 $\Gamma$ 在 $P_{0}$ 点的切向量。因此 $\Gamma$ 在 $P_{0}$ 点的切线位于等值面 $f(x,y,z) = f(P_{0})$ 在 $P_{0}$ 点的切平面上。

12. 解 由于切平面一定不过原点，故设切平面方程为

$$Ax + By + Cz = 1$$

则由原点向该平面所作垂线方程为

$$\frac{x}{A} = \frac{y}{B} = \frac{z}{C}$$

满足①，②式的点 $(x,y,z)$ 即为垂足。下面要消去 $A,B,C$ 。设平面①与椭球面切于 $(x_{0},y_{0},z_{0})$ ，则椭球面在该点的法向量为 $(ax_{0},by_{0},cz_{0})$ ，因此有

$$\frac{ax_{0}}{A} = \frac{by_{0}}{B} = \frac{cz_{0}}{C},\frac{ax_{0}^{2} + by_{0}^{2} + cz_{0}^{2}}{Ax_{0} + By_{0} + Cz_{0}} = 1$$

得 $x_{0} = \frac{A}{a}$ ， $y_{0} = \frac{B}{b}$ ， $z_{0} = \frac{C}{c}$ ，代入椭球面方程得

$$a\left( \frac{A}{a} \right)^{2} + b\left( \frac{B}{b} \right)^{2} + c\left( \frac{C}{c} \right)^{2} = 1,\text{即}\quad\frac{A^{2}}{a} + \frac{B^{2}}{b} + \frac{C^{2}}{c} = 1$$

又因为切平面过点 $(\alpha,\beta,\gamma)$ ，有

$$A\alpha + B\beta + C\gamma = 1$$

令②式等于 $t$ ，得 $A = \frac{x}{t},B = \frac{y}{t},C = \frac{z}{t}$ ，将其分别代入①式，③式，④式得

$$\left\{ \begin{matrix}
\frac{x^{2}}{t} + \frac{y^{2}}{t} + \frac{z^{2}}{t} = 1 \\
\frac{1}{a}\left( \frac{x}{t} \right)^{2} + \frac{1}{b}\left( \frac{y}{t} \right)^{2} + \frac{1}{c}\left( \frac{z}{t} \right)^{2} = 1 \\
\alpha\frac{x}{t} + \beta\frac{y}{t} + \gamma\frac{z}{t} = 1
\end{matrix} \right.\ $$

消去 $t$ ，得

$$\left\{ \begin{matrix}
x^{2} + y^{2} + z^{2} = \alpha x + \beta y + \gamma z \\
\frac{x^{2}}{a} + \frac{y^{2}}{b} + \frac{z^{2}}{c} = (\alpha x + \beta y + \gamma z)^{2}
\end{matrix} \right.\ $$

此即为垂足的轨迹方程.

13. 证明 设 $A(x_{1},y_{1})$ ， $B(x_{2},y_{2})$ ， $C(x_{3},y_{3})$ ，则曲线 $L_{1},L_{2},L_{3}$ 在 $A,B,C$ 点的切线斜率分别为

$$k_{1} = - \frac{f_{x}\left( x_{1},y_{1} \right)}{f_{y}\left( x_{1},y_{1} \right)},k_{2} = - \frac{g_{x}\left( x_{2},y_{2} \right)}{g_{y}\left( x_{2},y_{2} \right)},k_{3} = - \frac{h_{x}\left( x_{3},y_{3} \right)}{h_{y}\left( x_{3},y_{3} \right)}$$

而

$$k_{AB} = \frac{y_{2} - y_{1}}{x_{2} - x_{1}},k_{BC} = \frac{y_{3} - y_{2}}{x_{3} - x_{2}},k_{CA} = \frac{y_{3} - y_{1}}{x_{3} - x_{1}}$$

$\bigtriangleup ABC$ 的面积为 $S = \frac{1}{2}|\varphi|$ ，其中

$$\varphi = \left| \begin{matrix}
1 & 1 & 1 \\
x_{1} & x_{2} & x_{3} \\
y_{1} & y_{2} & y_{3}
\end{matrix} \right|\text{且}f(x_{1},y_{1}) = 0,g(x_{2},y_{2}) = 0,h(x_{3},y_{3}) = 0$$

令

$$L = \left| \begin{matrix}
1 & 1 & 1 \\
x_{1} & x_{2} & x_{3} \\
y_{1} & y_{2} & y_{3}
\end{matrix} \right| + \lambda_{1}f(x_{1},y_{1}) + \lambda_{2}g(x_{2},y_{2}) + \lambda_{3}h(x_{3},y_{3})$$

由

$$\left\{ L_{x_{1}} = y_{2} - y_{3} + \lambda_{1}f_{x}(x_{1},y_{1}) = 0 \right.\ $$

$$L_{x_{2}} = y_{3} - y_{1} + \lambda_{1}g_{x}(x_{2},y_{2}) = 0$$

$$L_{x_{3}} = y_{1} - y_{2} + \lambda_{1}h_{x}(x_{3},y_{3}) = 0$$

$$\left\{ L_{y_{1}} = x_{3} - x_{2} + \lambda_{1}f_{y}(x_{1},y_{1}) = 0 \right.\ $$

$$L_{y_{2}} = x_{1} - x_{3} + \lambda_{1}g_{y}(x_{2},y_{2}) = 0$$

$$L_{y_{3}} = x_{2} - x_{1} + \lambda_{1}h_{y}(x_{3},y_{3}) = 0$$

$$\left\lfloor f(x_{1},y_{1}) = 0,g(x_{2},y_{2}) = 0,h(x_{3},y_{3}) = 0 \right.\ $$

解得

$$- \frac{f_{x}(x_{1},y_{1})}{f_{y}(x_{1},y_{1})} = \frac{y_{3} - y_{2}}{x_{3} - x_{2}}, - \frac{g_{x}(x_{2},y_{2})}{g_{y}(x_{2},y_{2})} = \frac{y_{3} - y_{1}}{x_{3} - x_{1}},k - \frac{h_{x}(x_{3},y_{3})}{h_{y}(x_{3},y_{3})} = \frac{y_{2} - y_{1}}{x_{2} - x_{1}}$$

即

$$k_{1} = k_{BC},k_{2} = k_{CA},k_{3} = k_{AB}$$

因此当 S 达到最大值时，曲线在 A, B, C 处的法线都与三角形的对边垂直.

14. 解 设水溶液醋酸的体积为 a，水溶液中醋酸的初始浓度为 $x_{0}$ ，第 i 次萃取时苯中与水溶液中醋酸重量浓度分别为 $y_{i},x_{i}(i = 1,2,3)$ 。由题意知 $y_{i} = kx_{i}(i = 1,2,3)$ 。
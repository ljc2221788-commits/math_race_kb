chars=11611 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 定积分与重积分 | part=3/4
$$x = e^{u},y = e^{v},D':|u| + |v| \leq 1,J = \left| \begin{matrix}
x_{u} & x_{v} \\
y_{u} & y_{v}
\end{matrix} \right| = \left| \begin{matrix}
e^{u} & 0 \\
0 & e^{v}
\end{matrix} \right| = e^{u} \cdot e^{v}.$$

故

$$\begin{aligned}
\iint_{D}^{}dxdy & = \iint_{D'}^{}|J|dudv = \iint_{D'}^{}e^{u} \cdot e^{v}dudv = \int_{- 1}^{0}e^{u}du\int_{u - 1}^{u + 1}e^{v}dv + \int_{0}^{1}e^{u}du\int_{u - 1}^{1 - u}e^{v}dv \\
 & = e - \frac{1}{e}.
\end{aligned}$$

例2.37 计算三重积分 $\iiint_{\Omega}^{}(x^{2} + y^{2})dV$ ，其中 $\Omega$ 为曲线 $\left\{ \begin{matrix}
y^{2} - z^{2} = 1, \\
x = 0
\end{matrix} \right.\$ 绕 $Oz$ 轴旋转而成的旋转曲面与 $z = - 1,z = 1$ 围成的空间区域.

解 曲线 $\left\{ \begin{matrix}
y^{2} - z^{2} = 1, \\
x = 0
\end{matrix} \right.\$ 绕 $z$ 轴旋转而成的旋转曲面方程为 $x^{2} + y^{2} - z^{2} = 1$ ，因此，过 $z$ 且与 $Oz$ 轴垂直的平面与该旋转曲面的交线所围成的区域为 $D(z):x^{2} + y^{2} \leq (\sqrt{1 + z^{2}})^{2}$ ，于是，由"先二后一"积分法（截面法）有

$$\begin{matrix}
I = \int_{- 1}^{1}dz\iint_{D(z)}^{}(x^{2} + y^{2})dxdy = \int_{- 1}^{1}dz\int_{0}^{2\pi}d\theta\int_{0}^{\sqrt{1 + z^{2}}}\rho^{2} \cdot \rho d\rho \\
 = \frac{\pi}{2}\int_{- 1}^{1}(1 + z^{2})^{2}dz = \pi\int_{0}^{1}(1 + 2z^{2} + z^{4})dz = \frac{28}{15}\pi.
\end{matrix}$$

例2.38 设一球面的方程为 $x^{2} + y^{2} + (z + 1)^{2} = 4$ ，从原点向球面上任一点 $Q$ 处的切平面作垂线，垂足为点 $P$ ，当点 $Q$ 在球面上变动时，点 $P$ 的轨迹形成一封闭曲面 $S$ ，求此封闭曲面 $S$ 所围成的立体 $\Omega$ 的体积。

解 方法1 设点 $Q$ 为 $(x_{0},y_{0},z_{0})$ ，则球面的切平面方程为

$$x_{0}(x - x_{0}) + y_{0}(y - y_{0}) + (z_{0} + 1)(z - z_{0}) = 0.$$

垂线方程为

$$\frac{x}{x_{0}} = \frac{y}{y_{0}} = \frac{z}{z_{0} + 1} \Rightarrow x_{0} = tx,\quad y_{0} = ty,\quad z_{0} + 1 = tz$$

代入 $x_{0}^{2} + y_{0}^{2} + (z_{0} + 1)^{2} = 4$ 及切平面方程得

$$x^{2} + y^{2} + z^{2} = \frac{4}{t^{2}},\quad x^{2} + y^{2} + z^{2} + z = t(x^{2} + y^{2} + z^{2}),$$

即 $(x^{2} + y^{2} + z^{2} + z)^{2} = 4(x^{2} + y^{2} + z^{2})(P$ 点轨迹），化为球坐标方程得 $\rho = 2 -$ $\cos\varphi$ ，因此

$$V = \int_{0}^{2\pi}d\theta\int_{0}^{\pi}\sin\varphi d\varphi\int_{0}^{2}\cos\varphi\rho^{2}d\rho = \frac{2\pi}{3}\int_{0}^{\pi}(2 - \cos\varphi)^{3}d(2 - \cos\varphi) = \frac{40\pi}{3}.$$

方法2 直接从直观角度建立曲面 $S$ 的球坐标方程 $\rho = 2 - \cos\varphi$ .

例2.39 求由方程 $(x^{2} + y^{2} + z^{2})^{2} = a^{2}(x^{2} + y^{2} - z^{2})$ 所确定的曲面 $\Sigma$ 所围空间立体 $\Omega$ 的体积.

解 由于在曲面 $\Sigma$ 的方程中，将 $x$ 换成 $- x$ ，或者将 $y$ 换成 $- y$ ，或者将 $z$ 换成 $- z$ ，其方程的形式不变，所以， $\Omega$ 关于各坐标面以及各坐标轴对称，这样， $\Omega$ 在八个卦限内占有相同体积。因此，所求体积 $V$ 为 $\Omega$ 在第一卦限内部分 $\Omega_{1}$ 的体积的八倍，即

$$V = 8\iiint_{\Omega_{1}}^{}dV.$$

在球坐标系下， $x = r\cos\theta\sin\varphi,y = r\sin\theta\sin\varphi,z = r\cos\varphi$ ，曲面 $\Sigma$ 的方程为

$$r = a\sqrt{- \cos 2\varphi}.$$

在第一卦限内，由 $- \cos 2\varphi \geq 0$ 知 $\frac{\pi}{4} \leq \varphi \leq \frac{\pi}{2}$ . 于是， $\Omega_{1}$ 可表示为

$$0 \leq \theta \leq \frac{\pi}{2},\quad\frac{\pi}{4} \leq \varphi \leq \frac{\pi}{2},\quad 0 \leq r \leq \sqrt{- \cos 2\varphi}.$$

因此，有

\$\$ \\begin{array}{l} V = 8 \\iiint\_ {\\Omega\_ {1}} \\mathrm{d} V = 8 \\int\_ {0} \^ {\\frac {\\pi}{2}} \\mathrm{d} \\theta \\int\_ {\\frac {\\pi}{4}} \^ {\\frac {\\pi}{2}} \\mathrm{d} \\varphi \\int\_ {0} \^ {\\sqrt {- \\cos 2 \\varphi}} r \^ {2} \\sin \\varphi \\mathrm{d} r = \\frac {4}{3} \\pi a \^ {3} \\int\_ {\\frac {\\pi}{4}} \^ {\\frac {\\pi}{2}} (1 - 2 \\cos\^ {2} \\varphi) \^ {\\frac {3}{2}} \\sin \\varphi \\mathrm{d} \\varphi \\\\ \\frac {t = \\sqrt {2} \\cos \\varphi}{3} \\frac {2 \\sqrt {2}}{3} \\pi a \^ {3} \\int\_ {0} \^ {1} (1 - t \^ {2}) \^ {\\frac {3}{2}} \\mathrm{d} t \\xlongequal {t = \\sin u} \\frac {2 \\sqrt {2}}{3} \\pi a \^ {3} \\int\_ {0} \^ {\\frac {\\pi}{2}} \\cos\^ {4} u \\mathrm{d} u \\\\ = \\frac {2 \\sqrt {2}}{3} \\pi a \^ {3} \\cdot \\frac {3 \\cdot 1}{4 \\cdot 2} \\cdot \\frac {\\pi}{2} = \\frac {\\sqrt {2}}{8} \\pi a \^ {3}. \\end{array} \$\$

注 曲面 $\Sigma$ 是由 $yOz$ 平面内的双扭线 $C:(y^{2} + z^{2})^{2} = a^{2}(y^{2} - z^{2})$ 绕 $z$ 轴旋转一周所确定的曲面.

例2.40 一个底半径为1、高为6的开口圆柱形水桶，在距底为2处有两个小孔，两小孔的连线与水桶轴线相交，试问该桶最多能盛多少水？

解 由题意, 水桶平放时最多盛水量为 $\pi \cdot 1^{2} \cdot 2 = 2\pi$ . 欲使盛水量增加, 则水桶必须倾斜, 使水平面通过两孔连线. 当水平面与底面倾角达到最大时, 盛水量就最大. 此时, 通过两孔连线的水面与桶口边缘只有一个交点. 如图 2.2 所示, 水面应为过点 $A(1,0,2)、B( - 1,0,2)$ 与 $C(0,1,6)$ 的平面, 其方程为

$\left| \begin{matrix}
x - 1 & y - 0 & z - 2 \\
 - 1 - 1 & 0 - 0 & 2 - 2 \\
0 - 1 & 1 - 0 & 6 - 2
\end{matrix} \right| = 0$ ，即 $z = 4y + 2.$ 又由 $z \geq 0$ 知 $y \geq - \frac{1}{2}$ ，于是，当桶倾斜使得水桶盛水最多时，水在桶底留下的浸痕区域 $D$ 在图中所示坐标系下可表示为 $x^{2} + y^{2} \leq 1,y \geq - \frac{1}{2}$ 因此，最大盛水量为

$$\begin{aligned}
V & = \iint_{D}^{}(4y + 2)d\sigma = \int_{- \frac{1}{2}}^{1}dy\int_{- \sqrt{1 - y^{2}}}^{\sqrt{1 - y^{2}}}(4y + 2)dx \\
 & = \frac{3\sqrt{3}}{2} + \frac{4}{3}\pi.
\end{aligned}$$

例 2.41 在高为 H、底半径为 R，且密度均匀（密度 $\mu$ 为常数）的圆柱体中心轴上有一单位质点，它距圆柱体底面高度为 a，求圆柱体对质点的引力。

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId37.jpg){width="6.0in" height="11.25423665791776in"}

图2.2

解 建立如图 2.3 所示的坐标系, 则圆柱体为 $\Omega:x^{2} + y^{2} \leq R^{2},0 \leq z \leq H$ . 由于圆柱体的密度均匀, 由对称性知 $F_{x} = F_{y} = 0$ ,

$$\begin{aligned}
F_{z} & = \iiint_{\Omega}^{}G\mu\frac{z - a}{\lbrack x^{2} + y^{2} + (z - a)^{2}\rbrack^{\frac{3}{2}}}dV \\
 & = G\mu\int_{0}^{2\pi}d\theta\int_{0}^{R}\rho d\rho\int_{0}^{H}\frac{z - a}{\lbrack\rho^{2} + (z - a)^{2}\rbrack^{\frac{3}{2}}}dz \\
 & = 2\pi G\mu\int_{0}^{R}\rho d\rho\int_{0}^{H}\frac{z - a}{\lbrack\rho^{2} + (z - a)^{2}\rbrack^{\frac{3}{2}}}dz \\
 & = 2\pi G\mu\int_{0}^{H}(z - a)dz\int_{0}^{R}\frac{\rho}{\lbrack\rho^{2} + (z - a)^{2}\rbrack^{\frac{3}{2}}}d\rho \\
 & = 2\pi G\mu\int_{0}^{H}\left( \frac{1}{|z - a|} - \frac{1}{\sqrt{R^{2} + (z - a)^{2}}} \right)(z - a)dz.
\end{aligned}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId40.jpg){width="4.555555555555555in" height="6.388888888888889in"}

图2.3

情形1 当 $a \geq H$ 时，有

$$\begin{aligned}
F_{z} & = 2\pi G\mu\int_{0}^{H}\left( - 1 - \frac{z - a}{\sqrt{R^{2} + (z - a)^{2}}} \right)dz \\
 & = 2\pi G\mu\left( - H - \sqrt{R^{2} + (H - a)^{2}} + \sqrt{R^{2} + a^{2}} \right).
\end{aligned}$$

情形2 当 $0 \leq a < H$ 时，有

$$\begin{matrix}
F_{z} = 2\pi G\mu\int_{0}^{a}\left( - 1 - \frac{z - a}{\sqrt{R^{2} + (z - a)^{2}}} \right)dz + 2\pi G\mu\int_{a}^{H}\left( 1 - \frac{z - a}{\sqrt{R^{2} + (z - a)^{2}}} \right)dz \\
 = 2\pi G\mu(H - 2a - \sqrt{R^{2} + (H - a)^{2}} + \sqrt{R^{2} + a^{2}}).
\end{matrix}$$

注 特别, 当 $a \rightarrow + \infty$ 时,

$$\lim_{a \rightarrow + \infty}F_{z} = \lim_{a \rightarrow + \infty}2\pi G\mu( - H - \sqrt{R^{2} + (H - a)^{2}} + \sqrt{R^{2} + a^{2}}) = 0.$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId43.jpg){width="6.0in" height="5.613860454943132in"}

图2.4

例2.42 设空间 $\Omega$ 由 $x^{2} + y^{2} \leq a^{2}$ $y^{2} + z^{2} \leq a^{2},z^{2} + x^{2} \leq a^{2}$ 所确定，求 $\Omega$ 的体积 $V$ 和表面积 $A$

解（1）先求体积.由对称性， $\Omega$ 由3个坐标面等分为8份，而第一卦限内的部分又被平面 $y = x$ 所平分.由图2.4知， $\Omega$ 的十六分之一部分是由平面 $z = 0,y = 0,y = x$ 以及圆柱面 $x^{2} + y^{2} = a^{2},z^{2} + x^{2} = a^{2}$ 所围成的曲顶柱体，于是， $\Omega$ 的体积

$$V = 16\iint_{D}^{}\sqrt{a^{2} - x^{2}}d\sigma,$$

其中 $D$ 是在第一象限内由圆周 $x^{2} + y^{2} = a^{2}$ 与直线 $y = x$ 及 $x$ 轴所围成的闭区域. 故

$$V = 16\int_{0}^{\frac{\pi}{4}}d\theta\int_{0}^{a}\sqrt{a^{2} - \rho^{2}\cos^{2}\theta}\rho d\rho = \frac{16}{3}a^{3}\int_{0}^{\frac{\pi}{4}}\frac{1 - \sin^{3}\theta}{\cos^{2}\theta}d\theta = 8(2 - \sqrt{2})a^{3}.$$

(2) 再求表面积. 利用对弧长的曲线积分求柱面的表面积. 由对称性, 知

$$S = 48\int_{L}^{}zdS,$$

其中 $z = \sqrt{a^{2} - x^{2}}$ , $L$ 是在第一象限内圆周 $x^{2} + y^{2} = a^{2}$ 从点 $A(a,0)$ 到 $B\left( \frac{a}{\sqrt{2}},\frac{a}{\sqrt{2}} \right)$ 的一段弧，故

$$S = 48\int_{0}^{\frac{\pi}{4}}\sqrt{a^{2} - a^{2}\cos^{2}\theta}ad\theta = 48a^{2}\int_{0}^{\frac{\pi}{4}}\sin\theta d\theta = 24(2 - \sqrt{2})a^{2}.$$

例2.43 证明： $\frac{\pi}{4}\left( 1 - \frac{1}{e} \right) < \left( \int_{0}^{1}e^{- x^{2}}dx \right)^{2} < \frac{16}{25}.$

证 一方面,有

$$\begin{aligned}
\left( \int_{0}^{1}e^{- x^{2}}dx \right)^{2} & = \iint_{\substack{0 \leq x \leq 1 \\ 0 \leq y \leq 1}}^{}e^{- (x^{2} + y^{2})}dxdy \geq \iint_{\substack{x^{2} + y^{2} \leq 1 \\ x,y \geq 0}}^{}e^{- (x^{2} + y^{2})}dxdy \\
 & = \int_{0}^{\frac{\pi}{2}}d\theta\int_{0}^{1}e^{- \rho^{2}}\rho d\rho = \frac{\pi}{4}\left( 1 - \frac{1}{e} \right).
\end{aligned}$$

另一方面，由泰勒公式 $e^{x} = 1 + x + \frac{x^{2}}{2} + \frac{e^{\xi}}{6}x^{3} < 1 + x + \frac{x^{2}}{2}(x < 0)$ ，有

$$e^{- x^{2}} < 1 - x^{2} + \frac{x^{4}}{2},$$

所以， $\left( \int_{0}^{1}e^{- x^{2}}dx \right)^{2} < \left\lbrack \int_{0}^{1}\left( 1 - x^{2} + \frac{x^{4}}{2} \right)dx \right\rbrack^{2} = \left( 1 - \frac{1}{3} + \frac{1}{10} \right)^{2} < \frac{16}{25}.$

例2.44 设 $D:x^{2} + y^{2} \leq 1$ ，证明：

$$\frac{61}{165}\pi \leq \iint_{D}^{}\sin\sqrt{(x^{2} + y^{2})^{3}}dxdy \leq \frac{2}{5}\pi.$$

$$\text{证}\quad\iint_{D}^{}\sin\sqrt{(x^{2} + y^{2})^{3}}dxdy = \int_{0}^{2\pi}d\theta\int_{0}^{1}\rho sin\rho^{3}d\rho = 2\pi\int_{0}^{1}\rho sin\rho^{3}d\rho.$$

利用二阶及四阶泰勒公式：

$$\sin x = x - \frac{\cos\theta_{1}x}{3!}x^{3},\quad\sin x = x - \frac{x^{3}}{3!} + \frac{\cos\theta_{2}x}{5!}x^{3},\quad 0 < \theta_{1},\theta_{2} < 1,$$

得不等式

$$x - \frac{x^{3}}{3!} \leq \sin x \leq x,\quad 0 \leq x \leq 1,$$

所以， $\frac{61}{330} = \int_{0}^{1}\left( \rho^{4} - \frac{\rho^{10}}{6} \right)d\rho \leq \int_{0}^{1}\rho\sin\rho^{3}d\rho \leq \int_{0}^{1}\rho^{4}d\rho = \frac{1}{5}.$ 因此，有

$$\frac{61}{165}\pi \leq \iint_{D}^{}\sin\sqrt{(x^{2} + y^{2})^{3}}dxdy \leq \frac{2}{5}\pi.$$

例2.45 设函数 $f(x),g(x)$ 在区间 $\lbrack a,b\rbrack$ 上都连续，且都单调增加，证明：

$$\int_{a}^{b}f(x)dx\int_{a}^{b}g(x)dx \leq (b - a)\int_{a}^{b}f(x)g(x)dx.$$

证 转化为二重积分方法证明.

考虑二重积分

$$I = \int_{a}^{b}{\int_{a}^{b}\lbrack}f(x) - f(y)\rbrack\lbrack g(x) - g(y)\rbrack dxdy.$$

因为函数 $f(x),g(x)$ 在区间 $\lbrack a,b\rbrack$ 上都单调增加，则对于 $\lbrack 0,1\rbrack$ 上任何 $x,y$ 必有

$$\lbrack f(x) - f(y)\rbrack\lbrack g(x) - g(y)\rbrack \geq 0.$$

故由二重积分的保号性质知 $I \geq 0$ . 又

$$\begin{aligned}
I = & \int_{a}^{b}{\int_{a}^{b}f}(x)g(x)dxdy - \int_{a}^{b}{\int_{a}^{b}f}(x)g(y)dxdy \\
 & + \int_{a}^{b}{\int_{a}^{b}f}(y)g(y)dxdy - \int_{a}^{b}{\int_{a}^{b}f}(y)g(x)dxdy,
\end{aligned}$$

在上式右端第3、4项中将字母 $x,y$ 对调，得

$$I = 2\left( \int_{a}^{b}{\int_{a}^{b}f}(x)g(x)dxdy - \int_{a}^{b}{\int_{a}^{b}f}(x)g(y)dxdy \right).$$

则由 $I \geq 0$ 知

$$\int_{a}^{b}{\int_{a}^{b}f}(x)g(y)dxdy \leq \int_{a}^{b}{\int_{a}^{b}f}(x)g(x)dxdy.$$

将上式两端分别化为两次积分,得

$$\int_{a}^{b}f(x)dx\int_{a}^{b}g(y)dy \leq \int_{a}^{b}f(x)g(x)dx\int_{a}^{b}dy,$$

整理得 $\int_{a}^{b}f(x)dx\int_{a}^{b}g(x)dx \leq (b - a)\int_{a}^{b}f(x)g(x)dx.$

例2.46 设函数 $f(x)$ 为区间\[0,1\]上的正值连续函数，且单调减少，证明：

$$\frac{\int_{0}^{1}xf^{2}(x)dx}{\int_{0}^{1}xf(x)dx} \leq \frac{\int_{0}^{1}f^{2}(x)dx}{\int_{0}^{1}f(x)dx}.$$

证 方法 1 转化为二重积分方法证明.

由于函数 $f(x)$ 为区间 $\lbrack 0,1\rbrack$ 上的正值连续函数，则

$$\int_{0}^{1}f(x)dx > 0,\quad\int_{0}^{1}xf(x)dx > 0.$$

这样，欲证结论等价于证明

$$\int_{0}^{1}f^{2}(x)dx\int_{0}^{1}xf(x)dx - \int_{0}^{1}f(x)dx\int_{0}^{1}xf^{2}(x)dx \geq 0,$$

即证

$$\int_{0}^{1}f^{2}(x)dx\int_{0}^{1}yf(y)dy - \int_{0}^{1}f(x)dx\int_{0}^{1}yf^{2}(y)dy \geq 0,$$

亦即证

$$\int_{0}^{1}{\int_{0}^{1}y}f(x)f(y)\lbrack f(x) - f(y)\rbrack dxdy \geq 0.$$

考虑二重积分

$$I = \int_{0}^{1}{\int_{0}^{1}f}(x)f(y)(y - x)\lbrack f(x) - f(y)\rbrack dxdy.$$

因为函数 $f(x)$ 在区间 $\lbrack 0,1\rbrack$ 上单调减少，则对于 $\lbrack 0,1\rbrack$ 上任何 $x,y$ ，必有

$$(y - x)\lbrack f(x) - f(y)\rbrack \geq 0.$$

又函数 $f(x)$ 为区间 $\lbrack 0,1\rbrack$ 上的正值函数，则由二重积分的保号性质知 $I \geq 0$ 。又

$$I = \int_{0}^{1}{\int_{0}^{1}f}(x)f(y)y\lbrack f(x) - f(y)\rbrack dxdy - \int_{0}^{1}{\int_{0}^{1}f}(x)f(y)x\lbrack f(x) - f(y)\rbrack dxdy,$$

在上式右端第二项中将字母 $x,y$ 对调，得

$$\begin{aligned}
I & = \int_{0}^{1}{\int_{0}^{1}f}(x)f(y)y\lbrack f(x) - f(y)\rbrack dxdy - \int_{0}^{1}{\int_{0}^{1}f}(x)f(y)y\lbrack f(y) - f(x)\rbrack dxdy \\
 & = 2\int_{0}^{1}{\int_{0}^{1}f}(x)f(y)y\lbrack f(x) - f(y)\rbrack dxdy,
\end{aligned}$$

则由 $I \geq 0$ 知式①成立.

方法2 考虑辅助函数
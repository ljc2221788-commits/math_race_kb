chars=11430 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第5章 多元数量值函数积分学 | part=4/5
分析 若命题不成立，则两个解的差 $g(x,y)$ 是非零函数，且满足方程： $g(x,y) = \int_{0}^{x}{\int_{0}^{y}g}(u,\nu)dud\nu$ 由 $g$ 的连续性可证，这是不可能的.

解 设存在两个连续解，令 $g$ 是它们的差，则 $g$ 连续且

$$g(x,y) = \int_{0}^{x}{\int_{0}^{y}g}(u,v)dudv$$

因为 $g$ 连续，则它在给定的正方形上有界. 设 $M$ 是它的一个边界，则当 $0 \leq x \leq 1,0 \leq y \leq 1$ ，有

$$\mid g(x,y) \mid \leq \int_{0}^{x}{\int_{0}^{y} \mid}g(u,v) \mid dudv \leq \int_{0}^{x}{\int_{0}^{y}M}dudv = Mxy$$

下面证明对于任何正整数n，有

$$|g(x,y)| \leq M\frac{x^{n}}{n!}\frac{y^{n}}{n!}$$

当 $n = 1$ 的情况已证. 假定当 $n = k$ 时为真，则

$$|g(x,y)| \leq \int_{0}^{x}{\int_{0}^{y}|}g(u,v)|dudv \leq \int_{0}^{x}{\int_{0}^{y}M}\frac{u^{k}}{k!}\frac{v^{k}}{k!}dudv = M\frac{x^{k + 1}}{(k + 1)!}\frac{y^{k + 1}}{(k + 1)!}$$

由数学归纳法知①式成立.

由于对任意固定的x 与y， $\lim_{n \rightarrow \infty}M\frac{x^{n}}{n!}\frac{y^{n}}{n!} = 0$ ，所以 $|\ g(x,y)| \leq 0$ ，故 $g(x,y) = 0$ . 因而不可能存在两个不同的连续解.

## 习题 5.1

1.  D r设 为中心在原点，半径为 的圆域，求 $\lim_{r \rightarrow 0}\frac{1}{\pi r^{2}}\iint_{0}^{}e^{x^{2} - y^{2}}\cos(x + y)dxdy.$

2.  求 $\iint_{D}^{}xy\lbrack 1 + x^{2} + y^{2}\rbrack d\sigma,$ 其中 $D = \{(x,y)|x^{2} + y^{2} \leq \sqrt{2},\ x \geq 0,\ y \geq 0\}$ , 其中\[ \]· 为取整函数.

3.  计算 $\int_{0}^{1}dx\int_{\sqrt{x}}^{x}\sin\frac{\pi x}{2y}dy + \int_{2}^{4}dx\int_{\sqrt{x}}^{2}\sin\frac{\pi x}{2y}dy$

4.  计算二重积分 $\iint_{D}^{}e^{max\{ x^{2},y^{2}\}}dxdy$ ，其中 $D = \{(x,y)|0 \leq x \leq 1,0 \leq y \leq 1|\}$

5.  设函数 f( )x 在\[0,1\] 上连续，并设 $\int_{0}^{1}f(x)dx = A$ ，求 $I = \int_{0}^{1}dx\int_{x}^{1}f(x)f(y)dy$

6.  计算积分 $\iint_{D}^{}(x + y)dxdy$ ， 其中 $D = \{(x,y)|x^{2} + y^{2} \leq 2x + 2y\}$

7.  计算 $\int_{0}^{a}dx\int_{- x}^{- a + \sqrt{a^{2} - x^{2}}}\frac{1}{\sqrt{x^{2} + y^{2}}}\frac{1}{\sqrt{4a^{2} - x^{2} - y^{2}}}dy(a > 0)$

8.  计算 $\iint_{D}^{}|\sin(x - y)|d\sigma,D:0 \leq x \leq y \leq 2\pi$

9.  计算积分 $\iint_{D}^{}(x + y)d\sigma,$ ，其中 $^{1}D = \{(x,y)|y^{2} \leq x + 2,x^{2} \leq y + 2\}$

10. 已知 f( , )x y 具有二阶连续偏导数，且 $f(1,y) = f(x,1) = 0\ ,\ \iint f(x,y)dxdy = a$ ，其中$D = \left\{ (x,y)|0 \leq x \leq 1,0 \leq y \leq 1 \right\}$ ，计算二重积分 $I = \iint_{D}^{}xyf_{xy}(x,y)dxdy$

11. 设D是由直线x+y=1与两坐标轴围成的区域，求 $\iint_{D}^{}\frac{(x + y)ln(1 + y/x)}{\sqrt{1 - x - y}}dxdy$

12. 计算积分 $\iint_{D}^{}\frac{\ dx^{2}}{\ dy}sin(xy)d\sigma,$ ，其中 $D = \{(x,y)|0 < \frac{\pi y}{2} \leq x^{2} \leq \pi y,0 < x \leq y^{2} \leq 2x\}$

13. 设有一半径为R，高维H的圆柱形容器，盛有高 $\frac{2}{3}H$ 的水，放在离心机上高速旋转，因受离心力的作用，水面呈抛物面形，问当水刚要溢出容器时，液面的最低点在何处？

14. 求曲面 $(z + 1)^{2} = (x - z - 1)^{2} + y^{2}$ 与平面z =0所围成立体的体积.

15. 设f (x)在(-∞, +∞)上连续，且 $f(t) = 2\iint_{x^{2} + \nu^{2} \leq t^{2}}^{}(x^{2} + y^{2})f(\sqrt{x^{2} + y^{2}})dxdy + t^{4}$ . 求 f (t).

16. 设函数 f( )t 在 $\lbrack 0, + \infty)$ 上连续，且满足方程 $f(t) = e^{4\pi t^{2}} + \iint_{x^{2} + y^{2} \leq 4t^{2}}^{}f\left( \frac{1}{2}\sqrt{x^{2} + y^{2}} \right)dxdy,$ , 求$\lim_{t \rightarrow 0}(f(t))^{\frac{1}{t^{2}}}$

17. 设 ：D $0 \leq x \leq 2,0 \leq y \leq 2,$ ,（1）求 $B = \iint_{D}^{}|xy - 1|dxdy$

（2） ( , )f x y D设 在 上连续，且 $\iint_{D}^{}f(x,y)dxdy = 0,\ \iint_{D}^{}xyf(x,y)dxdy = 1$ , 试证：存在 $(\xi,\eta) \in D$ 使 $f(\xi,\eta)| \geq \frac{1}{B}$

18. 设 $f(x) \in C\lbrack 0,1\rbrack$ 且正值递减，试证： $\frac{\int_{0}^{1}xf^{2}(x)dx}{\int_{0}^{1}xf(x)dx} \leq \frac{\int_{0}^{1}f^{2}(x)dx}{\int_{0}^{1}f(x)dx}$

19. 证明 $\frac{\pi}{4}(1 - e^{- 1}) < \left( \int_{0}^{1}e^{- x^{2}}dx \right)^{2} < \frac{\pi}{4}(1 - e^{- \sqrt{2}})$

20. 证明 $1 \leq \iint_{D}^{}(\cos x^{2} + \sin y^{2})dxdy \leq \sqrt{2}$ ，其中D： $0 \leq x \leq 1,0 \leq y \leq 1$

21. 设 $f(x) \in C\lbrack 0, + \infty)$ ，且满足 $\forall x,y \geq 0$ ，有 $f(x)f(y) \leq xf\left( \frac{y}{2} \right) + yf\left( \frac{x}{2} \right)$ ，试证： $\int_{0}^{x}f(t)dt \leq 2x^{2}$

## 5.2 三重积分

三重积分的计算与二重积分的计算类似，是化为累次积分进行的. 由于积分变量更多，积分顺序的选取方式也更多，不同方式对积分的难易有很大的影响 为便于计算，首先要根据积分区域的形状以及被积函数的特点选择适当的坐标系. 在选定坐标系后再确定化累次积分的方法. 在直角坐标或柱面坐标系中常用方法有两种：

一是"先一后二法（投影法）"，即先计算某坐标轴方向的一个定积分（由区域的边界曲面定限），再算投影区域上的二重积分，如

$$\iiint_{\Omega}^{}f(x,y,z)dV = \iint_{D}^{}dxdy\int_{z_{1}(x,y)}^{z_{2}(x,y)}f(x,y,z)dz$$

其中 $z = z_{1}(x,y),z = z_{2}(x,y)$ 是区域Ω 的下、上边界曲面，D 是Ω 在xoy 面上的投影区域. 当D 是圆（环）形区域时，常选用极坐标，也就是空间的柱面坐标.

二是"先二后一法（平行截面法）"，即先计算平行截面区域上的二重积分，再算其垂直方向上的定积分，如

$$\iiint_{\Omega}^{}f(x,y,z)dV = \int_{c}^{d}dz\iint_{D(z)}^{}f(x,y,z)dxdy$$

其中 $\lbrack c,d\rbrack$ 是区域Ω 在区域z 轴上的投影区间， $D(z)$ 是过点 $(0,0,z)(z \in \lbrack c,d\rbrack)$ 与 $xOy$ 面平行的平面与Ω 相截得的平面区域，当 $D(z)$ 是圆（环）形区域时，常选用极坐标（柱面坐标）.

在球面坐标系中通常是以过原点的射线去穿积分区域Ω 而确定积分限，化为先对径向变量r，再对其余两个变量的三次积分.

$$\iiint_{\Omega}^{}f(x,y,z)dV = \iiint_{\Omega}^{}f(r\sin\theta\cos\varphi,r\sin\theta\sin\varphi,r\cos\theta)r^{2}\sin\theta drd\theta d\varphi$$

除了坐标系与积分顺序的选择，还要注意利用积分区域的对称性和被积函数关于变量的奇偶性与对称性来简化计算.

例 1 计算 $\iiint_{\Omega}^{}\frac{1}{x^{2} + y^{2}}dV$ ，其中 Ω 是由；六个顶点 A B C D E (1, 0, 0), (1,1, 0), (1,1, 2), (2, 0, 0), (2, 2, 0) ，F(2,2,4) 组成的三棱锥台.

分析 Ω 的边界曲面是平面，选直角坐标系计算为宜. 用投影法计算，关键是要求出上顶的平面方程与Ω 在 $xOy$ 平面上的投影区域

解 如图5.14 所示，Ω在 面上的投影为梯形xOy ABED. Ω 是以梯形 ABED 为底，以梯形 ACFD 为顶的柱体. 由于 梯形 所在ACFD平面过 轴x , 设其方程为 $ay + bz = 0,$ ,平面又过 $C(1,1,2)$ 点，得其方程为$z - 2y = 0$ . 所以积分区域为 $\Omega:0 \leq z \leq 2y;\ 0 \leq y \leq x;\ 1 \leq x \leq 2$

$$\begin{aligned}
\iiint_{\Omega}^{}\frac{1}{x^{2} + y^{2}}dv & = \int_{1}^{2}dx\int_{0}^{x}\frac{1}{x^{2} + y^{2}}dy\int_{0}^{2y}dz \\
 & = \int_{1}^{2}dx\int_{0}^{x}\frac{2y}{x^{2} + y^{2}}dy = \int_{1}^{2}\lbrack\ln(2x^{2}) - \ln x^{2}\rbrack dx = \ln 2.
\end{aligned}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId192.jpg){width="4.333333333333333in" height="3.5277777777777777in"}

图 5.14

评注 当积分区域由平面，柱面，抛物面等围成时，宜选用直角坐标系中的"先一后二法"计算.例2 计算 $I = \int_{\Omega}^{}\iint(x - y)^{2}dxdydz,$ Ω其中 ： $x^{2} + y^{2} + (z - a)^{2} \leq a^{2},z \geq \sqrt{x^{2} + y^{2}}$

分析 积分区域由球面与锥面所围成，选球面坐标计算较好. 首先需将曲面方程化为球面坐标形式并根据图形确定积分限. 要注意利用对称性简化计算

解 为便于比较，这里用球坐标，柱坐标，直角坐标分别作出计算.

$$I = \iiint_{\Omega}^{}\left( x^{2} + y^{2} \right)dxdydz - 2\iiint_{\Omega}^{}xydxdydz$$

由于积分区域 关于Ω $x = 0$ 对称，则 $\iiint xydxdydz = 0$

（1）用球坐标计算

在球坐标系中， Ω的边界曲面 $x^{2} + y^{2} + (z - a)^{2} = a^{2}$ 与 $z = \sqrt{x^{2} + y^{2}}$ 的方程分别为 $r = 2a\cos\theta$ 与

$\theta = \frac{\pi}{4}$ . 如图5.15所示，可得区域的球坐标表示Ω： $\left\{ \begin{matrix}
0 \leq r \leq 2a\cos\theta \\
0 \leq \theta \leq \frac{\pi}{4} \\
0 \leq \varphi \leq 2\pi
\end{matrix} \right.\$

于是

$$\begin{matrix}
I = \iiint_{\Omega}^{}(x^{2} + y^{2})dxdydz = \int_{0}^{2\pi}d\varphi\int_{0}^{\frac{\pi}{4}}d\theta\int_{0}^{2a\cos\theta}r^{4}\sin^{3}\theta dr \\
 = 2\pi \cdot \frac{32a^{5}}{5}\int_{0}^{\frac{\pi}{4}}\cos^{5}\theta\sin^{3}\theta d\theta = \frac{11}{30}\pi a^{5}.
\end{matrix}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId195.jpg){width="4.055555555555555in" height="4.680555555555555in"}

图 5.15

（2）用柱坐标计算

在柱坐标系中，曲面 $x^{2} + y^{2} + (z - a)^{2} = a^{2}$ 与 $z = \sqrt{x^{2} + y^{2}}$ 的方程分别为 $z = a + \sqrt{a^{2} - \rho^{2}}$ 与 $z = \rho$ 由 $\left\{ \begin{matrix}
z = a + \sqrt{a^{2} - \rho^{2}} \\
z = \rho
\end{matrix} \right.\$ z消去 得 $\rho = a$ . 所以Ω 在xOy面的投影区域 $D_{xy}:\ \left\{ 0 \leq \rho \leq a \right.\$ 2 2( )d d dI x y x y z = + =∫∫∫ 0 2 dπ ∫ 0 2 2 3 d da a a z + -∫V2= π∫ ( )3 2 2 11 da a a + - - = 5aπ

## （3）用直角坐标计算

Ω 介于两平行平面z =0与 $z = 2a$ 之间，用平行于这两个平面的平面去截Ω 所得的截面区域为

$$D_{z}:\left\{ \begin{matrix}
\{(x,y)|x^{2} + y^{2} \leq z^{2}\},\quad 0 \leq z \leq a \\
\{(x,y)|x^{2} + y^{2} \leq 2az - z^{2}\},a \leq z \leq 2a
\end{matrix} \right.\ $$

由先二后一法，有

$$\begin{matrix}
I = \int_{0}^{2a}dz\iint_{D_{z}}^{}(x^{2} + y^{2})d\sigma = \int_{0}^{a}dz\int_{0}^{2\pi}d\varphi\int_{0}^{z}\rho^{3}d\rho + \int_{a}^{2a}dz\int_{0}^{2\pi}d\varphi\int_{0}^{\sqrt{2az - z^{2}}}\rho^{3}d\rho \\
 = \frac{\pi}{10}a^{5} + \frac{4\pi}{15}a^{5} = \frac{11}{30}\pi a^{5}
\end{matrix}$$

评注 （1）当积分区域由旋转曲面所围成，被积函数形如 $f(x^{2} + y^{2})g\left( \frac{y}{x} \right)$ 时，常用柱坐标计算；当积分区域由球面、圆锥面等所围成，被积函数形如 $f(x^{2} + y^{2} + z^{2})g\left( \frac{z}{\sqrt{x^{2} + y^{2}}} \right)$ 时，常用球坐标计算；当积分区域介于两平行平面之间，且被积函数在平行于这两个平面的截面区域上易于积分，常用"先二后一法"计算.

（2）直角坐标与柱坐标中的"先一后二法"（也叫投影法）确定"先一"的积分限时，是用平行于坐标轴的直线去穿积分区域来确定；球坐标中积分限的确定是作一条从原点出发的射线去穿积分区域来确定. 计算中要注意各自不同的定限方法.

例3 计算 $I = \int_{- 1}^{1}dx\int_{0}^{\sqrt{1 - x^{2}}}dy\int_{1}^{1 + \sqrt{1 - x^{2} - y^{2}}}\frac{1}{\sqrt{x^{2} + y^{2} + z^{2}}}dz$

分析 若直接计算，则积分较困难，易知积分区域是球形区域的一部分，被积函数是$f(x^{2} + y^{2} + z^{2})$ 的类型，选用球面坐标计算为好.

解 积分区域为 $\Omega:\ 1 \leq z \leq 1 + \sqrt{1 - x^{2} - y^{2}},\ 0 \leq y \leq \sqrt{1 - x^{2}}, - 1 \leq x \leq 1$

如图 5.16 所示，在球坐标系中边界曲面 $z = 1 + \sqrt{1 - x^{2} - y^{2}}$ 和 $z = 1$ 的方程为 $r = 2\cos\theta,r = \frac{1}{\cos\theta}$ 两曲面的交线满足 $\theta = \frac{\pi}{4}$ . 积分区域为

$$\Omega:\frac{1}{\cos\theta} \leq r \leq 2\cos\theta,0 \leq \theta \leq \frac{\pi}{4},0 \leq \varphi \leq \pi.$$

所以

$$\begin{matrix}
I = \iiint_{\Omega}^{}\frac{1}{r}r^{2}\sin\theta d\theta d\varphi dr = \int_{0}^{\pi}d\varphi\int_{0}^{\frac{\pi}{4}}\sin\theta d\theta\int_{\frac{1}{\cos\theta}}^{2\cos\theta}rdr \\
 = \frac{1}{2}\pi\int_{0}^{\frac{\pi}{4}}\sin\theta\left( 4\cos^{2}\theta - \frac{1}{\cos^{2}\theta} \right)d\theta = \frac{\pi}{6}(7 - 4\sqrt{2})
\end{matrix}$$

例4 计算积分 $\iint_{\Omega}^{}\left( \frac{x}{a} + \frac{y}{b} + \frac{z}{c} \right)^{2}dV,\Omega:x^{2} + y^{2} + z^{2} \leq R^{2}$

分析 Ω 为球域，利用球面坐标计算，利用对称性可使计算更简便.

解

$$I = \iiint_{\Omega}^{}\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} + \frac{2xy}{ab} + \frac{2yz}{bc} + \frac{2zx}{ca} \right)dV$$

由 ${\mathbb{F}}\Omega$ 关于三坐标面均对称性，则

$$\iiint_{\Omega}^{}\frac{2xy}{ab}dV = \iiint_{\Omega}^{}\frac{2yz}{bc}dV = \iiint_{\Omega}^{}\frac{2zx}{ca}dV = 0$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId199.jpg){width="3.2916666666666665in" height="4.069444444444445in"}

再由 $\Omega$ 关于 $x,y,z$ 轮换对称，有

图 5.16

$$\iiint_{\Omega}^{}x^{2}dV = \iiint_{\Omega}^{}y^{2}dV = \iiint_{\Omega}^{}z^{2}dV$$

因此

$$\begin{matrix}
I = \frac{1}{a^{2}}\iiint_{\Omega}^{}x^{2}dV + \frac{1}{b^{2}}\iiint_{\Omega}^{}y^{2}dV + \frac{1}{c^{2}}\iiint_{\Omega}^{}z^{2}dV \\
 = \left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\iiint_{\Omega}^{}x^{2}dV = \frac{1}{3}\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\iiint_{\Omega}^{}(x^{2} + y^{2} + z^{2})dV \\
 = \frac{1}{3}\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\int_{0}^{2\pi}d\varphi\int_{0}^{\pi}d\theta\int_{0}^{R}r^{2} \cdot r^{2}\sin\theta dr = \frac{4}{15}\pi R^{5}\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)
\end{matrix}$$

评注 （1）三重积分的对称性与二重积分完全类似，见第5.1节例6评注.

（2）轮换对称性：若积分区域Ω 的边界曲面中的 $x,\ y,\ z$ 依次轮换 $x \rightarrow y \rightarrow z \rightarrow x$ ，其方程不变，则称Ω 关于 $x,\ y,\ z$ 具有轮换对称性. 此时有

$$\iiint_{\Omega}^{}f(x,y,z)dV = \iiint_{\Omega}^{}f(y,z,x)dV = \iiint_{\Omega}^{}f(z,x,y)dV.$$

例5 设Ω 是由曲面 $z = y^{2},z = 4y^{2}(y > 0)$ ，平面 $z = x,z = 2x$ 及 $z = 2$ 所围成的区域. 计算下列积分：（1） $\int_{\Omega}^{}\iint x^{2}dxdydz\ ;\ (2)\ \iint\int_{\Omega}^{}\frac{z\sqrt{z}}{y^{3}}cos\frac{z}{y^{2}}dxdydz$

分析 （1）积分区域由柱面与平面所围成，宜选用直角坐标先对x积分，再将Ω 向 $yOz$ 面投影作二重积分； Az

（2）由于被积函数直接作积分困难，不能采用（1）中的方法. 可利用换元积分法，化简被积函数再作积分.

解（1）如图5.17所示，Ω 在 $yOz$ 面上的投影区域为D： $\left\{ \begin{matrix}
\frac{1}{2}\sqrt{z} \leq y \leq \sqrt{z} \\
0 \leq z \leq 2
\end{matrix} \right.\$ 所以

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId202.jpg){width="3.25in" height="3.361111111111111in"}

$$I_{1} = \iint_{D}^{}dydz\int_{\frac{1}{2}z}^{z}x^{2}dx = \int_{0}^{2}dz\int_{\frac{1}{2}\sqrt{z}}^{\sqrt{z}}dz\int_{\frac{1}{2}z}^{z}x^{2}dx = \frac{14}{27}\sqrt{2}$$

图 5.17

（2）令 $u = \frac{z}{y^{2}},\nu = \frac{z}{x},z = z$ ，即 $x = \frac{z}{\nu},\ y = \sqrt{\frac{z}{u}},\ z = z$ ，则Ω 变成

$$\bar{\Omega}:0 \leq z \leq 2,1 \leq v \leq 2,1 \leq u \leq 4.$$

且
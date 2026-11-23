chars=11276 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第6章 多元向量值函数积分学 | part=4/11
解 方法 1 由 $\left\{ \begin{aligned}
x^{2} + y^{2} + z^{2} & = 5 \\
z = x^{2} + y^{2} + 1
\end{aligned} \right.\$ ，联立求解得 z=2, z=-3，由于 z\>0，所以 z=-3 舍去， $\Gamma$ 的方程可化简为 $\left\{ \begin{aligned}
x^{2} + y^{2} & = 1 \\
z & = 2
\end{aligned} \right.\$ ，其参数方程为 $\left\{ \begin{aligned}
x & = \cos t \\
y & = \sin t(t:2\pi \rightarrow 0). \\
z & = 2
\end{aligned} \right.\$ 所以

$$I = \int_{2\pi}^{0}\lbrack - 2\cos^{2}t\sin^{2}t + \cos t\rbrack dt = \frac{\pi}{2}$$

方法 2 利用斯托克斯公式化为曲面积分计算.

取以 $\Gamma$ 为边界的有向曲面 $S:z = 2$ 的下侧，其法向量为 $n = (0,0, - 1)$ ， $S$ 在 $xOy$ 面的投影区域为 $D_{xy}:x^{2} + y^{2} \leq 1$ ，于是

$$\begin{matrix}
I = \oint_{\Gamma}^{}x^{2}yzdx + (x^{2} + y^{2})dy + (x + y + 1)dz = \iint_{S}^{}\left| \begin{matrix}
dydz & dzdx & dxdy \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
x^{2}yz & x^{2} + y^{2} & x + y + 1
\end{matrix} \right| \\
 = \iint_{S}^{}dydz + (x^{2}y - 1)dzdx + (2x - x^{2}z)dxdy = \iint_{D_{xy}}^{}(1,x^{2}y - 1,2x - 2x^{2}) \cdot (0,0, - 1)dxdy \\
 = \iint_{D_{xy}}^{}( - 2x + 2x^{2})dxdy = \frac{\pi}{2}
\end{matrix}$$

评注 注意有向曲面 S 的选取不是唯一的，S 的侧与其边界曲线 $\Gamma$ 的正向要符合右手法则.

例 17 求 $I = \oint_{L}^{}(y^{2} + z^{2})\, dx + (z^{2} + x^{2})\, dy + (x^{2} + y^{2})\, dz$ ，其中 L 是球面 $x^{2} + y^{2} + z^{2} = 2bx$ 与柱面

$x^{2} + y^{2} = 2ax(b > a > 0)$ 的交线 $(z \geq 0)$ ，L的方向规定为沿L的方向运动时，从z轴正向往下看，曲线L所围球面部分总在左边.

分析 通过写出曲线 L 的参数方程去计算积分较困难，可利用斯托克斯公式，选择 L 所在的球面为积分曲面；在积分的计算中要充分利用 "对称性".

解 记 $\Sigma$ 为曲线 L 所围球面部分的外侧（如图 6.9 所示）． $\Sigma$ 所在侧的单位法向量为 $e_{n} = \left( \frac{x - b}{b},\frac{y}{b},\frac{z}{b} \right)$ ．由斯托克斯公式，有

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId62.jpg){width="4.680555555555555in" height="4.180555555555555in"}

图6.9

$$\begin{matrix}
I = \iint_{\Sigma}^{}\left| \begin{matrix}
\frac{x - b}{b} & \frac{y}{b} & \frac{z}{b} \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
y^{2} + z^{2} & z^{2} + x^{2} & x^{2} + y^{2}
\end{matrix} \right|dS \\
 = 2\iint_{\Sigma}^{}\left\lbrack \frac{x - b}{b} \cdot (y - z) + \frac{y}{b}(z - x) + \frac{z}{b}(x - y) \right\rbrack dS = 2\iint_{\Sigma}^{}(z - y)dS
\end{matrix}$$

由于曲面 $\Sigma$ 关于 xOz 平面对称，故 $\iint_{\Sigma}^{}y\, dS = 0$ ， $\Sigma$ 在 xOy 平面上的投影区域为 $D:x^{2} + y^{2} \leq 2ax$ 。则

$$I = 2\iint_{\Sigma}^{}(z - y)dS = 2\iint_{\Sigma}^{}zdS = 2\iint_{D}^{}\frac{z}{\frac{z}{b}}dxdy = 2b(\pi a^{2}) = 2\pi a^{2}b$$

评注 曲线 $L$ 的参数方程为 $\left\{ \begin{matrix}
x = a + a\cos t \\
y = a\sin t \\
z = \sqrt{2a(b - a)(1 + \cos t)}
\end{matrix} \right.\$ ， $t \in \lbrack 0,2\pi\rbrack$ ，若直接代入曲线积分计算则是较为困难的。

例 18 在变力 F = yz i + zx j + xy k 的作用下，质点由原点沿直线运动到椭球面 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1$ 上第一卦限的点 $M(\xi,\eta,\zeta)$ ，问 $\xi,\eta,\zeta$ 取何值时，力 F 所作的功 W 最大？并求出 W 的最大值.

分析 需先求出质点由原点沿直线运动到椭球面上第一卦限的点 $M(\xi,\eta,\zeta)$ 时，在变力 $\mathbf{F}$ 的作用下所作的功 $W(\xi,\eta,\zeta)$ ，然后再求目标函数 $W(\xi,\eta,\zeta)$ 在条件 $\frac{\xi^{2}}{a^{2}} + \frac{\eta^{2}}{b^{2}} + \frac{\zeta^{2}}{c^{2}} = 1$ 下的极值.

解 直线 $\overline{OM}$ 方程为 $x = \xi t,y = \eta t,z = \zeta t,t$ 从0到1，质点由原点沿直线运动点 $M(\xi,\eta,\zeta)$ 力 $F$ 所作的功 $W$ 为

$$W = \int_{\overline{OM}}^{}yzdx + zxdy + xydz = \int_{0}^{1}3\xi\eta\zeta t^{2}dt = \xi\eta\zeta,$$

为了求功 $W = \xi\eta\zeta$ 在条件 $\frac{\xi^{2}}{a^{2}} + \frac{\eta^{2}}{b^{2}} + \frac{\zeta^{2}}{c^{2}} = 1$ ( $\xi \geq 0,\eta \geq 0,\zeta \geq 0$ ) 下的极值，用拉格朗日乘数法，令

由

$$\begin{matrix}
\mathbf{F}(\xi,\eta,\zeta,\lambda) = \xi\eta\zeta + \lambda\left( \frac{\xi^{2}}{a^{2}} + \frac{\eta^{2}}{b^{2}} + \frac{\zeta^{2}}{c^{2}} - 1 \right), \\
\left\{ \begin{matrix}
F_{\xi} = \eta\zeta + \lambda\frac{2\xi}{a^{2}} = 0 \\
F_{\eta} = \xi\zeta + \lambda\frac{2\eta}{b^{2}} = 0 \\
F_{\zeta} = \xi\eta + \lambda\frac{2\zeta}{c^{2}} = 0 \\
F_{\lambda} = \frac{\xi}{a^{2}} + \frac{\eta^{2}}{b^{2}} + \frac{\zeta^{2}}{c^{2}} - 1 = 0
\end{matrix} \right.\ 
\end{matrix}$$

得 $\frac{\xi^{2}}{a^{2}} = \frac{\eta^{2}}{b^{2}} = \frac{\zeta^{2}}{c^{2}}$ ，从而 $\frac{\xi^{2}}{a^{2}} = \frac{\eta^{2}}{b^{2}} = \frac{\zeta^{2}}{c^{2}} = \frac{1}{3}$ ，于是得 $\xi = \frac{a}{\sqrt{3}},\eta = \frac{b}{\sqrt{3}},\zeta = \frac{c}{\sqrt{3}}.$

由于驻点 $\left( \frac{a}{\sqrt{3}},\frac{b}{\sqrt{3}},\frac{c}{\sqrt{3}} \right)$ 唯一，且该实际问题最值存在，该点必为所求的最值点，故质点由原点沿直线运动到点 $M\left( \frac{a}{\sqrt{3}},\frac{b}{\sqrt{3}},\frac{c}{\sqrt{3}} \right)$ 时，力 $F$ 所作的功 $W$ 最大，功的最大值为 $W_{\max} = \frac{\sqrt{3}}{9}abc$ .

## 习题6.1

1.  设 $L$ 为封闭曲线 $|x| + |x + y| = 1$ 的正向一周，计算 $\oint_{L}^{}x^{2}y^{2}dx - \cos(x + y)dy.$

2.  设质点在力 $F = \frac{- y - x^{2}}{x^{2} + y^{2} + 2|xy|}i + \frac{x + y^{2}}{x^{2} + y^{2} + 2|xy|}j$ 作用下沿闭曲线 $|x| + |y| = 1$ 逆时针方向运动一周，求力 $F$ 所做的功.

3.  计算 $\int_{C}^{}(2xy^{3} - y^{2}\cos x)\, dx + (1 + xy - 2y\sin x + 3x^{2}y^{2})\, dy$ ，其中 $C$ 为抛物线 $2x = \pi y^{2}$ 从点 $(0,0)$ 到点 $\left( \frac{\pi}{2},1 \right)$ 的一段弧.

4.  计算 $I = \int_{L}^{}\frac{(x - y)\, dx + (x + 4y)\, dy}{x^{2} + 4y^{2}}$ ，其中 $L$ 从点(1,0)沿上半圆周 $x^{2} + y^{2} = 1$ 到点(-1,0).

5.  计算 $\oint_{L}^{}\frac{x\, dy - y\, dx}{4x^{2} + y^{2}}$ 其中 $L$ 是以(1,0)为中心，半径为 $R( \neq 0,1)$ 的逆时针方向的圆.

6.  计算 $\int_{L}^{}\frac{\left( x - \frac{1}{2} - y \right)dx + \left( x - \frac{1}{2} + y \right)dy}{\left( x - \frac{1}{2} \right)^{2} + y^{2}}$ , 其中 $L$ 是由点 $(0, - 1)$ 到点 $(0,1)$ 经过圆 $x^{2} + y^{2} = 1$ 的右半

部分的路径.

7.  设函数 $f(x)$ 和 $g(x)$ 有连续导数，且 $f(0) = 1,g(0) = 0,L$ 为平面上任意简单光滑闭曲线，L 围成的平面区域为 D，已知 $\oint_{L}^{}y\lbrack x - f(x)\rbrack dx + \lbrack yf(x) + g(x)\rbrack dy = \iint_{D}^{}yg(x)d\sigma$ ，求函数 $f(x)$ 和 $g(x)$ .

8.  设 $u(x,y)$ 于圆盘 $D:x^{2} + y^{2} \leq \pi$ 内有二阶连续偏导数，且 $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = e^{\pi - x^{2} - y^{2}}\sin(x^{2} + y^{2})$ ，记 $D$ 的正向边界曲线为 $\partial D,\partial D$ 的外法线向量为 $\mathbf{n}$ ，求 $\int_{\partial D}^{}\frac{\partial u}{\partial n}ds$ .

9.  设积分 $\oint_{L}^{}2\lbrack xf(y) + g(y)\rbrack dx + \lbrack x^{2}g(y) + 2xy^{2} - 2xf(y)\rbrack dy = 0$ ，其中 $L$ 为任一条平面曲线。求：

（1）可微函数 $f(y),g(y)$ ，已知 $f(0) = - 2,g(0) = 1$ .

(2) 沿 L 从原点 $(0,0)$ 到点 $M\left( \pi,\frac{\pi}{2} \right)$ 的曲线积分.

<!-- -->

10. 设函数 $P(x,y),Q(x,y)$ 在光滑曲线 $\Gamma$ 上可积， $L$ 为 $\Gamma$ 的弧长，而 $M = \max_{(x,y) \in \Gamma}\sqrt{P^{2} + Q^{2}}$ . 试证： $\left| \int_{\Gamma}^{}P\, dx + Q\, dy \right| \leq ML$ .

11. 设 C 是圆周 $(x - 1)^{2} + (y - 1)^{2} = 1$ ，取逆时针方向，又 $f(x)$ 为正值连续函数。试证：

$$\oint_{C}^{}xf(y)dy - \frac{y}{f(x)}dx \geq 2\pi.$$

12. 设 $du = \frac{(x + y - z)(dx + dy) + (x + y + z)dz}{x^{2} + y^{2} + z^{2} + 2xy}$ ，求 $u(x,y,z)$ .

13. 计算曲线积分 $\oint_{\Gamma}^{}z^{3}\, dx + x^{3}\, dy + y^{3}\, dz$ ，其中曲线 $\Gamma$ 是 $z = 2(x^{2} + y^{2})$ 与 $z = 3 - x^{2} - y^{2}$ 的交线，从 $Oz$ 的正向看 $\Gamma$ 是逆时针方向的.

14. 设一力场 F 的大小与作用点 $M(x,y,z)$ 到原点 O 的距离成反比（比例系数为 k\>0），方向总是指向原点，质点受 F 的作用从点 $A(0,0,e)$ 沿螺旋线 $x = \frac{1}{2}(1 + \cos t)$ ， $y = \sin t$ ， $z = \frac{e}{\pi}t$ 到点 $B(1,0,0)$ ，求力场 F 对质点所做的功 W．

## 6.2 第二型曲面积分

计算第二型曲面积分的常见方法有:

## (1) 分面投影法

若 $R(x,y,z)$ 是定义在有向光滑曲面 S: $z = z(x,y)$ 上的连续函数, $D_{xy}$ 是 S 在 xOy 面上的投影区域, 则有

$$\iint_{S}^{}R(x,y,z)dxdy = \pm \iint_{D_{xy}}^{}R\lbrack x,y,z(x,y)\rbrack dxdy$$

若 S 的法向量 n 与 z 轴正向的夹角为锐角，则上式右端取 "+" 号，否则取 "-" 号；

可类似将 S 向另外两个坐标面上投影，计算 $\iint_{S}^{}P(x,y,z)\, dy\, dz$ 与 $\iint_{S}^{}Q(x,y,z)\, dz\, dx$ .

## (2) 合一投影法

若 $F(x,y,z) = P(x,y,z)\mathbf{i} + Q(x,y,z)\mathbf{j} + R(x,y,z)\mathbf{k}$ 是定义在有向光滑曲面 $S:z = z(x,y)$ 上的连续向量值函数， $D_{xy}$ 是 $S$ 在 $xOy$ 面上的投影区域，则有

$$\iint_{S}^{}Pdydz + Qdzdx + Rdxdy = \iint_{S}^{}\mathbf{F} \cdot \mathbf{dS} = \iint_{D_{x}}^{}\mathbf{F}\lbrack x,y,z(x,y)\rbrack \cdot \mathbf{n}(x,y)dxdy$$

其中 $\mathbf{n} = \pm ( - z_{x}, - z_{y},1)$ 是曲面 S 所在侧的法向量.

## （3）高斯（Gauss）公式

设空间区域 $\Omega$ 由分片光滑的闭曲面 $S$ 所围成， $F(x,y,z) = P(x,y,z)\mathbf{i} + Q(x,y,z)\mathbf{j} + R(x,y,z)\mathbf{k}$ 在 $\Omega$ 上具有一阶连续偏导数，则有

$$∯_{S}^{}Pdydz + Qdzdx + Rdxdy = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dxdydz,\text{即}∯_{S}^{}\mathbf{F} \cdot \mathbf{dS} = \iiint_{\Omega}^{}{div}\mathbf{F}dV$$

其中 S 是空间区域 $\Omega$ 的边界曲面，方向为外侧.

(4) 化为第一型曲面积分

设 $e_{n} = (\cos\alpha,\cos\beta,\cos\gamma)$ 是曲面 $S$ 所在侧的单位法向量，则

$$\iint_{S}^{}Pdydz + Qdzdx + Rdxdy = \iint_{S}^{}\lbrack P\cos\alpha + Q\cos\beta + R\cos\gamma\rbrack dS,\text{即}\iint_{S}^{}\mathbf{F} \cdot \mathbf{dS} = \iint_{S}^{}\mathbf{F} \cdot \mathbf{e}_{n}dS.$$

第二型曲面积分的解题思路与第二型曲线积分有许多相似之处，要善于总结、类比.

例1 计算曲面积分 $\iint_{S}^{}\frac{ax\, dy\, dz + (z + a)^{2}\, dx\, dy}{(x^{2} + y^{2} + z^{2})^{\frac{1}{2}}}$ ，其中 $S$ 为下半球面 $z = - \sqrt{a^{2} - x^{2} - y^{2}}$ 的上侧，

a 为大于零的常数.

分析 将曲面 S 的方程代入积分式的分母使积分式化简再作计算.

解 将曲面方程 $x^{2} + y^{2} + z^{2} = a^{2}$ 代入积分式的分母，有

$$I = \iint_{S}^{}\frac{axdydz + (z + a)^{2}dxdy}{\left( x^{2} + y^{2} + z^{2} \right)^{\frac{1}{2}}} = \frac{1}{a}\iint_{S}^{}axdydz + (z + a)^{2}dxdy$$

下面用三种方法计算:

方法1 补一有向圆片 $S_{1}$ : $z = 0(x^{2} + y^{2} \leq a^{2})$ ，取下侧，设 $S$ 与 $S_{1}$ 所围立体为 $\Omega$ ，如图6.10所示，由高斯公式得

$$\begin{matrix}
∯_{S + S_{1}}^{}axdydz + (z + a)^{2}dxdy = - \iiint_{\Omega}^{}(3a + 2z)dV \\
 = - 3a\iiint_{\Omega}^{}dV - 2\iiint_{\Omega}^{}zdV = - 3a\left( \frac{2}{3}\pi a^{3} \right) - 2\int_{- a}^{0}zdz\iint_{D(z)}^{}d\sigma \\
 = - 2\pi a^{4} - 2\pi\int_{- a}^{0}z(a^{2} - z^{2})dz\quad(D(z):x^{2} + y^{2} = a^{2} - z^{2}) \\
 = - 2\pi a^{4} - 2\pi \cdot \left( - \frac{1}{4}a^{4} \right) = - \frac{3}{2}\pi a^{4}
\end{matrix}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId70.jpg){width="4.333333333333333in" height="4.180555555555555in"}

图6.10

对平面 $S_{1}$ 的积分用分面投影法，因为平面 $S_{1}$ 垂直于坐标面 yOz， $S_{1}$ 取下侧，所以有

$$\begin{matrix}
\iint_{S_{1}}^{}axdydz + (z + a)^{2}dxdy = 0 + \iint_{S_{1}}^{}(z + a)^{2}dxdy = - a^{2}\iint_{D_{xy}}^{}dxdy = - \pi a^{4} \\
I = \frac{1}{a}\left( ∯_{S \cup S_{1}}^{} - \iint_{S_{1}}^{} \right)axdydz + (z + a)^{2}dxdy = \frac{1}{a}\left\lbrack - \frac{3}{2}\pi a^{4} - ( - \pi a^{4}) \right\rbrack = - \frac{1}{2}\pi a^{3}
\end{matrix}$$

方法2 用分面投影法计算 $I = \frac{1}{a}\iint_{S}^{}axdydz + (z + a)^{2}dxdy.$

设 S 的前半球面为 $S_{前}$ : $x = \sqrt{a^{2} - y^{2} - z^{2}}$ （后侧），S 的后半球面为 $S_{后}$ : $x = - \sqrt{a^{2} - y^{2} - z^{2}}$ （前侧），则

$$\begin{aligned}
 & \frac{1}{a}\iint_{S}^{}axdydz = \iint_{S}^{}xdydz = \iint_{S_{\text{前}}}^{}xdydz + \iint_{S_{\text{后}}}^{}xdydz \\
 & \quad\quad = \iint_{D_{yz}}^{}\sqrt{a^{2} - y^{2} - z^{2}}( - dydz) + \iint_{D_{yz}}^{}( - \sqrt{a^{2} - y^{2} - z^{2}})dydz \\
 & \quad\quad = - 2\iint_{D_{yz}}^{}\sqrt{a^{2} - y^{2} - z^{2}}dydz\quad\quad(D_{yz}:y^{2} + z^{2} \leq a^{2},z \leq 0) \\
 & \quad\quad = - 2\int_{- \pi}^{0}d\varphi\int_{0}^{a}\sqrt{a^{2} - \rho^{2}}\rho d\rho = - \frac{2}{3}\pi a^{2}
\end{aligned}$$

$$\begin{aligned}
\frac{1}{a}\iint_{S}^{}(z + a)^{2}dxdy & = \frac{1}{a}\iint_{D_{xy}}^{}(a - \sqrt{a^{2} - x^{2} - y^{2}})^{2}dxdy \\
 & = \frac{1}{a}\int_{0}^{2\pi}d\varphi\int_{0}^{a}(a - \sqrt{a^{2} - \rho^{2}})^{2}\rho d\rho = \frac{\pi}{6}a^{3}
\end{aligned}$$

故

方法3 合一投影法

积分 $I = \frac{1}{a}\iint_{S}^{}axdydz + (z + a)^{2}dxdy.$ 对应的向量值函数为 $\mathbf{F} = (ax,0,(z + a)^{2})$ ，曲面 $S$ ： $z = - \sqrt{a^{2} - x^{2} - y^{2}}$ 的上侧法向量为

$$\mathbf{n} = \left( - \frac{\partial z}{\partial x}, - \frac{\partial z}{\partial y},1 \right) = \left( \frac{- x}{\sqrt{a^{2} - x^{2} - y^{2}}},\frac{- y}{\sqrt{a^{2} - x^{2} - y^{2}}},1 \right)$$

S 在 xOy 面的投影区域为 $D_{xy}$ : $x^{2} + y^{2} \leq a^{2}$ ，则
chars=11454 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 曲线积分与曲面积分 第3讲 | part=1/6
<!-- src_book=《大学数学竞赛指导》 | volume=vol1 | chapter=# 曲线积分与曲面积分 第3讲 -->
# 曲线积分与曲面积分 第3讲

大学数学竞赛指导

例3.1 计算

$$∯_{\Sigma}^{}(x - y)dxdy + (y - z)xdydz,$$

其中 $\Sigma$ 为柱面 $x^{2} + y^{2} = 1$ 及平面 $z = 0,z = 3$ 所围成的空间闭区域 $\Omega$ 的边界曲面的外侧.

解 记 $P = (y - z)x,Q = 0,R = x - y$ ，由高斯公式，得

$$\begin{aligned}
\text{原式} & = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV \\
 & = \iiint_{\Omega}^{}\lbrack(y - z) + 0 + 0\rbrack dV = \iiint_{\Omega}^{}(y - z)dV.
\end{aligned}$$

下面给出上式左端三重积分计算的3种求解方法.

方法 1(利用对称性和三重积分的物理意义计算)

(1) $\iiint_{\Omega}^{}ydV = 0$ ，其中 $\Omega$ 关于 $xOz$ 面对称，被积函数为 $y$ 的奇函数.

(2) $\iiint_{\Omega}^{}zdV = \overline{z} \cdot V = \frac{3}{2} \cdot 3\pi = \frac{9}{2}\pi$ ，这里依据物理意义知，

$\Omega$ 的质心坐标为 $(\overline{x},\overline{y},\overline{z}) = \left( 0,0,\frac{3}{2} \right),\Omega$ 的体积为 $3\pi$

因此，原式 $= 0 - \frac{9}{2}\pi = - \frac{9}{2}\pi.$

方法 2(利用对称性和截面法计算)

$$\begin{aligned}
\text{原式} & = 0 - \iiint_{\Omega}^{}zdV = - \int_{0}^{3}zdz\iint_{D_{z}:x^{2} + y^{2} \leq 1}^{}d\sigma \\
 & = - \pi\int_{0}^{3}zdz = - \frac{9}{2}\pi.
\end{aligned}$$

方法 3(在柱坐标下直接计算)

$$\text{原式} = \int_{0}^{2\pi}d\theta\int_{0}^{1}rdr\int_{0}^{3}(r\sin\theta - z)dz = - \frac{9}{2}\pi.$$

注 1) 由于重积分、线积分与面积分是转化为累次积分或定积分来求解的, 所以, 重积分、线积分与面积分的对称性本质上是定积分对称性的体现, 而且, 这些积分的对称性经常能从物理学角度得到很好的理解. 一般地, 二重积分、三重积分、对弧长的曲线积分与对面积的曲面积分的对称性依赖于被积函数与积分区域, 在物理上, 可以借助质量与质心来理解; 对坐标的曲线积分与对坐标的曲面积分的对称性不仅依赖于被积函数与积分区域, 还分别依赖于对应曲线与曲面的定向, 在物理上, 可以分别借助变力做功与流量来理解.

例如，在直角坐标下，

$$\iiint_{\Omega}^{}ydV = \iint_{D_{,x}}^{}d\sigma\int_{- \sqrt{1 - x^{2}}}^{\sqrt{1 - x^{2}}}ydy,$$

其中，依据定积分的性质知，上式右端内层积分为0.从物理角度，上式左端表示质量均匀分布（密度为1）的物体 $\Omega$ 关于 $xOz$ 平面的一阶静矩，或者 $\frac{1}{M}\iiint_{\Omega}^{}ydV = \bar{y} = 0.$

2)  下面用数学形式给出这些对称性的描述.

## (1) 定积分的对称性

设函数 $f(x)$ 在区间 $\lbrack - a,a\rbrack$ 上连续，则有

$$\int_{- a}^{a}f(x)dx = \int_{0}^{a}\lbrack f(x) + f( - x)\rbrack dx.$$

特别地，① 如果 $f(x)$ 为奇函数，那么 $\int_{a}^{a}f(x)dx = 0$ ；

② 如果 $f(x)$ 为偶函数，那么 $\int_{- a}^{a}f(x)dx = 2\int_{0}^{a}f(x)dx.$

(2) 二重积分的对称性

设 $D$ 是平面闭区域，如果 $(x,y) \in D$ ，有 $(x, - y) \in D$ ，则称 $D$ 关于 $x$ 轴对称；如果 $(x,y) \in D$ ，有 $( - x,y) \in D$ ，则称 $D$ 关于 $y$ 轴对称；如果 $(x,y) \in D$ ，有 $( - x, - y) \in D$ ，则称 $D$ 关于原点对称.

设函数 $f(x,y)$ 在平面闭区域 $D$ 上有定义，如果 $f( - x,y) = - f(x,y)$ ，则称 $f(x,y)$ 是关于 $x$ 的奇函数；如果 $f( - x,y) = f(x,y)$ ，则称 $f(x,y)$ 是关于 $x$ 的偶函数；如果 $f(x, - y) = - f(x,y)$ ，则称 $f(x,y)$ 是关于 $y$ 的奇函数；如果 $f(x, - y) = f(x,y)$ ，则称 $f(x,y)$ 是关于 $y$ 的偶函数。

如果平面闭区域 $D$ 关于 $\mathbf{y}$ 轴对称，则

① 当 $f(x,y)$ 是关于 $x$ 的奇函数时， $\iint_{D}^{}f(x,y)dxdy = 0$ ；

② 当 $f(x,y)$ 是关于 $x$ 的偶函数时， $\iint_{D}^{}f(x,y)dxdy = 2\iint_{D_{1}}^{}f(x,y)dxdy$ 其中 $D_{1}$ 是 $D$ 的位于 $y$ 轴正向的部分.

如果平面闭区域 $D$ 关于 $\mathbf{x}$ 轴对称，则

① 当 $f(x,y)$ 是关于 $y$ 的奇函数时， $\iint_{D}^{}f(x,y)dxdy = 0$ ；

② 当 $f(x,y)$ 是关于 $y$ 的偶函数时， $\iint_{D}^{}f(x,y)dxdy = 2\iint_{D_{1}}^{}f(x,y)dxdy$ 其中 $D_{1}$ 是 $D$ 的位于 $x$ 轴正向的部分.

## (3) 三重积分的对称性

设 $\Omega$ 是空间闭区域，如果 $(x,y,z) \in \Omega$ ，有 $(x,y, - z) \in \Omega$ ，则称 $\Omega$ 关于 $xOy$ 面对称。

设函数 $f(x,y,z)$ 在平面闭区域 $\Omega$ 上有定义，如果 $f(x,y, - z) = - f(x,y,z)$ ，则称 $f(x,y,z)$ 是关于 $z$ 的奇函数；如果 $f(x,y, - z) = f(x,y,z)$ ，则称 $f(x,y,z)$ 是关于 $z$ 的偶函数。

如果空间闭区域 $\Omega$ 关于 $xOy$ 面对称，则

① 当 $f(x,y,z)$ 是关于 $z$ 的奇函数时， $\iiint_{\Omega}^{}f(x,y,z)dxdydz = 0$

② 当 $f(x,y,z)$ 是关于 $z$ 的偶函数时，

$$\iiint_{\Omega}^{}f(x,y,z)dxdydz = \iiint_{\Omega_{1}}^{}f(x,y,z)dxdydz,$$

其中 $\Omega_{1}$ 是区域 $\Omega$ 的位于 z 轴正向的部分.

关于另外两个变量的对称性请读者自己总结.

例3.2 计算 $\iiint_{\Omega}^{}(x + y + z)^{2}dV$ ，其中 $\Omega:\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} \leq 1$ .

解 令 $I = \iiint_{\Omega}^{}(x^{2} + y^{2} + z^{2} + 2xy + 2yz + 2xz)dV$ ，由对称性知 $\iiint_{\Omega}^{}xy\ dV = \iiint_{\Omega}^{}xz\ dV = \iiint_{\Omega}^{}yz\ dV = 0.$

方法1 用截面法求 $\iiint_{\Omega}^{}z^{2}dV$ .

$$\begin{aligned}
\iiint_{\Omega}^{}z^{2}dV & = 2\iiint_{\Omega}^{}z^{2}dV = 2\int_{0}^{c}z^{2}dz\iint_{D_{z}:\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} \leq 1 - \frac{z^{2}}{c^{2}}}^{}d\sigma \\
 & = 2\int_{0}^{c}z^{2} \cdot \pi ab\left( 1 - \frac{z^{2}}{c^{2}} \right)dz = \frac{4}{15}\pi abc^{3},
\end{aligned}$$

由对称性

$$\iiint_{\Omega}^{}x^{2}dV = \frac{4}{15}\pi a^{3}bc,\quad\iiint_{\Omega}^{}y^{2}dV = \frac{4\pi}{15}ab^{3}c,$$

故原式 $= \frac{4\pi}{15}abc(a^{2} + b^{2} + c^{2})$ .

方法2 利用对称性求 $\iiint_{\Omega}^{}z^{2}dV$ . 由轮换对称性知

$$\iiint_{\Omega}^{}\frac{z^{2}}{c^{2}}dV = \iiint_{\Omega}^{}\frac{x^{2}}{a^{2}}dV = \iiint_{\Omega}^{}\frac{y^{2}}{b^{2}}dV,$$

并利用广义球坐标变换： $x = \arccos\theta\sin\varphi,y = \arcsin\theta\sin\varphi,z = cr\cos\varphi$ ，得

$$\iiint_{\Omega}^{}\frac{z^{2}}{c^{2}}dV = \frac{1}{3}\iiint_{\Omega}^{}\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} \right)dV = \int_{0}^{2\pi}d\theta\int_{0}^{\pi}d\varphi\int_{0}^{1}r^{2} \cdot abcr^{2}\sin\varphi dr = \frac{4\pi}{15}abc,$$

故原式 $= \frac{4\pi}{15}abc(a^{2} + b^{2} + c^{2})$ .

例3.3 计算 $I = \oint_{\Gamma}^{}\lbrack(x + 2)^{2} + (y - 3)^{2}\rbrack ds$ ，其中

$$\Gamma:\left\{ \begin{matrix}
x^{2} + y^{2} + z^{2} = a^{2}, \\
x + y + z = 0,
\end{matrix} \right.\ \quad a > 0.$$

解(利用对称性) $I = \oint_{\Gamma}^{}(x^{2} + y^{2} + 4x - 6y + 13)ds$ . 曲线 $\Gamma$ 是平面 $x + y + z = 0$ 在球面 $x^{2} + y^{2} + z^{2} = a^{2}$ 上截下的大圆, 它是一个半径为 a 的圆周. 由对称性

$$\oint_{\Gamma}^{}x^{2}ds = \oint_{\Gamma}^{}y^{2}ds = \oint_{\Gamma}^{}z^{2}ds = \frac{1}{3}\oint_{\Gamma}^{}(x^{2} + y^{2} + z^{2})ds = \frac{a^{2}}{3}\oint_{\Gamma}^{}ds,$$

其中 $\oint_{\Gamma}^{}ds$ 等于 $\Gamma$ 的长度，即 $2\pi a$ . 于是 $\oint_{\Gamma}^{}x^{2}ds = \frac{2\pi a^{3}}{3}$ .

同时， $\oint_{\Gamma}^{}xds = \oint_{\Gamma}^{}yds = \oint_{\Gamma}^{}zds = \frac{1}{3}\oint_{\Gamma}^{}(x + y + z)ds = 0$ ，故

$$I = \frac{4\pi}{3}a^{3} + 13 \times 2\pi a = \frac{4\pi}{3}a^{3} + 26\pi a.$$

注 下面将本题作一些扩展.

(1) 如果将曲线改为 $\Gamma_{1}$ : $\left\{ \begin{matrix}
    x^{2} + y^{2} + z^{2} = a^{2}, \\
    x + y + z = a,
    \end{matrix} \right.\$ 这样, $\Gamma_{1}$ 是平面 $x + y + z = a$ 在球面 $x^{2} + y^{2} + z^{2} = a^{2}$ 上截下的小圆. 由于球心 $(0,0,0)$ 到平面 $x + y + z = a$ 的距离为 $d = \frac{a}{\sqrt{3}}$ , 则 $\Gamma_{1}$ 的半径为 $r = \sqrt{a^{2} - d^{2}} = \frac{\sqrt{6}}{3}a$ . 于是, $\oint_{\Gamma_{1}}^{}x^{2}ds = \frac{a^{2}}{3}\oint_{\Gamma_{1}}^{}ds = \frac{2\sqrt{6}}{9}\pi a^{3}$ .

同时， $\oint_{\Gamma}^{}xds = \oint_{\Gamma}^{}yds = \oint_{\Gamma}^{}zds = \frac{1}{3}\oint_{\Gamma}^{}(x + y + z)ds = \frac{a}{3}\oint_{\Gamma}^{}ds = \frac{2\sqrt{6}}{9}\pi a^{2}.$

所以， $I_{1} = \oint_{\Gamma_{1}}^{}(x^{2} + y^{2} + 4x - 6y + 13)ds = \frac{\sqrt{6}}{9}\pi a(4a^{2} - 4a + 13).$

(2) 如果将曲线改为 $\Gamma_{2}:\left\{ \begin{matrix}
    x^{2} + y^{2} + z^{2} = a^{2}, \\
    x + y = 0,
    \end{matrix} \right.\$ 则可先利用对称性化简.

由对称性知道 $\oint_{\Gamma_{2}}^{}x^{2}ds = \oint_{\Gamma_{2}}^{}y^{2}ds,\oint_{\Gamma_{2}}^{}xds = \oint_{\Gamma_{2}}^{}yds = \frac{1}{2}\oint_{\Gamma_{2}}^{}(x + y)ds = 0,$ 那么

$$I_{2} = \oint_{\Gamma_{2}}^{}(x^{2} + y^{2} + 4x - 6y + 13)ds = \oint_{\Gamma_{2}}^{}(2x^{2} + 13)ds.$$

再将 $\Gamma_{2}$ 写成参数方程： $x = \frac{a}{\sqrt{2}}\cos\theta,y = - \frac{a}{\sqrt{2}}\cos\theta,z = a\sin\theta$ ，得

$$ds = \sqrt{x^{'2}(\theta) + y^{'2}(\theta) + z^{'2}(\theta)}d\theta = ad\theta,$$

于是 $I_{2} = \int_{0}^{2\pi}(a^{2}\cos^{2}\theta + 13)ad\theta = \pi a^{3} + 26\pi a.$

例3.4 计算 $∯_{\Sigma}^{}(x^{2} + 2y^{2} + 3z^{2})dS$ ，其中 $\Sigma:x^{2} + y^{2} + z^{2} = 2y$ .

解 方法1(利用对称性) 从曲面方程 $\Sigma:x^{2} + (y - 1)^{2} + z^{2} = 1$ 中看出， $x$ 与 $z$ 地位对等，且曲面 $\Sigma$ 关于平面 $y = 1$ 是对称的，故有

$$∯_{\Sigma}^{}x^{2}dS = ∯_{\Sigma}^{}z^{2}dS,\quad ∯_{\Sigma}^{}(y - 1)dS = 0.$$

所以，有

$$I = 2∯_{\Sigma}^{}(x^{2} + y^{2} + z^{2})dS = 4∯_{\Sigma}^{}ydS = 4∯_{\Sigma}^{}\lbrack(y - 1) + 1\rbrack dS = 4∯_{\Sigma}^{}dS = 16\pi.$$

注 利用物理意义, 可得 $∯_{\Sigma}^{}y\, dS = \bar{y} \cdot ∯_{\Sigma}^{}dS$ , 其中 $(\bar{x},\bar{y},\bar{z}) = (0,1,0)$ 为

曲面的质心.

方法 2(Ⅰ型化Ⅱ型) 曲面 $\Sigma:x^{2} + (y - 1)^{2} + z^{2} = 1$ 的外法线单位向量为 $n^{0} = \lbrack x,y - 1,z\rbrack$ , 将第一型曲面积分化为第二型曲面积分, 得

$$\begin{aligned}
I_{1} & = \iint_{\Sigma}^{}\lbrack x,2(y + 1),3z\rbrack \cdot n^{0}dS = \iint_{\Sigma}^{}(x^{2} + 2y^{2} + 3z^{2} - 2)dS \\
 & = I - 2\iint_{\Sigma}^{}dS = I - 2 \times 4\pi = I - 8\pi.
\end{aligned}$$

又由高斯公式，知

$$I_{1} = ∯_{\Sigma\text{外侧}}^{}xdydz + 2(y + 1)dzdx + 3zdxdy = \iiint_{\Omega}^{}(1 + 2 + 3)dV = 6 \times \frac{4}{3}\pi = 8\pi,$$

其中， $\Omega$ 是由曲面 $\Sigma$ 所围成的球体： $x^{2} + (y - 1)^{2} + z^{2} \leq 1$ 。所以， $I = I_{1} + 8\pi = 16\pi$ 。

方法 3(直接计算) 将曲面 $\Sigma$ 分成上下两个半球面, 上半球面的方程为

$$\Sigma_{1}:z = \sqrt{2y - x^{2} - y^{2}},(x,y) \in D_{xy}:x^{2} + y^{2} \leq 2y.$$

$$dS = \sqrt{1 + \left( \frac{\partial z}{\partial x} \right)^{2} + \left( \frac{\partial z}{\partial y} \right)^{2}}d\sigma = \frac{1}{\sqrt{2y - x^{2} - y^{2}}}d\sigma.$$

因为被积函数 $f(x,y,z) = x^{2} + 2y^{2} + 3z^{2}$ 是关于 $z$ 的偶函数，曲面 $\Sigma$ 关于 $xOy$ 面对称，那么， $I = 2\iint_{\Sigma_{1}}^{}(x^{2} + 2y^{2} + 3z^{2})dS = 2\iint_{\Sigma_{1}}^{}(6y - 2x^{2} - y^{2})dS = 2\iint_{D_{xy}}^{}\frac{6y - 2x^{2} - y^{2}}{\sqrt{2y - x^{2} - y^{2}}}d\sigma.$

作广义极坐标变换, $x = r\cos\theta,y = 1 + r\sin\theta$ ,得

$$I = 2\int_{0}^{2\pi}d\theta\int_{0}^{1}\frac{5 + 4r\sin\theta - r^{2} - r^{2}\sin^{2}\theta}{\sqrt{1 - r^{2}}}rdr = 2\pi\int_{0}^{1}\frac{10r - 3r^{3}}{\sqrt{1 - r^{2}}}dr,$$

其中， $\int_{0}^{2\pi}\sin\theta d\theta = 0,\int_{0}^{2\pi}\sin^{2}\theta d\theta = \pi.$ 在上式右端积分中，再令 $r = \sin t$ ，得

$$I = 2\pi\int_{0}^{\frac{\pi}{2}}(10\sin t - 3\sin^{3}t)dt = 2\pi\left( 10 - 3 \times \frac{2}{3} \right) = 16\pi.$$

例3.5 计算 $I = \iint_{\Sigma}^{}\frac{2\ dy\ dz}{x\cos^{2}x} + \frac{dz\ dx}{\cos^{2}y} - \frac{dx\ dy}{z\cos^{2}z}$ , 其中 $\Sigma$ 为球面 $x^{2} + y^{2} + z^{2} = 1$ 的外侧.

解 方法1(利用对称性并直接计算) 由球面 $\Sigma$ 的对称性, 知

$$I = ∯_{\Sigma}^{}\left( \frac{2}{z\cos^{2}z} + \frac{1}{\cos^{2}z} - \frac{1}{z\cos^{2}z} \right)dxdy = ∯_{\Sigma}^{}\left( \frac{1}{z\cos^{2}z} + \frac{1}{\cos^{2}z} \right)dxdy.$$

而由对称性知

$$∯_{\Sigma}^{}\frac{1}{\cos^{2}z}dxdy = 0,\quad ∯_{\Sigma}^{}\frac{1}{z\cos^{2}z}dxdy = 2\iint_{\Sigma_{1}}^{}\frac{1}{z\cos^{2}z}dxdy.$$

其中， $\Sigma$ 为半球面 $z = \sqrt{1 - x^{2} - y^{2}}$ 的上侧.

$$\begin{matrix}
I = 2\iint_{D_{xy}}^{}\frac{dxdy}{\sqrt{1 - x^{2} - y^{2}}\cos^{2}\sqrt{1 - x^{2} - y^{2}}} = 2\int_{0}^{2\pi}d\theta\int_{0}^{1}\frac{rdr}{\sqrt{1 - r^{2}}\cos^{2}\sqrt{1 - r^{2}}} \\
 = 4\pi\int_{0}^{1}\frac{- d\sqrt{1 - r^{2}}}{\cos^{2}\sqrt{1 - r^{2}}} = 4\pi\tan\sqrt{1 - r^{2}}|_{0}^{1} = 4\pi\tan 1.
\end{matrix}$$

方法 2(Ⅱ型化Ⅰ型) 球面 $\Sigma:x^{2} + y^{2} + z^{2} = 1$ 的外侧单位法向量为 $n^{0} = \lbrack x,y,z\rbrack$ ，将第Ⅱ型曲面积分化为第Ⅰ型曲面积分，得

$$I = ∯_{\Sigma}^{}\left\lbrack \frac{2}{x\cos^{2}x},\frac{1}{\cos^{2}y}, - \frac{1}{z\cos^{2}z} \right\rbrack \cdot \lbrack x,y,z\rbrack dS = ∯_{\Sigma}^{}\left( \frac{2}{\cos^{2}x} + \frac{y}{\cos^{2}y} - \frac{1}{\cos^{2}z} \right)dS$$

由对称性知 $∯_{\Sigma}^{}\frac{y}{\cos^{2}y}dS = 0,\iint_{\Sigma}^{}\frac{dS}{\cos^{2}x} = \iint_{\Sigma}^{}\frac{dS}{\cos^{2}z}$ , 故

$$I = \iint_{\Sigma}^{}\frac{1}{\cos^{2}z}dS = 2\iint_{D_{xy}:x^{2} + y^{2} \leq 1}^{}\frac{1}{\cos^{2}\sqrt{1 - x^{2} - y^{2}}} \cdot \frac{1}{\sqrt{1 - x^{2} - y^{2}}}dxdy = 4\pi\tan 1.$$

例3.6 一质点在变力 $F = \lbrack xy + e^{- x}\cos y,x^{2} + e^{- x}\sin y\rbrack$ 的作用下，从原点沿抛物线 $y = x^{2}$ 运动到点 $A(1,1)$ ，再沿直线运动到 $B(0,2)$ ，求在该过程中变力所做的功。

解 变力所做的功为 $W = \int_{L}^{}(xy + e^{- x}\cos y)\, dx + (x^{2} + e^{- x}\sin y)\, dy$ .

设 $P = xy + e^{- x}\cos y,Q = x^{2} + e^{- x}\sin y$ ，则

$$\frac{\partial Q}{\partial x} = 2x - e^{- x}\sin y,\quad\frac{\partial P}{\partial y} = x - e^{- x}\sin y.$$

添加有向线段 BO 与 L 构成封闭正向回路,由格林公式知
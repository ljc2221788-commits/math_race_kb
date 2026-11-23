chars=11686 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第6章 多元向量值函数积分学 | part=5/11
$$\begin{aligned}
 & I = \frac{1}{a}\iint_{S}^{}\mathbf{F} \cdot \mathbf{d}\mathbf{S} = \frac{1}{a}\iint_{D_{xy}}^{}\mathbf{F}\lbrack x,y,z(x,y)\rbrack \cdot \mathbf{n}dxdy \\
 & \quad = \frac{1}{a}\iint_{D_{xy}}^{}\left( \frac{- ax^{2}}{\sqrt{a^{2} - x^{2} - y^{2}}} + (a - \sqrt{a^{2} - x^{2} - y^{2}})^{2} \right)dxdy \\
 & \quad\underline{\underline{\text{极坐标}}}\frac{1}{a}\int_{0}^{2\pi}d\varphi\int_{0}^{a}\left( \frac{- a\rho^{2}\cos^{2}\varphi}{\sqrt{a^{2} - \rho^{2}}} + (a - \sqrt{a^{2} - \rho^{2}})^{2} \right)\rho d\rho \\
 & \quad = \frac{1}{a}\left( - \frac{2}{3}a^{4}\pi + \frac{1}{6}a^{4}\pi \right) = - \frac{1}{2}a^{3}\pi
\end{aligned}$$

评注（1）利用曲面方程化简积分表达式是计算中常用的方法. 本例的方法 1 中若不先将分母化简就不能用高斯公式，因为积分在平面 $S_{1}$ 上有奇点 $(0,0)$ .

（2）曲面积分要根据积分式的特点合理选择计算方法。一般说来，若积分式为多项（至少两项），而曲面又不是平面或柱面，就不适宜选分面投影法计算。

例 2 计算 $\iint_{\Sigma}^{}{rot}F \cdot dS,$ 其中 $F = (x - z,x^{3} + yz, - 3xy^{2}),\Sigma$ 是锥面 $z = 2 - \sqrt{x^{2} + y^{2}}$ 在 xOy 平面上方的部分，取上侧.

分析 由于旋度场是无源场，即有 $div(rotF) = 0$ ，所以积分与曲面无关（只与曲面的边界曲线有关），从而可选择较简单的曲面；也可以通过添加辅助平面 $z = 0$ ，再用高斯公式计算；利用斯托克斯公式计算也是容易想到的.

解 方法1 改变积分曲面，把沿锥面的积分化为沿平面的积分.

由于 $div(rotF) = 0$ ，所以积分与曲面无关（只与曲面的边界曲线有关），取 $\sum_{1}^{}:z = 0(x^{2} + y^{2} \leq 4)$ 上侧，则有

$$\begin{matrix}
\iint_{\Sigma}^{}{rot}\mathbf{F} \cdot \mathbf{d}\mathbf{S} = \iint_{\Sigma_{1}}^{}{rot}\mathbf{F} \cdot \mathbf{d}\mathbf{S} = \iint_{\Sigma_{1}}^{}\left| \begin{matrix}
\mathbf{i} & \mathbf{j} & \mathbf{k} \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
x - z & x^{3} + yz & - 3xy^{2}
\end{matrix} \right| \cdot \mathbf{d}\mathbf{S} \\
 = \iint_{\Sigma_{1}}^{}( - 6xy - y)dydz + (3y^{2} - 1)dzdx + 3x^{2}dxdy \\
 = 3\iint_{x^{2} + y^{2} \leq 4}^{}x^{2}dxdy = 12\pi
\end{matrix}$$

方法 2 利用高斯公式.

添加辅助平面 $\sum_{2}^{}$ ： $z = 0(x^{2} + y^{2} \leq 4)$ 取下侧，记 $\Sigma + \Sigma_{2}$ 所围成的立体为 $\Omega$ ，由高斯公式有

$$\iint_{\Sigma + \Sigma_{2}}^{}{rot}\mathbf{F} \cdot \mathbf{dS} = - \iiint_{\Omega}^{}{div}(rot\mathbf{F})dV = - \iiint_{\Omega}^{}0dV = 0$$

所以

$$\iint_{\Sigma}^{}{rot}\mathbf{F} \cdot \mathbf{dS} = \iint_{\Sigma_{2}}^{}{rot}\mathbf{F} \cdot \mathbf{dS} = 12\pi(\text{具体计算同方法}1)$$

方法 3 利用斯托克斯公式把曲面积分化为曲线积分.

记 $\Sigma$ 与 $xOy$ 平面的交线（即 $\Sigma$ 的边界）为 $L$ ，则 $L$ ： $\left\{ \begin{matrix}
x^{2} + y^{2} = 4 \\
z = 0
\end{matrix} \right.\$ ，取逆时针方向，由斯托克斯公式

$$\begin{aligned}
\iint_{\Sigma}^{}{rot}\mathbf{F} \cdot \mathbf{d}\mathbf{S} & = \oint_{L}^{}\mathbf{F} \cdot \mathbf{d}\mathbf{S} = \oint_{L}^{}(x - z,x^{3} + yz, - 3xy^{2}) \cdot (dx,dy,dz) \\
 & = \oint_{L}^{}(x - z)dx + (x^{3} + yz)dy - 3xy^{2}dz
\end{aligned}$$

由于在曲线 L 上有，z=0, dz=0 ，所以

$$\iint_{\Sigma}^{}{rot}\mathbf{F} \cdot d\mathbf{S} = \oint_{L}^{}xdx + x^{3}dy\overset{\text{格林公式}}{=}3\iint_{x^{2} + y^{2} \leq 4}^{}x^{2}dxdy = 12\pi$$

评注 方法 1 与方法 2 本质上是同一种方法.

例3 计算曲面积分 $I = \iint_{S}^{}\frac{x\, dy\, dz + y\, dz\, dx + z\, dx\, dy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}}$ .

（1）S 为旋转抛物面 $z = 2 - x^{2} - y^{2}$ ( $z \geq 1$ )，取上侧；

(2) S 为球面 $(x - 1)^{2} + y^{2} + z^{2} = a^{2}(a > 0,a \neq 1)$ ，取外侧；

（3）S 为旋转抛物面 $z = 2 - x^{2} - y^{2}$ ( $z \geq - 2$ )，取上侧.

分析 在第（1）小题中，可补平面 $S_{0}:z = 1(x^{2} + y^{2} \leq 1)$ ，在 $S$ 与 $S_{0}$ 围成的区域中用高斯公式.

在第（2）小题中，对于球面 $S$ ，当 $a < 1$ 时，原点不在球面内，可用高斯公式；当 $a > 1$ 时，原点为奇点，不能直接用高斯公式，可在 $S$ 内作闭曲面 $S_{\varepsilon}$ 挖去奇点，在 $S$ 与 $S_{\varepsilon}$ 围成的区域中用高斯公式.

在第（3）小题中，为了用高斯公式，除了补平面 $S_{0}$ ： $z = - 2(x^{2} + y^{2} \leq 4)$ 外，同时还需在 $S$ 与 $S_{0}$ 围成的区域内作闭曲面 $S_{\delta}$ 挖去原点.

解（1）补平面 $S_{0}:z = 1(x^{2} + y^{2} \leq 1)$ ，取下侧，在 $S$ 与 $S_{0}$ 围成的区域中 $(x,y,z) \neq (0,0,0)$ ，且

$$\begin{aligned}
 & \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} = \frac{- 2x^{2} + y^{2} + 4z^{2}}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{5}{2}}} + \frac{x^{2} - 2y^{2} + 4z^{2}}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} + \frac{x^{2} + y^{2} - 8z^{2}}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} = 0, \\
 & \text{寻}\quad\iint_{S + S_{0}}^{}\frac{xdydz + ydzdx + zdxdy}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} = 0
\end{aligned}$$

由高斯公式得

对 $S_{0}$ : $z = 1\ (x^{2} + y^{2} \leq 1)$ （下侧）的积分用分面投影法，

$$\begin{matrix}
\iint_{S_{0}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = - \iint_{D_{xy}}^{}\frac{dxdy}{(x^{2} + y^{2} + 4)^{\frac{3}{2}}} \\
 = - \int_{0}^{2\pi}d\varphi\int_{0}^{1}\frac{\rho}{(\rho^{2} + 4)^{\frac{3}{2}}}d\rho = - 2\pi\left( \frac{1}{2} - \frac{1}{\sqrt{5}} \right)
\end{matrix}\quad(D_{xy}:x^{2} + y^{2} \leq 1)$$

故

$$I = \left( \iint_{S + S_{0}}^{} - \iint_{S_{0}}^{} \right)\frac{xdydz + ydzdx + zdxdy}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} = 2\pi\left( \frac{1}{2} - \frac{1}{\sqrt{5}} \right)$$

(2) 当 $0 < a < 1$ 时, $S$ 所围成的立体 $\Omega$ 不包含原点, 由高斯公式有

$$I = \iiint_{Q}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV = 0.$$

当 $a > 1$ 时， $S$ 包含原点，在原点处 $\frac{\partial P}{\partial x},\frac{\partial Q}{\partial y},\frac{\partial R}{\partial z}$ 均不连续，故不能直接用高斯公式。在 $S$ 内作椭球面 $S_{\varepsilon}$ : $x^{2} + y^{2} + 4z^{2} = \varepsilon^{2}$ ，取内侧，由高斯公式得

$$∯_{S + S_{\varepsilon}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = 0$$

在椭球面 $S_{\varepsilon}$ ： $x^{2} + y^{2} + 4z^{2} = \varepsilon^{2}$ （内侧）上积分为

故

$$\begin{aligned}
 & \iint_{S_{\varepsilon}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = - \frac{1}{\varepsilon^{3}}\iint_{S_{\varepsilon}}^{}xdydz + ydzdx + zdxdy \\
 & \quad = - \frac{1}{\varepsilon^{3}}\iiint_{\Omega}^{}3dV = - \frac{3}{\varepsilon^{3}} \cdot \frac{4}{3}\pi \cdot \varepsilon \cdot \varepsilon \cdot \frac{1}{2}\varepsilon = - 2\pi(\Omega_{1}\text{是}S_{\varepsilon}\text{所围成的立体区域}). \\
 & \quad I = \left( \iint_{S + S_{1}}^{} - \iint_{S_{1}}^{} \right)\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = 0 - ( - 2\pi) = 2\pi
\end{aligned}$$

（3）如图 6.11 所示，补平面 $S_{0}$ : $z = - 2(x^{2} + y^{2} \leq 4)$ ，取下侧，在 S 与 $S_{0}$ 围成的区域内作椭球面 $S_{\delta}$ : $x^{2} + y^{2} + 4z^{2} = \delta^{2}$ ，取内侧，记 $S,S_{0},S_{\delta}$ 所围立体为 $\Omega_{2}$ ，由高斯

又

$$\begin{aligned}
 & \iint_{S + S_{0} + S_{\delta}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = \iiint_{\Omega_{2}}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial P}{\partial y} + \frac{\partial P}{\partial z} \right)dV = 0 \\
 & \iint_{S_{0}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = - \iint_{D_{xy}}^{}\frac{- 2dxdy}{(x^{2} + y^{2} + 16)^{\frac{3}{2}}} \\
 & = 2\int_{0}^{2\pi}d\varphi\int_{0}^{2}\frac{\rho d\rho}{(\rho^{2} + 16)^{\frac{3}{2}}} = \left( 1 - \frac{2}{\sqrt{5}} \right)\pi \\
 & \iint_{S_{\delta}}^{}\frac{xdydz + ydzdx + zdxdy}{(x^{2} + y^{2} + 4z^{2})^{\frac{3}{2}}} = \frac{1}{\delta^{3}}\iint_{S_{\delta}}^{}xdxdy + ydydz + zdzdx \\
 & = - \frac{1}{\delta^{3}}\iiint_{\Omega_{3}}^{}3dV = - \frac{3}{\delta^{3}} \cdot \frac{4}{3}\pi \cdot \delta \cdot \delta \cdot \frac{\delta}{2} = - 2\pi(\Omega_{3}\text{是}S_{\delta}\text{所围成}
\end{aligned}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId73.jpg){width="4.597222222222222in" height="4.444444444444445in"}

图6.11

故

$$I = \left( \iint_{S + S_{0} + S_{\delta}}^{} - \iint_{S_{0}}^{} - \iint_{S_{\delta}}^{} \right)\frac{xdydz + ydzdx + zdxdy}{\left( x^{2} + y^{2} + 4z^{2} \right)^{\frac{3}{2}}} = 0 - \left( 1 - \frac{2}{\sqrt{5}} \right)\pi - ( - 2\pi) = \left( 1 + \frac{2}{\sqrt{5}} \right)\pi.$$

评注 本题曲面积分的被积式相同，但曲面不同，用高斯公式处理的方法也不同，一要注意利用曲面方程化简被积函数；二要注意积分区域是否为闭区域；三要注意积分闭区域内部是否有奇点.

例4 设 $\Sigma$ 是一个光滑封闭曲面，方向朝外. 给定第二型的曲面积分

$$I = \iint_{\Sigma}^{}(x^{3} - x)dydz + (2y^{3} - y)dzdx + (3z^{3} - z)dxdy.$$

试确定曲面 $\Sigma$ ，使得积分I的值最小，并求该最小值.

分析 由于 $\sum$ 是光滑封闭曲面，可考虑用高斯公式来计算. 在三重积分中，若积分区域是被积函数取负值的最大区域，则积分值为最小.

解 记 $\Sigma$ 围成的空间区域为 $\Omega$ ，由高斯公式得

$$I = \iiint_{\Omega}^{}(3x^{2} + 6y^{2} + 9z^{2} - 3)dV = 3\iiint_{\Omega}^{}(x^{2} + 2y^{2} + 3z^{2} - 1)dxdydz$$

为了使得 $I$ 达到最小，就要求 $\Omega$ 是 $x^{2} + 2y^{2} + 3z^{2} - 1 \leq 0$ 的对应区域，即

$$\Omega = \left\{ (x,y,z) \mid x^{2} + 2y^{2} + 3z^{2} \leq 1 \right\}$$

所以 $\Omega$ 是一个椭球， $\Sigma$ 是 $\Omega$ 的表面时，积分 I 最小.

为便于三重积分计算，作变换 $\left\{ \begin{aligned}
x & = u \\
y & = v/\sqrt{2} \\
z & = w/\sqrt{3}
\end{aligned} \right.\$ ，则 $\frac{\partial(x,y,z)}{\partial(u,v,w)} = \frac{1}{\sqrt{6}}$ ，有

$$I = \frac{3}{\sqrt{6}}\iiint_{u^{2} + v^{2} + w^{2} \leq 1}^{}(u^{2} + v^{2} + w^{2} - 1)dudvdw$$

利用球面坐标，有

$$I = \frac{3}{\sqrt{6}}\int_{0}^{2\pi}d\varphi\int_{0}^{\pi}d\theta\int_{0}^{1}(r^{2} - 1)r^{2}\sin\theta dr = - \frac{4\sqrt{6}}{15}\pi$$

例5 计算 $I = \iint_{\Sigma}^{}\frac{2\ dy\ dz}{x\cos^{2}x} + \frac{dz\ dx}{\cos^{2}y} - \frac{dx\ dy}{z\cos^{2}z}$ ，其中 $\Sigma$ 为球面 $x^{2} + y^{2} + z^{2} = 1$ 的外侧.

分析 虽然 $\Sigma$ 是闭曲面，但从积分式可看出该题不适宜用高斯公式计算。可利用曲面 $\Sigma$ （球面）的对称性来简化计算；为便于利用积分的对称性，将其转化为第一型的曲面积分也是不错的选择。

解 方法1 由球面 $\Sigma$ 的对称性，知

$$I = ∯_{\Sigma}^{}\left( \frac{2}{z\cos^{2}z} + \frac{1}{\cos^{2}z} - \frac{1}{z\cos^{2}z} \right)dxdy = ∯_{\Sigma}^{}\left( \frac{1}{z\cos^{2}z} + \frac{1}{\cos^{2}z} \right)dxdy$$

又由于 $\sum$ 关于 $z = 0$ 对称， $\frac{1}{\cos^{2}z}$ 是关于 $z$ 的偶函数， $\frac{1}{z\cos^{2}z}$ 是关于 $z$ 的奇函数，所以

$$∯_{\Sigma}^{}\frac{1}{\cos^{2}z}dxdy = 0,\quad ∯_{\Sigma}^{}\frac{1}{z\cos^{2}z}dxdy = 2∯_{\Sigma_{1}}^{}\frac{1}{z\cos^{2}z}dxdy$$

其中， $\sum_{1}^{}$ 为半球面 $z = \sqrt{1 - x^{2} - y^{2}}$ 的上侧.

由于 $\sum_{1}^{}$ 在 $xOy$ 面的投影为 $D_{xy}:x^{2} + y^{2} \leq 1$ ，于是

$$\begin{matrix}
I = 2\iint_{D_{xy}}^{}\frac{dxdy}{\sqrt{1 - x^{2} - y^{2}}\cos^{2}\sqrt{1 - x^{2} - y^{2}}} = 2\int_{0}^{2\pi}d\varphi\int_{0}^{1}\frac{\rho d\rho}{\sqrt{1 - \rho^{2}}\cos^{2}\sqrt{1 - \rho^{2}}} \\
 = 4\pi\int_{0}^{1}\frac{- d\sqrt{1 - \rho^{2}}}{\cos^{2}\sqrt{1 - \rho^{2}}} = - 4\pi\tan\sqrt{1 - \rho^{2}}|_{0}^{1} = 4\pi\tan 1.
\end{matrix}$$

方法 2 化为第一型曲面积分计算

球面 $\sum:x^{2} + y^{2} + z^{2} = 1$ 的外侧单位法向量为 $e_{n} = (x,y,z)$ ，将第二型曲面积分化为第一型，有

$$I = ∯_{\Sigma}^{}\left( \frac{2}{x\cos^{2}x},\frac{1}{\cos^{2}y}, - \frac{1}{z\cos^{2}z} \right) \cdot (x,y,z)dS = ∯_{\Sigma}^{}\left( \frac{2}{\cos^{2}x} + \frac{y}{\cos^{2}y} - \frac{1}{\cos^{2}z} \right)dS$$

由对称性知 $∯_{\Sigma}^{}\frac{y}{\cos^{2}y}\, dS = 0,$ $∯_{\Sigma}^{}\frac{dS}{\cos^{2}x} = ∯_{\Sigma}^{}\frac{dS}{\cos^{2}z}$ ，故

$$I = \iint_{\Sigma}^{}\frac{1}{\cos^{2}z}dS = 2\iint_{x^{2} + y^{2} \leq 1}^{}\frac{1}{\cos^{2}\sqrt{1 - x^{2} - y^{2}}} \cdot \frac{1}{\sqrt{1 - x^{2} - y^{2}}}dxdy = 4\pi\tan 1$$

评注 第二型曲面积分的对称性:

(1) (轮换对称性) 设有向曲面 $\sum$ 关于变量 $x,y,z$ 具有轮换对称性，则

$$\iint_{\Sigma}^{}\mathbf{F}(x,y,z) \cdot \mathbf{dS} = \iint_{\Sigma}^{}\mathbf{F}(y,z,x) \cdot \mathbf{dS} = \iint_{\Sigma}^{}\mathbf{F}(z,x,y) \cdot \mathbf{dS}$$

(2)（关于坐标面对称）设有向曲面 $\Sigma = \Sigma_{1} + \Sigma_{2}$ ，其中 $\Sigma_{1},\Sigma_{2}$ 关于 $z = 0$ 对称，则有

$$\iint_{\Sigma}^{}R(x,y,z)dxdy = \left\{ \begin{matrix}
0, & \text{若}R(x,y, - z) = R(x,y,z) \\
2\iint_{\Sigma_{1}}^{}R(x,y,z)dxdy, & \text{若}R(x,y, - z) = - R(x,y,z)
\end{matrix} \right.\ $$

例6 记第二型的曲面积分 $I_{t} = \iint_{\Sigma_{t}}^{}P\, dy\, dz + Q\, dz\, dx + R\, dx\, dy$ ，其中 $P = Q = R = f((x^{2} + y^{2})z)$ ，有向曲面 $\Sigma_{t}$ 是圆柱体 $x^{2} + y^{2} \leq t^{2},0 \leq z \leq 1$ 的表面外侧.

（1）若函数 $f(x)$ 连续可导，求极限 $\lim_{t \rightarrow 0^{+}}\frac{I_{t}}{t^{4}}$ ;

(2) 若 $f(x)$ 仅在 x=0 可导，在其余点连续，求（1）中的极限.

分析 若 $f(x)$ 连续可导，利用高斯公式计算曲面积分 $I_{t}$ 相对较简，否则只能分片计算曲面积分。计算中要充分利用各类积分的对称性，使计算得到简化。

解（1）记 $\sum_{t}^{}$ 所围成的区域为 $\Omega$ ，由高斯公式

$$I_{t} = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dxdydz = \iiint_{\Omega}^{}(2xz + 2yz + x^{2} + y^{2})f'((x^{2} + y^{2})z)dxdydz$$

由对称性 $\iiint_{\Omega}^{}(2xz + 2yz)f'((x^{2} + y^{2})z)dxdydz = 0$ ，从而
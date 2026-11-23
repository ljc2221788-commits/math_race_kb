chars=11394 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第6章 多元向量值函数积分学 | part=1/11
<!-- src_book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | volume=vol2 | chapter=# 第6章 多元向量值函数积分学 -->
# 第6章 多元向量值函数积分学

知识结构

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId27.jpg){width="6.0in" height="3.873839676290464in"}

## 6.1 第二型曲线积分

计算第二型的曲线积分，通常是将曲线的参数方程代入积分表达式，化为定积分来计算.

设 $L:x = x(t),y = y(t),z = z(t)(t:\alpha \rightarrow \beta)$ 是空间有向光滑曲线，则

$$\begin{matrix}
\int_{L}^{}p(x,y,z)dx + Q(x,y,z)dy + R(x,y,z)dz \\
 = \int_{\alpha}^{\beta}\lbrack P(x(t),y(t),z(t))\dot{x}(t) + Q(x(t),y(t),z(t))\dot{y}(t) + R(x(t),y(t),z(t))\dot{z}(t)\rbrack dt
\end{matrix}$$

若 $L:x = x(t)$ , $y = y(t)$ ( $t:\alpha \rightarrow \beta$ ) 为 xOy 面的平面曲线，在上面积分中取 $z(t) \equiv 0$ 即可.

当曲线方程参数化有困难或积分难以计算时，就需要考虑积分是否与路径无关，或利用格林公式（平面曲线积分）、斯托克斯公式（空间曲线积分）来计算.

平面曲线积分与路径无关的条件

设 D 是平面单连通区域，函数 $P(x,y)$ , $Q(x,y)$ 在 D 上具有一阶连续偏导数，则下列四条等价：

（1）对于 D 内任一分段光滑的简单闭曲线 L，有

$$\oint_{L}^{}P(x,y)dx + Q(x,y)dy = 0$$

（2）曲线积分 $\int_{L}^{}P(x,y)dx + Q(x,y)dy$ 的值在 $D$ 内与曲线的路径无关，只与曲线的起点与终点的位置有关；

（3）在 D 内存在二元函数 $u(x,y)$ ，使得

$$d\lbrack u(x,y)\rbrack = P(x,y)dx + Q(x,y)dy$$

此时

$$u(x,y) = \int_{\left( x_{0},y_{0} \right)}^{(x,y)}P(x,y)dx + Q(x,y)dy = \int_{x_{0}}^{x}P\left( x,y_{0} \right)dx + \int_{y_{0}}^{y}Q(x,y)dy,\text{其中}\left( x_{0},y_{0} \right) \in D;$$

(4) $\forall(x,y) \in D$ ，满足 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}.$

## 格林（Green）公式

设 D 是由分段光滑的曲线 L 所围成的平面区域, 函数 $P(x,y)$ , $Q(x,y)$ 在 D 上具有一阶连续偏导数, 则有

$$\oint_{L}^{}Pdx + Qdy = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy$$

其中 L 为 D 的边界正方向（沿该方向，D 保持在 L 的左侧）.

平面曲线积分的常用方法:

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId31.jpg){width="6.0in" height="1.7044663167104113in"}

计算中要注意：（1）曲线的方向、起点与终点及分段点；（2）曲线是否封闭，所围区域是否包含被积函数的奇点；（3）是否满足格林公式的条件；（4）曲线积分是否与路径无关；（5）第二型曲线积分不具有"积分不等式性质"与"积分中值定理"，要完成相关任务需转换为第一型或利用格林公式.

## 斯托克斯（Stokes）公式

设 L 为分段光滑的空间有向闭曲线，S 是以 L 为边界的分片光滑的有向曲面，L 的正向与 S 的侧（即法向量的指向）符合右手法则，函数 $P(x,y,z),Q(x,y,z),R(x,y,z)$ 在曲面 S（连同边界 L）上具有一阶连续偏导数，则有

$$\begin{matrix}
\int_{L}^{}Pdx + Qdy + Rdz = \iint_{S}^{}\left( \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z} \right)dydz + \left( \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x} \right)dzdx + \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy, \\
 = \iint_{S}^{}\left| \begin{matrix}
dydz & dzdx & dxdy \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
P & Q & R
\end{matrix} \right| = \iint_{S}^{}\left| \begin{matrix}
\cos\alpha & \cos\beta & \cos\gamma \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
P & Q & R
\end{matrix} \right|dS
\end{matrix}$$

例1 计算曲线积分 $I = \int_{L}^{}\frac{x\, dy - y\, dx}{4x^{2} + y^{2}}$ ，其中曲线 $L$ 为以下几种情况：

(1) L 是沿圆周 $(x - 1)^{2} + y^{2} = a^{2}$ ( $a > 0,a \neq 1$ )，其方向为逆时针方向；

(2) L 是从点 $A( - 1,0)$ 经点 $B(1,0)$ 到点 $C( - 1,2)$ 的路径， $\overrightarrow{AB}$ 为下半圆周， $\overline{BC}$ 为直线段.

分析 这里 $P = \frac{- y}{4x^{2} + y^{2}}$ , $Q = \frac{x}{4x^{2} + y^{2}}$ , 易验证 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x},(x,y) \neq (0,0)$ , 在不包含原点在内的单连通区域内, 积分与路径无关. 因而在第 (1) 小题中, 需讨论圆周 $(x - 1)^{2} + y^{2} = a^{2}$ 是否包围了原点, 分情况计算; 在第 (2) 小题中, $L$ 是非闭的, 虽然积分与路径无关, 但不能选择直线段 $\overline{AC}$ 为路径, 因为由 $\widehat{AB} + \overline{BC} + \overline{CA}$ 构成的闭曲线包围了原点. 可以选取下面两种方法解决: 一是添加有向线段 $\overline{CA}$ 以及挖去原点的椭圆 (充分小), 使之构成一个复连通区域, 用格林公式求解; 另一种方法是选择平行于坐标轴的四条直线段 (非闭路) 作为路径, 以简化计算.

解（1）这里 $P = \frac{- y}{4x^{2} + y^{2}}$ ， $Q = \frac{x}{4x^{2} + y^{2}}$ ，有

$$\frac{\partial P}{\partial y} = \frac{y^{2} - 4x^{2}}{\left( 4x^{2} + y^{2} \right)^{2}} = \frac{\partial Q}{\partial x},(x,y) \neq (0,0)$$

由 $L:(x - 1)^{2} + y^{2} = a^{2}$ 所围成的平面区域记为 D，

当 $a < 1$ 时， $(0,0) \notin D$ ，由格林公式得

$$I = \oint_{L}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy = 0$$

当 $a > 1$ 时， $(0,0) \in D,(0,0)$ 为奇点，在 $D$ 内作一小椭圆 $L_{1}:4x^{2} + y^{2} = \varepsilon^{2}(\varepsilon > 0$ ，充分小），其方向为顺时针方向，于是

$$\oint_{L + L_{1}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy = 0$$

从而

$$\oint_{L}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \oint_{L_{1}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = = \frac{1}{\varepsilon^{2}}\oint_{L_{1}^{-}}^{}xdy - ydx = \frac{1}{\varepsilon^{2}}\iint_{D}^{}2d\sigma = \frac{2}{\varepsilon^{2}}\pi \cdot \frac{\varepsilon}{2} \cdot \varepsilon = \pi$$

（2）方法 1 添加有向线段 $\overline{CA}$ : $x = - 1$ , $(y:2 \rightarrow 0)$ ，并在闭路 $L + \overline{CA}$ 内作一小椭圆 $L_{\varepsilon}$ : $4x^{2} + y^{2} = \varepsilon^{2}$ ( $\varepsilon > 0$ ，充分小)，其方向为顺时针方向（如图 6.1(a) 所示），由 $L$ 、 $\overline{CA}$ 与 $L_{\varepsilon}$ 所围成的平面复连通区域记为 $D$ ，由格林公式得

$$\oint_{L + \overline{CA} + L_{\varepsilon}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)d\sigma = 0$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId35.jpg){width="3.4444444444444446in" height="3.9027777777777777in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId38.jpg){width="3.8333333333333335in" height="4.138888888888889in"}

图6.1

又

$$\int_{\overline{CA}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = - \int_{2}^{0}\frac{1}{4 + y^{2}}dy = \int_{0}^{2}\frac{1}{4 + y^{2}}dy = \frac{\pi}{8}$$

$$\oint_{L_{\varepsilon}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \frac{1}{\varepsilon^{2}}\oint_{L_{\varepsilon}}^{}xdy - ydx = - \frac{2}{\varepsilon^{2}}\iint_{D_{\varepsilon}}^{}d\sigma = - \frac{2}{\varepsilon^{2}} \cdot \pi \cdot \frac{\varepsilon}{2} \cdot \varepsilon = - \pi$$

故

$$I = \int_{L}^{} = \oint_{L + \overline{CA} + L_{\varepsilon}}^{} - \int_{\overline{CA}}^{} - \oint_{L_{\varepsilon}}^{} = = 0 - \frac{\pi}{8} - ( - \pi) = \frac{7\pi}{8}$$

方法2 由 $\frac{\partial P}{\partial y} = \frac{y^{2} - 4x^{2}}{(4x^{2} + y^{2})^{2}} = \frac{\partial Q}{\partial x},(x,y) \neq (0,0)$ 知曲线积分与路径无关，选择路径为直线段 $\overline{AD} \rightarrow \overline{DE} \rightarrow \overline{EF} \rightarrow \overline{FC}$ ，如图6.1(b)所示.

$\overline{AD}$ : x = -1, y 从 0 到 -1, dx = 0,

$$\int_{\overline{AD}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = - \int_{0}^{- 1}\frac{1}{4 + y^{2}}dy = \frac{1}{2}\arctan\frac{1}{2};$$

$\overline{DE}$ : y = -1, x 从 -1 到 1, dy = 0,

$$\int_{\overline{DE}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \int_{- 1}^{1}\frac{1}{4x^{2} + 1}dx = \arctan 2;$$

$\overline{EF}$ : x=1, y 从 -1 到 2, dx=0,

$$\int_{\overline{EF}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \int_{- 1}^{2}\frac{1}{4 + y^{2}}dy = \frac{\pi}{8} + \frac{1}{2}\arctan\frac{1}{2};$$

$\overline{FC}$ : y=2, x 从 1 到 -1, dy=0,

$$\int_{\overline{FC}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \int_{1}^{- 1}\frac{- 2}{4x^{2} + 4}dx = \frac{\pi}{4}$$

所以

$$\begin{aligned}
I & = \int_{L}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \left( \int_{\overline{AD}}^{} + \int_{\overline{DE}}^{} + \int_{\overline{EF}}^{} + \int_{\overline{FC}}^{} \right)\frac{xdy - ydx}{4x^{2} + y^{2}} \\
 & = \arctan 2 + \arctan\frac{1}{2} + \frac{\pi}{8} + \frac{\pi}{4} = \frac{\pi}{2} + \frac{3\pi}{8} = \frac{7\pi}{8}
\end{aligned}$$

评注（1）因为积分 $\int_{L}^{}\frac{x\, dy - y\, dx}{4x^{2} + y^{2}}$ 的分母为 $4x^{2} + y^{2}$ ，所以作挖去奇点(0,0)的辅助线为椭圆 $L_{\varepsilon}$ : $4x^{2} + y^{2} = \varepsilon^{2}$ 以便于积分计算。如果分母改变，辅助曲线也要相应地改变。

（2）在第（2）小题的计算中，如果取 $\overline{AC}$ : $x = - 1(y:0 \rightarrow 2)$ ，则

$$\int_{L}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \int_{\overline{AC}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = - \int_{0}^{2}\frac{1}{4 + y^{2}}dy = - \frac{\pi}{8}.$$

这样做是不对的. 原因是闭曲线 $L + \overline{AC}$ 内包含了积分的奇点 $(0,0)$ ，在该区域内内 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ 不恒成立. 例2 设椭圆 $\frac{x^{2}}{4} + \frac{y^{2}}{9} = 1$ 在 $A\left( 1,\frac{3\sqrt{3}}{2} \right)$ 点的切线交 $y$ 轴于 $B$ 点，设 $L$ 为从 $A$ 到 $B$ 的直线段，试计算： $\int_{L}^{}\left( \frac{\sin y}{x + 1} - \sqrt{3}y \right)dx + \lbrack\cos y\ln(x + 1) + 2\sqrt{3}x - \sqrt{3}\rbrack dy.$

分析 容易验证曲线积分与路径有关，所以应先求出直线段 $AB$ 的方程再作曲线积分. 若直接积分有困难，可添加路径构成闭曲线再用格林公式.

解 先求椭圆在点 A 的切线方程.

椭圆在点 A 的切线斜率为 $y' = - \frac{9x}{4y}|_{A} = - \frac{3}{2\sqrt{3}}$ ，切线方程为

$$y - \frac{3\sqrt{3}}{2} = - \frac{3}{2\sqrt{3}}(x - 1),$$

如图 6.2 所示，切线与 y 轴的交点为 $B(0,2\sqrt{3})$ ，得直线段 AB 的方程为：

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId41.jpg){width="3.2916666666666665in" height="4.013888888888889in"}

$$L:y = - \frac{\sqrt{3}}{2}x + 2\sqrt{3}(x:1 \rightarrow 0).$$

直接积分有困难，取点 $C\left( 0,\frac{3\sqrt{3}}{2} \right)$ ，添加辅助线段 $\overline{BC}$ 与 $\overline{CA}$ ，有

图6.2

$$\int_{L}^{} = \oint_{L + \overline{BC} + \overline{CA}}^{} - \int_{\overline{BC}}^{} - \int_{\overline{CA}}^{},$$

由格林公式得

$$\begin{aligned}
\oint_{l + \overline{BC} + \overline{CA}}^{} & = \iint_{D}^{}\left\lbrack \frac{\cos y}{x + 1} + 2\sqrt{3} - \frac{\cos y}{x + 1} + \sqrt{3} \right\rbrack d\sigma \\
 & = \iint_{D}^{}3\sqrt{3}d\sigma = 3\sqrt{3} \cdot \frac{1}{2} \cdot 1 \cdot \frac{\sqrt{3}}{2} = \frac{9}{4},
\end{aligned}$$

又

$$\int_{\overline{BC}}^{} = \int_{2\sqrt{3}}^{\frac{3\sqrt{3}}{2}}( - \sqrt{3})dy = \frac{3}{2},$$

$$\int_{\overline{CA}}^{} = \int_{0}^{1}\left( \frac{\sin\frac{3\sqrt{3}}{2}}{x + 1} - 3 \cdot \frac{3\sqrt{3}}{2} \right)dx = \sin\frac{3\sqrt{3}}{2} \cdot \ln 2 - \frac{9}{2}$$

所以所求的积分

$$\int_{L}^{} = \frac{9}{4} - \frac{3}{2} - \sin\frac{3\sqrt{3}}{2} \cdot \ln 2 + \frac{9}{2} = \frac{21}{4} - \sin\frac{3\sqrt{3}}{2} \cdot \ln 2$$

例3 设函数 $u(x,y),v(x,y)$ 在闭区域 $D:x^{2} + y^{2} \leq 1$ 上有一阶连续偏导数，又 $f(x,y) = v(x,y)i + u(x,y)j,g(x,y) = \left( \frac{\partial u}{\partial x} - \frac{\partial u}{\partial y} \right)i + \left( \frac{\partial v}{\partial x} - \frac{\partial v}{\partial y} \right)j,$ 且在 $D$ 的边界上有 $u(x,y) \equiv 1,v(x,y) \equiv y,$ 求 $\iint_{D}^{}f \cdot g\, d\sigma.$

分析 由于只知道函数 $u(x,y),v(x,y)$ 在区域 $D$ 的边界上的表达式, 所以可利用格林公式将二重积分化为曲线积分来计算.

解 因为 $f \cdot g = v\left( \frac{\partial u}{\partial x} - \frac{\partial u}{\partial y} \right) + u\left( \frac{\partial v}{\partial x} - \frac{\partial v}{\partial y} \right) = v \cdot \frac{\partial u}{\partial x} + u \cdot \frac{\partial v}{\partial x} - \left( v \cdot \frac{\partial u}{\partial y} + u \cdot \frac{\partial v}{\partial y} \right) = \frac{\partial(uv)}{\partial x} - \frac{\partial(uv)}{\partial y},$

$D$ 的边界正向曲线为 $L:x = \cos\theta,y = \sin\theta(\theta:0 \rightarrow 2\pi)$ ，由格林公式得

$$\begin{matrix}
\iint_{D}^{}\mathbf{f} \cdot \mathbf{g}d\sigma = \iint_{D}^{}\left( \frac{\partial(uv)}{\partial x} - \frac{\partial(uv)}{\partial y} \right)d\sigma = \oint_{L}^{}uvdx + uvdy \\
 = \oint_{L}^{}ydx + ydy = - \iint_{D}^{}dxdy = - \pi
\end{matrix}$$

评注 格林公式建立了二重积分与其区域边界上曲线积分的联系，当只有被积函数在区域边界上的信息时，要用曲线积分来计算.

例 4 计算曲线积分 $I = \oint_{L}^{}\frac{ydx - xdy}{3x^{2} - 2xy + 3y^{2}}$ ，其中L为 $|x| + |y| = 1$ 沿正向一周.

分析 $L$ 是由四条直线段构成的闭曲线，分别沿四条直线段作积分计算工作量较大. 易验证当 $(x,y) \neq (0,0)$ 时有 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ ，所以在挖掉原点的复连通区域内利用格林公式计算会更简便.

解 这里 $P(x,y) = \frac{y}{3x^{2} - 2xy + 3y^{2}}$ ， $Q(x,y) = \frac{- x}{3x^{2} - 2xy + 3y^{2}}$ ，当 $(x,y) \neq (0,0)$ 时有

$$\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x} = \frac{3(x^{2} - y^{2})}{(3x^{2} - 2xy + 3y^{2})^{2}}.$$

方法1 在曲线 $L$ 内作圆 $C:x = r\cos\theta,y = r\sin\theta$ （沿顺时针方向），记 $L$ 与 $C$ 围成的区域为 $D$ ，由格林公式得

$$\oint_{L + C}^{}Pdx + Qdy = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy = 0$$

所以
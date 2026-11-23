chars=10999 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第4章 多元函数微分学 | part=7/7
若 $\mathbf{n}_{1}//\mathbf{n}_{2}$ ，取 $\mathbf{\tau} = (l,m,n)\bot\mathbf{n}_{1}$ ，则过 $P_{0}$ 点以τ 为方向向量的直线L一定在曲面S上；若 $\mathbf{n}_{1}\rangle \ll \mathbf{n}_{2}$ ，取 $\mathbf{\tau} = \mathbf{n}_{1} \times \mathbf{n}_{2}$ ，则过 $P_{0}$ 点以τ 为方向向量的直线L一定在曲面S上.

故无论何种情况，S都是柱面.

例 14 设 $F(x,y,z)$ 具有连续偏导数，且对任意实数t有 $F(tx,ty,tz) = t^{k}F(x,y,z)$ （k是自然数），试证：曲面 $F(x,y,z) = 0$ 上任意点的切平面相交于一点.

分析 求出曲面上任意点处的切平面方程，再看是否所有切平面都过同一点.

证明 在 $F(tx,ty,tz) = t^{k}F(x,y,z)$ 的两边对t求导，并令t = 1得

$$xF_{x} + yF_{y} + zF_{z} = kF$$

（\*）

设 $M_{0}(x_{0},y_{0},z_{0})$ 为曲面上的一点，则过该点的切平面

$$F_{x}(M_{0})(x - x_{0}) + F_{y}(M_{0})(y - y_{0}) + F_{z}(M_{0})(z - z_{0}) = 0$$

利用（\*）式化简得

$$xF_{x}(M_{0}) + yF_{y}(M_{0}) + zF_{z}(M_{0}) = 0$$

可见，曲面在任一点的切平面均过坐标原点.

评注 若F对任意t均有 $F(tx,ty,tz) = t^{k}F(x,y,z)$ ，则称F为 $x,y,z$ 的k次齐次函数. 易验证：若$F(x,y,z)$ 为 $x,y,z$ 的齐次函数，则曲面 $F(x - x_{0},y - y_{0},z - z_{0}) = 0$ 是以 $(x_{0},y_{0},z_{0})$ 为顶点的锥面，锥面上任一点的切平面都过顶点.

例15 已知锐角 $\bigtriangleup ABC$ ，若取点 $P(x,y)$ ，令 $f(x,y) = \mid AP \mid + \mid BP \mid + \mid CP \mid ( \mid \cdot \mid$ 表示线段的长度）.证明：在 $f(x,y)$ 取极值的点 $P_{0}$ 处，向量 $\overrightarrow{P_{0}A},\overrightarrow{P_{0}B},\overrightarrow{P_{0}C}$ 所夹的角相等.

分析 为便于讨论，写出函数 $f(x,y)$ 的坐标表达式，由 $P_{0}$ 一定是f 的驻点可得 \$ { x } \| \_ { P \_ { 0 } } = { y } \| \_ { P \_ { 0 } } = 0\$ 根据该关系式去讨论几个向量夹角的余弦，并说明它们相等.

证明 设 $A,B,C$ 三点的坐标为 $(x_{i},y_{i})(i = 1,2,3)$ ，极值点 $P_{0}$ 的坐标为 $(x_{0},y_{0})$ ，则

$$\overrightarrow{P_{0}A} = \left( x_{1} - x_{0},y_{1} - y_{0} \right),\quad\overrightarrow{P_{0}B} = \left( x_{2} - x_{0},y_{2} - y_{0} \right),\quad\overrightarrow{P_{0}C} = \left( x_{3} - x_{0},y_{3} - y_{0} \right)$$

又 $f(x,y) = \sum_{i = 1}^{3}\sqrt{\left( x - x_{i} \right)^{2} + \left( y - y_{i} \right)^{2}},$

$$\left\{ \begin{matrix}
\frac{\partial f}{\partial x} = \sum_{i = 1}^{3}\frac{x - x_{i}}{\sqrt{(x - x_{i})^{2} + (y - y_{i})^{2}}} \\
\frac{\partial f}{\partial y} = \sum_{i = 1}^{3}\frac{y - y_{i}}{\sqrt{(x - x_{i})^{2} + (y - y_{i})^{2}}}
\end{matrix} \right.\ $$

极值点 $P_{0} = (x_{0},y_{0})$ 应满足 \$ { x } \| \_ { P \_ { 0 } } = { y } \| \_ { P \_ { 0 } } = 0\$ ，即0

$$\left\{ \begin{matrix}
 - \frac{x_{0} - x_{1}}{\sqrt{\left( x_{0} - x_{1} \right)^{2} + \left( y_{0} - y_{1} \right)^{2}}} = \sum_{i = 2}^{3}\frac{x_{0} - x_{i}}{\sqrt{\left( x_{0} - x_{i} \right)^{2} + \left( y_{0} - y_{i} \right)^{2}}} \\
 - \frac{y_{0} - y_{1}}{\sqrt{\left( x_{0} - x_{1} \right)^{2} + \left( y_{0} - y_{1} \right)^{2}}} = \sum_{i = 2}^{3}\frac{y_{0} - y_{i}}{\sqrt{\left( x_{0} - x_{i} \right)^{2} + \left( y_{0} - y_{i} \right)^{2}}}
\end{matrix} \right.\ $$

以上两式两边平方再相加，得

$$\cos\left( \overrightarrow{P_{0}B},\overrightarrow{P_{o}C} \right) = \frac{\left( x_{0} - x_{2} \right)\left( x_{0} - x_{3} \right) + \left( y_{0} - y_{2} \right)\left( y_{0} - y_{3} \right)}{\sqrt{\left( x_{0} - x_{2} \right)^{2} + \left( y_{0} - y_{2} \right)^{2}}\sqrt{\left( x_{0} - x_{3} \right)^{2} + \left( y_{0} - y_{3} \right)^{2}}} = - \frac{1}{2}$$

同理 $\cos(\overrightarrow{P_{0}A},\overrightarrow{P_{0}B}) = \cos(\overrightarrow{P_{0}A},\overrightarrow{P_{0}C}) = - \frac{1}{2}.$ . 所以命题成立.

例16 设光滑闭曲面S： $F(x,y,z) = 0$ ，证明：S上任意两个相距最远点处的切平面相互平行，且垂直于这两点的连线.

分析 S 上两个相距最远点是两点间的距离函数满足曲面方程 $F(x,y,z) = 0$ 的最大值点，因而是对应Lagrange函数的驻点，由此可推出所证结论.

证明 因为S是光滑封闭曲面，故满足：

（1） $F(x,y,z)$ 在一个包含 的开域内有连续一阶偏导数，且S $F_{x}^{2} + F_{y}^{2} + F_{z}^{2} \neq 0$

（2）S上必有相距最远的点.

设 $P_{0}(x_{0},y_{0},z_{0}),\ Q_{0}(u_{0},\nu_{0},w_{0})$ 为 S 上两个相距最远点，则点 $R_{0}(x_{0},y_{0},z_{0},u_{0},\nu_{0},w_{0})$ 是函数$f(x,y,z,u,\nu,w) = (x - u^{2}) + (y - \nu)^{2} + (z - w)^{2}$ 在约束条件 $F(x,y,z) = 0,F(u,\nu,w) = 0$ 下的极大值点.

作 Lagrange 函数

$$L(x,y,z,u,v,w,\lambda,\mu) = f(x,y,z,u,v,w) + \lambda F(x,y,z) + \mu F(u,v,w)$$

则存在 $\lambda_{0},\mu_{0}$ 使 $\nabla L|_{R_{0}} = 0$ ，即有

$$\left\{ \begin{matrix}
2(x_{0} - u_{0}) + \lambda_{0}F_{x}(x_{0},y_{0},z_{0}) = 0 \\
2(y_{0} - v_{0}) + \lambda_{0}F_{y}(x_{0},y_{0},z_{0}) = 0 \\
2(z_{0} - w_{0}) + \lambda_{0}F_{z}(x_{0},y_{0},z_{0}) = 0 \\
 - 2(x_{0} - u_{0}) + \mu_{0}F_{u}(u_{0},v_{0},w_{0}) = 0 \\
 - 2(y_{0} - v_{0}) + \mu_{0}F_{v}(u_{0},v_{0},w_{0}) = 0 \\
 - 2(z_{0} - w_{0}) + \mu_{0}F_{w}(u_{0},v_{0},w_{0}) = 0
\end{matrix} \right.\ $$

由前3式知： $(x_{0} - u_{0},y_{0} - \nu_{0},z_{0} - w_{0})//(F_{x},F_{y},F_{z})|_{P_{0}}$ ，这说明 在点S $P_{0}$ 处的切平面垂直于 $\overline{P_{0}Q_{0}}$ ；由后3式知，S 在点 $Q_{0}$ 处的切平面也垂直于 $\overline{P_{0}Q_{0}}$ ，故S 在点 $P_{0},Q_{0}$ 的切平面相互平行，且垂直于这两点之间连线 $P_{0}Q_{0}$ .

例17 设一礼堂的顶部是一个半椭球面，其方程为 $z = 4\sqrt{1 - \frac{x^{2}}{16} - \frac{y^{2}}{36}}$ ，求下雨时过房顶上点$P(1,3,\sqrt{11})$ 处的雨水流下的路线方程（不计摩擦）.

分析 雨水在椭球面上会沿着z 值下降最快的方向下流，即沿着z 的梯 $gradz = \frac{\widehat{\sigma}z}{\widehat{\sigma}x}i + \frac{\widehat{\sigma}z}{\widehat{\sigma}y}j$ 的反方向向下流，因而雨水从椭球面上流下的路线在坐标面 $xOy$ 上的投影曲线上任一点处的切线应与gradz平行. 由此可得到所求问题的解.

解 由椭球方程 $z = 4\sqrt{1 - \frac{x^{2}}{16} - \frac{y^{2}}{36}}$ ，得

$$gradz = \frac{\partial z}{\partial x}\mathbf{i} + \frac{\partial z}{\partial y}\mathbf{j} = \left( - \frac{x}{4\sqrt{1 - \frac{x^{2}}{16} - \frac{y^{2}}{36}}}, - \frac{y}{9\sqrt{1 - \frac{x^{2}}{16} - \frac{y^{2}}{36}}} \right)$$

雨水沿着 z 下降最快的方向向下流，即沿着gradz 的反方向向下流，因而雨水从椭球面上流下的路线在坐标面 $xOy$ 上的投影曲线上任一点处的切线应与gradz 平行.

设雨水流下的路线在 $xOy$ 面上的投影曲线的方程为 $f(x,y) = 0$ ，其上任一点处的切向量为$(\mathtt{d}x,\mathtt{d}y)$ ，由 $(\mathtt{d}x,\mathtt{d}y)$ //gradz 得

$$\frac{dy}{dx} = \frac{4y}{9x},$$

解之得 $y = Cx^{\frac{4}{9}}$ ,以它为准线，母线平行于z 轴的柱面方程为 $y = Cx^{\frac{4}{9}}$

令 $x = 1,y = 3$ ，知 $C = 3$ ，故过房顶上点 $P(1,3,\sqrt{11})$ 的雨水流下的路线方程为

$$\left\{ \begin{matrix}
z = 4\sqrt{1 - \frac{x^{2}}{16} - \frac{y^{2}}{36}} \\
y = 3x^{\frac{4}{9}}
\end{matrix} \right.\ $$

## 习题 4.3

1.  已知 $f(x,y)$ 在点(0, 0)的某邻域内连续，且 \$\\operatorname\* { l i m } \_ { x \\to 0 \\atop y \\to 0 } { \\frac { f ( x , y ) - x y } { \\left( x \^ { 2 } + y \^ { 2 } \\right) \^ { 2 } } } = 1\$ . 试问： $f(x,y)$ 在点(0, 0)是否取得极值，是极大还是极小值？

2.  求函数 $z = (1 + \mathbf{e}^{y})\cos x - y\mathbf{e}^{y}$ 的极值点与极值.

3.  设二次函数 $y = \varphi(x)$ （其中， $x^{2}$ 1 x项的系数为 ）的图形与 轴的交点为 $\left( \frac{1}{2},0 \right)$ ( ,0)B及 ，其中 $B =$ $\lim_{x \rightarrow 0^{+}}\left( \frac{d}{dx}\int_{0}^{\sqrt{x}}{2e^{\sin t}dt - \frac{1}{\sqrt{x}}} \right)$ ，求使二元函数 $I(\alpha,\beta) = \int_{0}^{1}\lbrack\varphi(x) - (\alpha x + \beta)\rbrack^{2}dx$ 取得最小的实数 $\alpha,\beta$ 的值.4. 设 $z = z(x,y)$ 是由 $x^{2} - 6xy + 10y^{2} - 2yz - z^{2} + 18 = 0$ 确定的函数，求 $z = z(x,y)$ 的极值点和极值.

4.  设 $z = f(x,y)$ 在有界闭区域D上有二阶连续偏导数，且 $\frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}x^{2}} + \frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}y^{2}} = 0\ ,\frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}x\widehat{\sigma}y} \neq 0$ ，证明z的最值只能在D的边界上取到.

5.  求二元函数 $z = f(x,y) = x^{2}y(4 - x - y)$ 在由直线 $x + y = 6,x$ 轴和y轴所围成的闭区域D上的最大值与最小值.

6.  证明： $\ Y_{1}\mathbf{x} \geq 0,y \geq 0$ 0时，有 $\frac{x^{2} + y^{2}}{4} \leq \mathbf{e}^{x + y - 2}$

7.  在椭球面 $2x^{2} + 2y^{2} + z^{2} = 1$ 上求一点，使函数 $f(x,y,z) = x^{2} + y^{2} + z^{2}$ 在该点沿方向 $\mathbf{l} = \mathbf{i} - \mathbf{j}$ 的方向导数最大.

8.  某公司可通过电台及报纸两种方式做销售某种商品的广告，根据统计资料，销售收入R（万元）与电台广告费用 $x_{1}$ （万元）及报纸广告费用 $x_{2}$ （万元）之间的关系有如下经验公式：

$$R = 15 + 14x_{1} + 32x_{2} - 8x_{1}x_{2} - 2x_{1}^{2} - 10x_{2}^{2}$$

（1）在广告费用不限的情况下，求最优广告策略；

（2）若提供的广告费用为1. 5万元，求相应的最优广告策略.

10. 从已知 $\bigtriangleup ABC$ 的内部的点 P 向三条边作三条垂线，求使此三条垂线的乘积为最大的点 P 的位置.

11. 在第一卦限内作椭球面 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1$ 的切平面，使切平面与三个坐标面所围成的四面体体积最小，求切点坐标.

12. 设四边形各边长一定，分别为 $a,b,c,d.$ 问何时四边形面积最大？

13. 设f为可微函数. 证明：曲面 $z = xf\left( \frac{y + 1}{x} \right) + 2$ 上任一点处的切平面都相交于一点.

14. 证明：曲面 $z + \sqrt{x^{2} + y^{2} + z^{2}} = x^{3}f\left( \frac{y}{x} \right)$ 任意点处的切平面在Oz轴上的截距与切点到坐标原点的距离之比为常数，并求出此常数

15. 证明旋转曲面 $z = f\left( \sqrt{x^{2} + y^{2}} \right)\left( f' \neq 0 \right)$ 上任一点处的法线与旋转轴相交.

16. 在空间（平面）中，设 $P_{1},P_{2}$ 分别属于点集 $T_{1},T_{2}$ ，如果距离\| $P_{1}P_{2}|$ 是 $T_{1},T_{2}$ 中任意两点距离中的最小（大）值，则称 $P_{1},P_{2}$ 是点集 $T_{1},T_{2}$ 的最近（远）点. 则下列结论成立：

（1）在空间（平面）中，如果Γ是光滑闭曲线，点P是Γ上与点Q的最近（远）点，则直线 $PQ$ 在点P与Γ垂直（即PQ与Γ在点P的切线垂直. 如果两点P与 $\mathcal{Q}$ 重合，则规定 $PQ$ 与任何直线垂直）.

（2）在空间中，如果 $\Sigma$ 是光滑闭曲面，点 P 是 $\Sigma$ 上与点 Q 的最近（远）点. 则直线 $PQ$ 在点 P与 $\Sigma$ 垂直（即 $PQ$ 与 $\Sigma$ 在点P的切平面垂直. 如果两点 $P$ 与 $\mathbf{Q}$ 重合，则规定 $PQ$ 与任何平面垂直）.

（3）在空间（平面）中，点 $P_{1},P_{2}$ 分别是光滑闭曲线 $\Gamma_{1},\Gamma_{2}$ 之间的最近（远）点，则直线 $P_{1}P_{2}$ 是 $\Gamma_{1},\Gamma_{2}$ 的公垂线.

（4）在空间中，点 $P_{1},P_{2}$ 分别是光滑闭曲面 $\Sigma_{1},\Sigma_{2}$ 之间的最近（远）点. 则直线 $P_{1}P_{2}$ 是 $\Sigma_{1},\Sigma_{2}$ 的公垂线

注：以上结论统称为最近（远）距离的垂线原理

17. 设函数 $u = F(x,y,z)$ 在条件 $\varphi(x,y,z) = 0$ 和 $\psi(x,y,z) = 0$ 下在点 $(x_{0},y_{0},z_{0})$ 取得极值m，证明：三曲面 $F(x,y,z) = m,\ \varphi(x,y,z) = 0$ 和 \$( x , y , z ) = 0 \$ 在点 $(x_{0},y_{0},z_{0})$ 的三条法线共面，其中 $F,\varphi,\psi$ 均具有一阶连续偏导数 ，且偏导数不同时为零.

18. 设有一表面光滑的橄榄球，它的表面形状是由长半轴为 6，短半轴为 3 的椭圆绕其长轴旋转所得的旋转椭球面. 在无风的细雨天，将该球放在室外草坪上，使长轴在水平位置，求雨水从椭球面上流下的路线方程.

## 综合题4

1.  试求通过三条直线：

$$\left\{ \begin{matrix}
x = 0 \\
y - z = 0
\end{matrix},\left\{ \begin{matrix}
x = 0 \\
x + y - z = - 2
\end{matrix},\left\{ \begin{matrix}
x = \sqrt{2} \\
y - z = 0
\end{matrix} \right.\  \right.\  \right.\ $$

的圆柱面方程.

2.  证明：若函数f( , )x y 在区域D 内分别对每一个变量x 和y 是连续的，而且对其中一个是单调的，则 $f(x,y)$ 是D 内的二元连续函数.

3.  设 $F(u,\nu)$ 可微， $y = y(x)$ 是由方程 $F(x\mathbf{e}^{x + y},f(xy)) = x^{2} + y^{2}$ 所确定的隐函数，其中 $f(x)$ 满足$\int_{1}^{xy}f(t)dt = x\int_{1}^{y}f(t)dt + y\int_{1}^{x}f(t)dt$ ，f(1) 1= 的连续函数，求 $\frac{dy}{dx}$

4.  设有方程 $\frac{x^{2}}{a^{2} + u} + \frac{y^{2}}{b^{2} + u} + \frac{z^{2}}{c^{2} + u} = 1$ ，试证： \|\| $gradu \parallel^{2} = 2r \cdot gradu$ ，其中 $\mathbf{r} = (x,y,z)$

5.  取x作为y和z的函数，解方程 $\left( \frac{\partial z}{\partial y} \right)^{2}\frac{\partial^{2}z}{\partial x^{2}} - 2\frac{\partial z}{\partial x}\frac{\partial z}{\partial y}\frac{\partial^{2}z}{\partial x\partial y} + \left( \frac{\partial z}{\partial x} \right)^{2}\frac{\partial^{2}z}{\partial y^{2}} = 0$

6.  记曲面 $z = x^{2} + y^{2} - 2x - y$ 在区域 $D:\ x \geq 0,y \geq 0,2x + y \leq 4$ 上的最低点P处的切平面为π，曲线 \${ { x \^ { 2 } } + { y \^ { 2 } } + { z \^ { 2 } } = 6 . \$ 在点 $Q(1,1, - 2)$ 处的切线为l，求点P到直线l在平面π上的投影l′的距离d.

7.  设 $\cdot a^{2} + b^{2} + c^{2} \neq 0$ , 求 $w = (ax + by + cz)e^{- (x^{2} + y^{2} + z^{2})}$ .在整个空间上的最大值与最小值

8.  设 $a > b > 1$ ，求证： $a^{b^{a}} > b^{a^{b}}$

9.  求椭球面 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1$ 与平面 $Ax + By + Cz = 0$ 相交所得椭圆的面积.

10. 在平面上有一 $\bigtriangleup ABC$ ，三边长分别为 $BC = a,CA = b,AB = c$ ，以此三角形为底，h为高，可做无数个三棱锥，试求其中表面积为最小者.

11. 设 $f(x,y,z)$ 在空间区域Ω 上有连续偏导数，Γ： $x = x(t),y = y(t),z = z(t)(\alpha < t < \beta)$ 是Ω 中的一条光滑曲线. 若 $P_{0}$ 是 $f(x,y,z)$ 在Γ上的极值点，求证：

（1） $\frac{\partial f(P_{0})}{\partial\tau} = 0$ ，其中τ 是Γ在 $P_{0}$ 点的单位切向量.

（2）Γ在 $P_{0}$ 点的切线位于等值面 $f(x,y,z) = f(P_{0})$ 在 $P_{0}$ 点的切平面上.

12. 过椭球面 $ax^{2} + by^{2} + cz^{2} = 1$ 外一定点 $(\alpha,\beta,\gamma)$ 作其切平面，再过原点作切平面的垂线，求垂足的轨迹方程.

13. 设 $\bigtriangleup ABC$ 的三个顶点A,B,C分别位于曲线 $L_{1}:f(x,y) = 0\ ,L_{2}:g(x,y) = 0\ ,L_{3}:g(x,y) = 0$ 上，试证：若 $\bigtriangleup ABC$ 的面积达到最大值，则曲线在 $A,B,C$ 处的法线都与三角形的对边垂直

14. 在A,B两种物质的溶液中，我们想提取出物质A，可采取这样的方法：在A,B的溶液中加入第三种物质C，而C 与B不互溶，利用A 在C中的溶解度较大的特点，将A 提取出来. 这种方法就是化工中的萃取过程.

现有稀水溶液的醋酸，利用苯作为溶剂，设苯的总体积为 m，进行 3 次萃取来回收醋酸. 若萃取时苯中的醋酸重量浓度与水溶液中醋酸重量浓度成正比. 问每次应取多少苯量，方使水溶液中取出的醋酸最多？
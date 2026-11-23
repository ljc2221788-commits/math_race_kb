chars=11530 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 高等数学 | part=4/5
再求 $u(x,y)$ 的无条件极值. 将 $u(x,y)$ 对 $x,y$ 求偏导数并令其为零, 得

$$\left\{ \begin{matrix}
u_{x}' = 8x - 4y + 2 = 0, \\
u_{y}' = 8y - 4x - 4 = 0,
\end{matrix} \right.\ $$

解此方程组，得 $x_{0} = 0,y_{0} = \frac{1}{2}$ . 因为

$$A = u_{xx}^{''}(x_{0},y_{0}) = 8,\quad B = u_{xy}^{''}(x_{0},y_{0}) = - 4,\quad C = u_{yy}^{''}(x_{0},y_{0}) = 8,$$

于是，在点 $\left( 0,\frac{1}{2} \right)$ 处，有 $B^{2} - AC = - 48 < 0$ 且 $A > 0$ ，所以函数 $u$ 在点 $\left( 0,\frac{1}{2} \right)$ 处取极小值. 又由于 $\left( 0,\frac{1}{2} \right)$ 是唯一的极小值点，故 $u\left( 0,\frac{1}{2} \right) = 22$ 为最小值，将 $x = 0$ 和 $y = \frac{1}{2}$ 代入 $z = y - x$ 得 $z = \frac{1}{2}$ ，于是所求点为 $\left( 0,\frac{1}{2},\frac{1}{2} \right)$ .

注（1）本题是一个典型的条件极值问题，上述两种方法是使用"升元法"和"降元法"来求极值.

(2) 考虑到问题本身具有的特殊情况, 下面采用更简捷的方法求解. 下面的方法 3 中将用到如下结论: 设 $a > 0,b > 0$ , 则有

$$a^{2} + b^{2} = \frac{1}{2}(a^{2} + b^{2}) + \frac{1}{2}(a^{2} + b^{2}) \geq \frac{1}{2}(a^{2} + b^{2}) + ab = \frac{1}{2}(a + b)^{2}.$$

其中等号当且仅当 $a = b$ 时成立.

方法3 容易求出 $\pi$ 的方程为 $x - y + z = 0$ . 设已知点 $A(2,1,2)$ 和点 $B( - 3,1, - 2)$ 在 $\pi$ 上的投影为 $A_{0}$ 和 $B_{0}$ , 设过点 $A,B$ 垂直于 $\pi$ 的直线为 $l_{A}$ 和 $l_{B}$ , 则

$$l_{A}:x = 2 + t,y = 1 - t,z = 2 + t;\quad l_{B}:x = - 3 + t,y = 1 - t,z = - 2 + t.$$

它们分别与 $\pi$ 的方程联立求解，可得 $A_{0},B_{0}$ 的坐标为 $A_{0}(1,2,1),B_{0}( - 1, - 1,0)$ . 于是

$$\begin{matrix}
 \mid A_{0}B_{0} \mid^{2} = (1 + 1)^{2} + (2 + 1)^{2} + 1^{2} = 14; \\
 \mid AA_{0} \mid^{2} = (2 - 1)^{2} + (1 - \dot{2})^{2} + (2 - 1)^{2} = 3; \\
 \mid BB_{0} \mid^{2} = ( - 3 + 1)^{2} + (1 + 1)^{2} + ( - 2)^{2} = 12.
\end{matrix}$$

设点 $P(x,y,z)$ 为平面内的任意一点，则有

$$\begin{aligned}
u(x,y,z) & = |AP|^{2} + |BP|^{2} = (|AA_{0}|^{2} + |A_{0}P|^{2}) + (|BB_{0}|^{2} + |B_{0}P|^{2}) \\
 & = 3 + |A_{0}P|^{2} + 12 + |B_{0}P|^{2} \geq 15 + \frac{1}{2}(|A_{0}P| + |B_{0}P|)^{2}.
\end{aligned}$$

由于 $A_{0}$ 和 $B_{0}$ 为定点，且 $P$ 与 $A_{0},B_{0}$ 在同一平面 $\pi$ 上，故

$$u(x,y,z) \geq 15 + \frac{1}{2}|A_{0}B_{0}|^{2} = 15 + 7 = 22.$$

当且仅当 $|A_{0}P| = |B_{0}P| = \frac{1}{2}|A_{0}B_{0}|$ ，即P为 $|A_{0}B_{0}|$ 的中点 $\left( 0,\frac{1}{2},\frac{1}{2} \right)$ 时，上式等号成立，所以 $P\left( 0,\frac{1}{2},\frac{1}{2} \right)$ 为所求点，最小值为 $u\left( 0,\frac{1}{2},\frac{1}{2} \right) = 22.$

例1.24 点 $A(3,1, - 1)$ 是闭曲面 $S_{1}:x^{2} + y^{2} + z^{2} - 2x - 6y + 4z = 10$ 内的定点，求以点 $A$ 为球心的球面 $S_{2}$ ，使 $S_{2}$ 被包含在 $S_{1}$ 内的那部分面积 $S$ 为最大.

解 将 $S_{1}:x^{2} + y^{2} + z^{2} - 2x - 6y + 4z = 10$ 变形为

$$(x - 1)^{2} + (y - 3)^{2} + (z + 2)^{2} = 24,$$

则 $S_{1}$ 是球心在 $(1,3, - 2)$ ，半径为 $\sqrt{24}$ 的球面，且点 $A(3,1, - 1)$ 到球心 $(1,3,$ -2)的距离为3.

为了确定 $S_{2}$ , 只需求出 $S_{2}$ 的半径 $r$ , 不妨碍问题的本质, 为方便计, 可考虑" $S_{1}:x^{2} + y^{2} + z^{2} = 24$ , 点 $A$ 为 $(0,0,3)$ "的简单情境, 如图 1.1 所示. 为此设 $S_{2}$ 为

$$x^{2} + y^{2} + (z - 3)^{2} = r^{2}.$$

当 $0 < r \leq \sqrt{24} - 3$ 时，球面 $S_{2}$ 包含在球面 $S_{1}$ 内，则最大面积为 $S = 4\pi r^{2} \leq 4\pi(\sqrt{24} - 3)^{2}$ .

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId26.jpg){width="6.0in" height="5.314878608923885in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId29.jpg){width="6.0in" height="5.219594269466317in"}

图1.1

当 $\sqrt{24} - 3 \leq r \leq \sqrt{24} + 3$ 时，两球面 $S_{1}$ 与 $S_{2}$ 的交线为圆 $C$

$$\left\{ \begin{matrix}
x^{2} + y^{2} + z^{2} = 24, \\
x^{2} + y^{2} + (z - 3)^{2} = r^{2}.
\end{matrix} \right.\ $$

从方程中消去 $x,y$ ，可得

$$z(r) = \frac{1}{6}(33 - r^{2}).$$

所以 $C$ 是平面 $z(r) = \frac{1}{6}(33 - r^{2})$ 上的圆. 于是, $S$ 是一个球半径为 $r$ 的球冠的面积, 该球冠的高为

$$h(r) = r - 3 + z(r) = \frac{1}{6}(15 + 6r - r^{2}).$$

为求 S，将 S 当作"圆 $x^{2} + y^{2} = r^{2}$ 上一段绕 x 轴旋转而成"的面积。圆的方程同时对 x 求导，得

$$2x + 2yy' = 0,\quad\text{即}\quad y' = - \frac{x}{y}.$$

所以

$$S(h) = \int_{r - h}^{r}2\pi y(x)\sqrt{1 + y^{'2}}dx = \int_{r - h}^{r}2\pi y \cdot \frac{r}{y}dx = \int_{r - h}^{r}2\pi rdx = 2\pi rh.$$

从而知球冠的面积为

$$S(r) = 2\pi r \cdot \frac{1}{6}(15 + 6r - r^{2}) = (5r + 2r^{2} - \frac{1}{3}r^{3})\pi.$$

对 $r$ 求导，得

$$S'(r) = (5 + 4r - r^{2})\pi = (5 - r)(1 + r)\pi.$$

解 $S'(r) = 0$ 在区间 $(\sqrt{24} - 3,\sqrt{24} + 3)$ 上唯一驻点 $r = 5$ ，又由于

$$S^{''}(r) = (4 - 2r)\pi,\quad S^{''}(5) = - 6\pi < 0,$$

所以 $S(r)$ 在唯一驻点 $r = 5$ 处取最大值 $S(5) = \frac{100\pi}{3}$ ，从而知所求球面的半径为 $r = 5$ ，所求球面 $S_{2}$ 为 $(x - 3)^{2} + (y - 1)^{2} + (z + 1)^{2} = 25.$

注（1）在不妨碍问题本质的前提下，创设"新的情境"去确定 $S_{2}$ 的半径 $r$ ，从而使问题的计算大为简化，如果按照原始情境直接求 $\mathbf{r}$ ，复杂程度大大增加.

(2) 计算球冠面积 $S(r)$ 时, 将其从解题过程中脱离出来, 单独计算这一中间结果, 同样达到了使运算清晰简明的目的.

例1.25 设椭球面 $\Sigma:x^{2} + 3y^{2} + z^{2} = 1,\pi$ 为 $\Sigma$ 在第一卦限内的切平面. 求：

(1) 使 $\pi$ 与三坐标平面所围成的四面体的体积最小的切点坐标；

(2) 使 $\pi$ 与三坐标平面截出的三角形的面积最小的切点坐标.

解 记 $F(x,y,z) = x^{2} + 3y^{2} + z^{2} - 1$ ，则椭球面 $\Sigma$ 在第一卦限部分点 $P(x,y,z)$ 处的法向量为

$$\mathbf{n} = (F_{x}',F_{y}',F_{z}')_{P} = 2(x,3y,z)_{P},$$

故 $\Sigma$ 在点 $P$ 处的切平面 $\pi$ 为 $x(X - x) + 3y(Y - y) + z(Z - z) = 0$ ，即

$$xX + 3yY + zZ = 1\quad\text{或}\quad\frac{X}{\frac{1}{x}} + \frac{Y}{\frac{1}{3y}} + \frac{Z}{\frac{1}{z}} = 1,$$

故切平面 $\pi$ 与 $x,y,z$ 轴分别交于点 $A\left( \frac{1}{x},0,0 \right),B\left( 0,\frac{1}{3y},0 \right)$ 和 $C\left( 0,0,\frac{1}{z} \right)$ .

(1) $\pi$ 与三坐标平面所围成的四面体的体积为 $V_{O - ABC} = \frac{1}{6} \cdot \frac{1}{x} \cdot \frac{1}{3y} \cdot \frac{1}{z} = \frac{1}{18xyz}$ . 由于点 $P$ 在 $\Sigma$ 上, 即满足约束条件 $x^{2} + 3y^{2} + z^{2} = 1$ , 故

$$xyz = \frac{1}{\sqrt{3}}\sqrt{x^{2} \cdot 3y^{2} \cdot z^{2}} \leq \frac{1}{\sqrt{3}}\sqrt{\left( \frac{x^{2} + 3y^{2} + z^{2}}{3} \right)^{3}} = \frac{1}{9},$$

其中，等号当且仅当 $x^{2} = 3y^{2} = z^{2}$ 即 $x = z = \frac{\sqrt{3}}{3},y = \frac{1}{3}$ 时成立，此时 $xyz$ 取最大值 $\frac{1}{9}$ ，从而 $V_{O - ABC}$ 取最小值 $\frac{1}{2}$ ，故所求点为 $\left( \frac{\sqrt{3}}{3},\frac{1}{3},\frac{\sqrt{3}}{3} \right)$ .

(2) 为求出 $\bigtriangleup ABC$ 的面积 $S_{\bigtriangleup ABC}$ 的表达式, 先求出

$$\overrightarrow{AB} \times \overrightarrow{AC} = \left\lbrack - \frac{1}{x},\frac{1}{3y},0 \right\rbrack \times \left\lbrack - \frac{1}{x},0,\frac{1}{z} \right\rbrack = \left\lbrack \frac{1}{3yz},\frac{1}{zx},\frac{1}{3xy} \right\rbrack,$$

于是 $S_{\bigtriangleup ABC} = \frac{1}{2}|\overrightarrow{AB} \times \overrightarrow{AC}| = \frac{1}{2}\sqrt{\frac{1}{9y^{2}z^{2}} + \frac{1}{z^{2}x^{2}} + \frac{1}{9x^{2}y^{2}}}.$

记 $f(x,y,z) = 9 \times (2S_{\bigtriangleup ABC})^{2} = \frac{1}{y^{2}z^{2}} + \frac{9}{z^{2}x^{2}} + \frac{1}{x^{2}y^{2}}$ . 因为 $S_{\bigtriangleup ABC} > 0$ ，则 $S_{\bigtriangleup ABC}$ 与 $f(x,y,z)$ 同时取最小值. 为求 $f(x,y,z)$ 在条件 $x^{2} + 3y^{2} + z^{2} = 1$ 下的最小值，作拉格朗日函数如下

$$F(x,y,z) = \frac{1}{y^{2}z^{2}} + \frac{9}{z^{2}x^{2}} + \frac{1}{x^{2}y^{2}} + \lambda(x^{2} + 3y^{2} + z^{2} - 1),$$

其中， $\lambda$ 为某一常数. 令

$$\left\{ \begin{matrix}
F_{x}' = - \frac{2}{x^{3}}\left( \frac{1}{y^{2}} + \frac{9}{z^{2}} \right) + 2x\lambda = 0, \\
F_{y}' = - \frac{2}{y^{3}}\left( \frac{1}{z^{2}} + \frac{1}{x^{2}} \right) + 6y\lambda = 0, \\
F_{z}' = - \frac{2}{z^{3}}\left( \frac{9}{x^{2}} + \frac{1}{y^{2}} \right) + 2z\lambda = 0, \\
F_{\lambda}' = x^{2} + 3y^{2} + z^{2} = 1.
\end{matrix} \right.\ $$

上述方程组中，第一式 $\times \left( - \frac{x}{2} \right)$ 、第二式 $\times \left( - \frac{y}{2} \right)$ 、第三式 $\times \left( - \frac{z}{2} \right)$ ，整理得

$$\frac{1}{x^{2}y^{2}} + \frac{9}{x^{2}z^{2}} = \lambda x^{2},\quad\frac{1}{y^{2}z^{2}} + \frac{1}{x^{2}y^{2}} = 3\lambda y^{2},\quad\frac{9}{z^{2}x^{2}} + \frac{1}{y^{2}z^{2}} = \lambda z^{2},$$

将它们相加并化简得 $\frac{1}{x^{2}y^{2}} + \frac{1}{y^{2}z^{2}} + \frac{9}{x^{2}z^{2}} = \frac{\lambda}{2}$ 再将此式与前三式相减可推得

$$\frac{2}{\lambda} = y^{2}z^{2}(1 - 2x^{2}) = \frac{1}{9}z^{2}x^{2}(1 - 6y^{2}) = x^{2}y^{2}(1 - 2z^{2}),$$

整理得 $y^{2} = \frac{z^{2}}{9 - 12z^{2}},z^{2} = x^{2}$ . 代入约束条件方程得

$$8x^{4} - 11x^{2} + 3 = 0.$$

解之得, $x^{2} = 1,x^{2} = \frac{3}{8}$ . 因为 $x^{2} = 1$ 时 $y^{2} < 0$ , 舍去, 于是, 由 x\>0 知 $x = \sqrt{\frac{3}{8}} = \frac{\sqrt{6}}{4}$ , 从而有

$$z = x = \frac{\sqrt{6}}{4},\quad y = \sqrt{\frac{1 - x^{2} - z^{2}}{3}} = \frac{\sqrt{3}}{6}.$$

于是 $f(x,y,z)$ 在第一卦限内的唯一驻点为 $P\left( \frac{\sqrt{6}}{4},\frac{\sqrt{3}}{6},\frac{\sqrt{6}}{4} \right)$ ，因为题设中具有最小面积的三角形 $S_{\bigtriangleup ABC}$ 是实际存在的，从而 $f(x,y,z)$ 存在最小值。所以， $S_{\bigtriangleup ABC}$ 与 $f(x,y,z)$ 的最小值在唯一可能极值点 $P\left( \frac{\sqrt{6}}{4},\frac{\sqrt{3}}{6},\frac{\sqrt{6}}{4} \right)$ 处取得，也即 $P\left( \frac{\sqrt{6}}{4},\frac{\sqrt{3}}{6},\frac{\sqrt{6}}{4} \right)$ 为所求。

注（1）在第(2)问中求目标函数 $S_{\bigtriangleup ABC}$ 或 $f(x,y,z)$ 有多种方法，譬如，视 $\bigtriangleup ABC$ 为四面体 $O - ABC$ 的底面，则顶点 $O$ 到底面的高 $h$ 即原点 $(0,0,0)$ 到切平面 $\pi$ 的距离为

$$h = \frac{| - 1|}{\sqrt{x^{2} + (3y)^{2} + z^{2}}} = \frac{1}{\sqrt{x^{2} + 9y^{2} + z^{2}}},$$

故由 $\frac{1}{3}S_{\bigtriangleup ABC} \cdot h = V_{O - ABC} = \frac{1}{18xyz}$ , 有

$$S_{\bigtriangleup ABC} = \frac{3V_{O - ABC}}{h} = \frac{\sqrt{x^{2} + 9y^{2} + z^{2}}}{6xyz}.$$

可以用减元法的思想求 $f(x,y,z) = (6S_{\bigtriangleup ABC})^{2} = \frac{x^{2} + 9y^{2} + z^{2}}{x^{2}y^{2}z^{2}}$ 的最小值.由 $x$ 与 $z$ 的对称性知，将条件 $x^{2} + 3y^{2} + z^{2} = 1$ 代入函数 $f(x,y,z)$ 中，消去 $y$

是合理的,于是

$$f(x,z) = \frac{x^{2} + 3(1 - x^{2} - z^{2}) + z^{2}}{x^{2}z^{2} \cdot \frac{1}{3}\lbrack 1 - (x^{2} + z^{2})\rbrack} = \frac{9 - 6(x^{2} + z^{2})}{x^{2}z^{2}\lbrack 1 - (x^{2} + z^{2})\rbrack}.$$

令 $f_{x}'(x,z) = 0$ ，化简整理得

$$2x^{4} + 2z^{4} + 4x^{2}z^{2} - 6x^{2} - 5z^{2} + 3 = 0,$$

因为 $f(x,z)$ 是对称函数，故 $f_{z}'(x,z) = 0$ 的结果中只需将上式中的 $x$ 与 $z$ 互换即得

$$2x^{4} + 2z^{4} + 4x^{2}z^{2} - 5x^{2} - 6z^{2} + 3 = 0,$$

两式相减得 $x^{2} = z^{2}$ . 注意到 $x > 0,z > 0$ , 故 $x = z$ , 且 $8x^{4} - 11x^{2} + 3 = 0$ .

(2) 从椭球面 $\Sigma$ 的方程知, 互换其中的 $x$ 与 $z$ , 方程不变, 可见 $\Sigma$ 关于平面 $x = z$ 对称, 由此猜想: 使 $S_{\bigtriangleup ABC}$ 取得最小值的点可能在曲线

$$\left\{ \begin{matrix}
x^{2} + 3y^{2} + z^{2} = 1, \\
x = z
\end{matrix} \right.\ $$

上(前面的推导正好说明了该猜想的正确性). 利用这一点, 约束条件可化为

$$x^{2} + 3y^{2} + x^{2} = 1\quad\text{或}\quad y^{2} = \frac{1 - 2x^{2}}{3},$$

代入 $f(x,y,z)$ ，可将目标函数化为

$$f(x,y,z) = \frac{x^{2} + 9y^{2} + z^{2}}{x^{2}y^{2}z^{2}} = \frac{2x^{2} + 3(1 - 2x^{2})}{x^{4} \cdot \frac{1}{3}(1 - 2x^{2})} = \frac{9 - 12x^{2}}{x^{4} - 2x^{6}}.$$

进而问题化为一元函数的极值问题.

例1.26 设函数 $f(u)$ 可导且 $f'(u) \neq 0$ ，证明：旋转曲面 $z = f(\sqrt{x^{2} + y^{2}})$ 的法线与转轴相交。

证 方法1 设 $u = \sqrt{x^{2} + y^{2}}$ ，则 $z = f(u)$ . 因为

$$\frac{\partial z}{\partial x} = f'(u)\frac{x}{u},\quad\frac{\partial z}{\partial y} = f'(u)\frac{y}{u},$$

所以旋转面上 $P(x,y,z)$ 点处的法线 $\mathbf{l}$ 的方程为

$$\frac{X - x}{\frac{x}{u}f'(u)} = \frac{Y - y}{\frac{y}{u}f'(u)} = \frac{Z - z}{- 1}.$$

易见旋转面的转轴为 $z$ 轴，其方程为 $\left\{ \begin{matrix}
X = 0, \\
Y = 0.
\end{matrix} \right.\$ 解它们联立的方程组得 $l$ 与 $z$ 轴相交且交点为 $\left\{ 0,0,z + \frac{\sqrt{x^{2} + y^{2}}}{f'(\sqrt{x^{2} + y^{2}})} \right\}$ .

方法2 设 $u = \sqrt{x^{2} + y^{2}},z = f(u)$ ，于是旋转面在点 $P(x,y,z)$ 处的法线 $l$ 的方向向量可取为

$$\mathbf{s} = \left\lbrack xf'(u),yf'(u), - u \right\rbrack,$$

而旋转面转轴为 $z$ 轴，其方向向量为 $\mathbf{k} = (0,0,1)$ ，又 $z$ 轴上点 $O(0,0,0)$ 到 $l$ 上点 $P(x,y,z)$ 的向量为 $\overrightarrow{OP} = (x,y,z)$ . 由于三向量 $\mathbf{k},\mathbf{s},\overrightarrow{OP}$ 的混合积

$$\lbrack\mathbf{ks}\overrightarrow{OP}\rbrack = \left| \begin{matrix}
0 & 0 & 1 \\
xf'(u) & yf'(u) & - u \\
x & y & z
\end{matrix} \right| = 0,$$

所以法线 $l$ 与 $z$ 轴共面. 若 $P$ 为 $(0,0,f(0))$ , 则 $P$ 点已在 $z$ 轴上. 否则, $P(x,y,z) \neq (0,0,f(0))$ , 因为 $f'(u) \neq 0$ , 故必有 $\mathbf{k}$ 与 $\mathbf{s}$ 不平行. 于是, $l$ 与 $z$ 轴共面又不平行, 则 $l$ 与 $z$ 轴必为相交.

例1.27 试证函数 $f(x,y) = (x - y)^{2} + \left( \sqrt{2 - x^{2}} - \frac{9}{y} \right)^{2}$ 在区域

$$D = \{(x,y) \in \mathbb{R}^{2} \mid 0 < x < \sqrt{2},y > 0\}$$

中的最小值为8.

证 方法1 先求函数的驻点. 令

$$\frac{\partial f}{\partial x} = 2(x - y) - 2\left( \sqrt{2 - x^{2}} - \frac{9}{y} \right) \cdot \frac{x}{\sqrt{2 - x^{2}}} = 0,$$

$$\frac{\partial f}{\partial y} = - 2(x - y) + 2\left( \sqrt{2 - x^{2}} - \frac{9}{y} \right) \cdot \frac{9}{y^{2}} = 0.$$

将 $x - y,\sqrt{2 - x^{2}} - \frac{9}{y}$ 看成两个未知量，则上述两式构成一个二元一次齐次方程组，显然，该方程组的系数行列式
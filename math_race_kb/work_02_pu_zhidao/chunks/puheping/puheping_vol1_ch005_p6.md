chars=11495 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第4章 多元函数微分学 | part=6/7
$$\frac{\partial S}{\partial y} = \frac{R^{2}}{2\cos^{2}\frac{y}{2}} - \frac{R^{2}}{2\cos^{2}\frac{x + y}{2}} = 0.$$

求得唯一驻点 $x_{0} = \frac{2\pi}{3},\ y_{0} = \frac{2\pi}{3}$

由于圆外切三角形面积一定有最小值，而驻点又唯一，所以

$$\min_{(x,y) \in D}S(x,y) = S(x_{0},y_{0}) = 3\sqrt{3}R^{2} > \frac{3}{2}\pi R^{2}.$$

这表明面积等于圆面积 $\frac{3}{2}$ 倍的外切三角形不存在.

下面回答第二个问题：

取定圆周上两点A，B，使劣弧 $\widehat{AB}$ 对应的圆心角为 $\frac{2\pi}{3}$ ，在优弧 $\widehat{AB}$ 上取点P，设劣弧 $\widehat{AP}$ 对应的圆心角为x， $0 < x < \pi$ ，则以A, ,B P为切点的外切三角形面积为

$$f(x) = S\left( x,\frac{2\pi}{3} \right) = R^{2}\left\lbrack \tan\frac{\pi}{3} + \tan\frac{x}{2} - \tan\left( \frac{\pi}{3} + \frac{x}{2} \right) \right\rbrack$$

$$f\left( \frac{2\pi}{3} \right) = 3\sqrt{3}R^{2} < 2\pi R^{2}$$

当 $x \rightarrow \pi$ - 时， $f(x) + \infty$ ，故存在 $x_{1} \in \left( \frac{2\pi}{3},\pi \right)$ ，使 $f(x_{1}) > 2\pi R^{2}$

由f( )x 是x的连续函数，根据介值定理，故存在 $\xi \in \left( \frac{2\pi}{3},x_{1} \right)$ ，使 $f(\xi) = 2\pi R^{2}$ ，即存在面积等于圆面积2倍的外切三角形.

例 8 求证： $f(x,y) = Ax^{2} + 2Bxy + Cy^{2}$ 在约束条件 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ 下有最大值和最小值，且它们是方程 $k^{2} - (Aa^{2} + Cb^{2})k + (AC - B^{2})a^{2}b^{2} = 0$ 的根.

分析 最值的存在性可由闭区域上连续函数的性质得到. 其后半问可利用条件极值的Lagrange乘数法得到.

证明 因为 $f(x,y)$ 在全平面连续, $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ 为有界闭集，故 $f(x,y)$ 在此约束条件下必有最大和最小值.

设 $(x_{1},y_{1}),(x_{2},y_{2})$ 分别为最大值点和最小值点，作Lagrange函数

$$L(x,y,\lambda) = Ax^{2} + 2Bxy + Cy^{2} + \lambda\left( 1 - \frac{x^{2}}{a^{2}} - \frac{y^{2}}{b^{2}} \right),$$

则 $(x_{1},y_{1}),(x_{2},y_{2})$ 应满足方程组

$$\left\{ \begin{matrix}
\frac{\partial L}{\partial x} = 2\left\lbrack \left( A - \frac{\lambda}{a^{2}} \right)x + By \right\rbrack = 0 \\
\frac{\partial L}{\partial y} = 2\left\lbrack Bx + \left( C - \frac{\lambda}{b^{2}} \right)y \right\rbrack = 0 \\
\frac{\partial L}{\partial\lambda} = 1 - \frac{x^{2}}{a^{2}} - \frac{y^{2}}{b^{2}} = 0
\end{matrix} \right.\ $$

记相应乘子为 $\lambda_{1},\lambda_{2}$ 则 , $(x_{1},y_{1},\lambda_{1}$ 满足 )

$$\left( A - \frac{\lambda_{1}}{a^{2}} \right)x_{1} + By_{1} = 0,\quad Bx_{1} + \left( C - \frac{\lambda_{1}}{b^{2}} \right)y_{1} = 0$$

解得 $\cdot \lambda_{1} = Ax_{1}^{2} + 2Bx_{1}y_{1} + Cy_{1}^{2}$ , 同理 $\lambda_{2} = Ax_{2}^{2} + 2Bx_{2}y_{2} + Cy_{2}^{2}$ . 即 $\lambda_{1},\lambda_{2}$ 是 f( , )x y 在椭圆 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ 上的最大值和最小值.

又方程组①有非零解，系数行列式为0，有

$$\left( A - \frac{\lambda}{a^{2}} \right)\left( C - \frac{\lambda}{b^{2}} \right) - B^{2} = 0,\text{即}\lambda^{2} - (Aa^{2} + Cb^{2})\lambda + (AC - B^{2})a^{2}b^{2} = 0.$$

所以， $\lambda_{1},\lambda_{2}$ 是上述方程（即题目所给方程）的根.

例9 在椭圆 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ 上引一条距原点最远的法线.

分析 这是条件极值问题，目标函数是原点到椭圆法线的距离，所以需先求法线的方程

解 方程 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ 两边对x求导得

$$\frac{2x}{a^{2}} + \frac{2yy'}{b^{2}} = 0,\quad y' = - \frac{b^{2}x}{a^{2}y}$$

过点( , )x y 的法线方程为

$$Y - y = \frac{a^{2}y}{b^{2}x}(X - x)$$

原点到该直线的距离的平方为

$$d^{2} = \frac{\left( - \frac{a^{2}y}{b^{2}} + y \right)^{2}}{\left( \frac{a^{2}y}{b^{2}x} \right)^{2} + 1} = \frac{(a^{2} - b^{2})x^{2}y^{2}}{a^{4}y^{2} + b^{4}x^{2}} = \frac{(a^{2} - b^{2})\frac{x^{2}}{a^{2}}\frac{y^{2}}{b^{2}}}{b^{2}\frac{x^{2}}{a^{2}} + a^{2}\frac{y^{2}}{b^{2}}}$$

令 $u = \frac{x^{2}}{a^{2}},\nu = \frac{y^{2}}{b^{2}},f(u,\nu) = \frac{u\nu}{b^{2}u + a^{2}\nu}$ ，下面求 $f(u,\nu)$ 在条件 $u + \nu = 1(u \geq 0,\nu \geq 0)$ 下的最大值点. 令

$$\begin{matrix}
L(u,v,\lambda) = \frac{uv}{b^{2}u + a^{2}v} + \lambda(u + v - 1) \\
\left\{ \begin{matrix}
L_{u} = \frac{a^{2}v^{2}}{(b^{2}u + a^{2}v)^{2}} + \lambda = 0 \\
L_{v} = \frac{b^{2}u^{2}}{(b^{2}u + a^{2}v)^{2}} + \lambda = 0 \\
L_{\lambda} = u + v - 1 = 0
\end{matrix} \right.\ 
\end{matrix}$$

解得 $u = \frac{a}{a + b},\nu = \frac{b}{a + b}$ ，由实际问题， $d^{2}$ 确有最大值，故f确有最大值. 因此当 $u = \frac{a}{a + b},\nu = \frac{b}{a + b}$ 时，即 $x = \sqrt{\frac{a^{3}}{a + b}},y = \sqrt{\frac{b^{3}}{a + b}}$ 时 $d^{2}$ 取得最大值. 利用对称性，距原点最远的法线有四条，其方程分别为

$$Y - \sqrt{\frac{b^{3}}{a + b}} = \pm \sqrt{\frac{a}{b}}\left( X \mp \sqrt{\frac{a^{3}}{a + b}} \right),\quad Y + \sqrt{\frac{b^{3}}{a + b}} = \pm \sqrt{\frac{a}{b}}\left( X \pm \sqrt{\frac{a^{3}}{a + b}} \right).$$

评注 当目标函数的表达式较复杂时，其 L 函数的驻点就难以计算. 如果做适当的变量代换化简L函数，就可使计算更为简便.

例10 设椭球面 $\sum:\ x^{2} + 3y^{2} + z^{2} = 1$ ，π为 $\Sigma$ 在第一卦限内的切平面，求：

（1）使 $\pi$ 与三个坐标平面所围成的四面体的体积最小的切点坐标；

（2）使π 与三个坐标平面截出的三角形的面积最小的切点坐标.

分析 这是条件极值问题. 问题（1）的目标函数是平面 π 与三个坐标平面所围成的四面体的体积；问题（2）的目标函数是平面π 与三个坐标平面截出的三角形的面积. 约束条件为 $x^{2} + 3y^{2} + z^{2} = 1$

解 记 $F(x,y,z) = x^{2} + 3y^{2} + z^{2} - 1$ ，则椭球面 $\Sigma$ 在第一卦限内的点 $P(x,y,z)$ 处的法向量为

$$\mathbf{n} = \left( F_{x},F_{y},F_{z} \right) = 2(x,3y,z)$$

$\Sigma$ 在点P处的切平面π 为

即

$$\begin{matrix}
x(X - x) + 3y(Y - y) + z(Z - x) = 0 \\
xX + 3yY + zZ = 1,
\end{matrix}$$

切平面π 与三坐标轴的交点分别为 $A\left( \frac{1}{x},0,0 \right),B\left( 0,\frac{1}{3y},0 \right),C\left( 0,0,\frac{1}{z} \right)$

（1） $\pi$ 与三个坐标平面所围成的四面体的体积为

$$V = \frac{1}{6} \cdot \frac{1}{x} \cdot \frac{1}{3y} \cdot \frac{1}{z}$$

由于点P在 $\Sigma$ 上，即满足约束条件 $x^{2} + 3y^{2} + z^{2} = 1$ ，故

$$xyz = \frac{1}{\sqrt{3}}\sqrt{x^{2} \cdot 3y^{2} \cdot z^{2}} \leq \frac{1}{\sqrt{3}}\sqrt{\left( \frac{x^{2} + 3y^{2} + z^{2}}{3} \right)^{3}} = \frac{1}{9}$$

其中等号当且仅当 $\ x^{2} = 3y^{2} = z^{2}$ ，即 $x = z = \frac{\sqrt{3}}{3},y = \frac{1}{3}$ 时成立，此时 xyz取最大值 $\frac{1}{9}$ ，从而 V 取最小值 $\frac{1}{2}$ ，故所求的点为 $\left( \frac{\sqrt{3}}{3},\frac{1}{3},\frac{\sqrt{3}}{3} \right)$

（2）三角形ABC的面积为

$$\begin{matrix}
S = \frac{1}{2}\left. \parallel\overrightarrow{AB} \times \overrightarrow{AC} \right.\parallel = \frac{1}{2}\left. \parallel\left( - \frac{1}{x},\frac{1}{3y},0 \right) \times \left( - \frac{1}{x},0,\frac{1}{z} \right) \right.\parallel \\
 = \frac{1}{2}\left. \parallel\left( \frac{1}{3yz},\frac{1}{zx},\frac{1}{3xy} \right) \right.\parallel = \frac{1}{2}\sqrt{\frac{1}{9y^{2}z^{2}} + \frac{1}{z^{2}x^{2}} + \frac{1}{9x^{2}y^{2}}}
\end{matrix}$$

记 $f(x,y,z) = \frac{1}{9y^{2}z^{2}} + \frac{1}{z^{2}x^{2}} + \frac{1}{9x^{2}y^{2}}$ ，则 S 与 f 同时取最小值，作Lagrange函数

解方程组

$$\begin{matrix}
L(x,y,z,\lambda) = \frac{1}{9y^{2}z^{2}} + \frac{1}{z^{2}x^{2}} + \frac{1}{9x^{2}y^{2}} + \lambda\left( x^{2} + 3y^{2} + z^{2} - 1 \right) \\
\left\{ \begin{matrix}
L_{x} = - \frac{2}{9x^{3}}\left( \frac{9}{z^{2}} + \frac{1}{y^{2}} \right) + 2x\lambda = 0 \\
L_{y} = - \frac{2}{9y^{3}}\left( \frac{1}{z^{2}} + \frac{1}{x^{2}} \right) + 6y\lambda = 0 \\
L_{z} = - \frac{2}{9z^{3}}\left( \frac{9}{x^{2}} + \frac{1}{y^{2}} \right) + 2z\lambda = 0 \\
L_{\lambda} = x^{2} + 3y^{2} + z^{2} - 1 = 0
\end{matrix} \right.\ 
\end{matrix}$$

由于函数 $L(x,y,z,\lambda)$ 关于 $\cdot x^{2},z^{2}$ 对称，且 $(x,y,z)$ 在第一卦限内，故上面方程组的解应满足 $x = z$ ，解出

$$x = z = \frac{\sqrt{6}}{4},y = \frac{\sqrt{3}}{6}$$

由于题设中具有最小面积的三角形是实际存在的，并且所求的驻点唯一，故点 $P\left( \frac{\sqrt{6}}{4},\frac{\sqrt{3}}{6},\frac{\sqrt{6}}{4} \right)$ 即为所求.

评注 （1）解方程组求驻点时，要尽量利用 L 函数中自变量的对称性，使计算简便. 若该题中没有 $x,y,z > 0$ 的限制，其对称性表现为 $\mathbf{x}_{\cdot}\  \pm \mathbf{z}$ 对称，则有 $x = \pm z$

（2）该题在求函数 $f(x,y,z) = \frac{1}{9y^{2}z^{2}} + \frac{1}{z^{2}x^{2}} + \frac{1}{9x^{2}y^{2}}$ 的条件极值时，也可用降元法：

$1^{0}$ 将条件 $x^{2} + 3y^{2} + z^{2} = 1$ ，代入函数 $f(x,y,z)$ y 消去 有

$$f(x,z) = \frac{1}{3\left( 1 - x^{2} - z^{2} \right)z^{2}} + \frac{1}{z^{2}x^{2}} + \frac{1}{3x^{2}\left( 1 - x^{2} - z^{2} \right)} = \frac{3 - 2\left( x^{2} + z^{2} \right)}{3x^{2}z^{2}\left( 1 - x^{2} - z^{2} \right)}$$

令 $f_{x}(x,z) = 0$ ，化简整理得

$$2x^{4} + 2z^{4} + 4x^{2}z^{2} - 6x^{2} - 5z^{2} + 3 = 0$$

由 $f(x,z)$ 的对称性，将上式中的 $x,z\ \underline{\mathcal{F}}$ 换可得 $f_{\nu}(x,z) = 0$ 的简化方程为

$$2z^{4} + 2x^{4} + 4x^{2}z^{2} - 6z^{2} - 5x^{2} + 3 = 0$$

两式相减得 $x^{2} = z^{2}$ .注意到 $x > 0,z > 0.$ ,故 $x = z$ ，且 $8x^{2} - 11x^{2} + 3 = 0$ ，解该方程可求得驻点.

$2^{0}$ 由 $f(x,z) = \frac{3 - 2(x^{2} + z^{2})}{3x^{2}z^{2}(1 - x^{2} - z^{2})}$ 关于 $x,z$ 的对称，将 $x = z$ 代入，可将目标函数化为 $f(x,z) =$ $\frac{3 - 4x^{2}}{3x^{4}(1 - 2x^{2})}$ ，最后归结为一元函数的极值问题

例 11 设有一小山，取它的底面所在的平面为 $xOy$ 坐标面，其底部所占的区域为$D = \{(x,y)\}|x^{2} + y^{2} - xy \leq 75|$ ，小山的高度函数为 $h(x,y) = 75 - x^{2} - y^{2} + xy$ . 现欲利用此小山开展攀岩活动，为此需要在山脚寻找一上山坡度最大的点作为攀登的起点. 试确定攀登起点的位置.

分析 上山坡度最大的点即为高度函数 $h(x,y)$ 增长最快的点，也就是 $h(x,y)$ 的方向导数取最大值的点. 由于 $\left. \parallel gradh(x,y) \right.\parallel$ 是 $h(x,y)$ 在点 $(x,y)$ 处的最大方向导数，所以问题即求 $\left. \parallel gradh(x,y) \right.\parallel$ 在条件 $x^{2} + y^{2}$ - xy$= 75$ 下的极大值点.

解 因为grad $h(x,y) = (y - 2x)\mathbf{i} + (x - 2y)\mathbf{j}$ ，则 $h(x,y)$ 在点(x,y)处的最大方向导数为

$$\left| \text{ grad }h(x,y) \right| = \sqrt{5x^{2} + 5y^{2} + 8xy}$$

令 $f = 5x^{2} + 5y^{2} + 8xy$ ， 下面求 在条件f $x^{2} + y^{2} - xy = 75$ 下的极值.

作 Lagrange 函数

$$L = 5x^{2} + 5y^{2} + 8xy + \lambda(75 - x^{2} - y^{2} + xy)$$

解方程组

$$\left\{ \begin{matrix}
L_{x} = 10x - 8y + \lambda(y - 2x) = 0 \\
L_{y} = 10y - 8x + \lambda(x - 2y) = 0 \\
L_{\lambda} = 75 - x^{2} - y^{2} + xy = 0
\end{matrix} \right.\ $$

利用函数 $L(x,y,z)$ x y,关于 ± 的对称性，解得 $x = y = \pm 5\sqrt{3},x = - y = \pm 5$ . 得到四个可能的极值点：

$$M_{1}(5\sqrt{3},5\sqrt{3}),M_{2}( - 5\sqrt{3}, - 5\sqrt{3}),M_{3}(5, - 5),M_{4}( - 5,5)$$

由于 $f(M_{1}) = f(M_{2}) = 150,\quad f(M_{3}) = f(M_{4}) = 450$ ，所以 $M_{3}$ 或 $M_{4}$ 可作为攀登的起点.

例12 证明：对任何正实数 $^{a,b,c}$ ，恒有不等式 $abc^{3} \leq 27\left( \frac{a + b + c}{5} \right)^{5}$

分析 只需证明目标函数 $f(x,y,z) = xyz^{3}\ (x,y,z > 0)$ 在条件 $x + y + z = r$ 下的最大值为 $27\left( \frac{r}{5} \right)^{5}$

解 设目标函数为

$$f(x,y,z) = xyz^{3}(x,y,z > 0)$$

约束条件为 $x + y + z = r$

作 Lagrange 函数

$$L(x,y,z,\lambda) = xyz^{3} + \lambda(x + y + z - r),$$

$$\left\{ L_{x} = yz^{3} + \lambda = 0 \right.\ $$

令

$$L_{y} = xz^{3} + \lambda = 0$$

$$L_{z} = 3xyz^{2} + \lambda = 0$$

$$L_{\lambda} = x + y + z - r = 0$$

由前 3 式得 $x = y = \frac{z}{3}$ ，代入第④式得驻点 $x = y = \frac{r}{5},z = \frac{3r}{5}$ ，因 $f(x,y,z) = xyz^{3}$ 在有界闭集$x + y + z = r\ (x \geq 0,y \geq 0,z \geq 0)$ 上必有最大值，且最大值必在 $x > 0,y > 0,z >$ 0取得，而 $\left( \frac{r}{5},\frac{r}{5},\frac{3r}{5} \right)$ 为唯一驻点，故最大值为

$$f\left( \frac{r}{5},\frac{r}{5},\frac{3r}{5} \right) = 27\left( \frac{r}{5} \right)^{5}$$

所以

$$xyz^{3} \leq 27\left( \frac{r}{5} \right)^{5} = 27\left( \frac{x + y + z}{5} \right)^{5}$$

即对任何正实数 $^{a,b,c}$ ，恒有

$$abc^{3} \leq 27\left( \frac{a + b + c}{5} \right)^{5}$$

评注 （1）该题若用降元法求解也可取目标函数为 $f = \ln x + \ln y + 3\ln z$

（2）由目标函数与约束条件在形式上的对偶性，还可将题解中的条件极大值问题改为下述条件极小值问题：求目标函数 $f(x,y,z) = x + y + z\ (x,y,z > 0)$ 在条件 $xyz^{3} = r$ 下的最小值. 只是计算上略困难一点.

## 2.几何应用

几何应用涉及较多的是曲线的切线与曲面的切平面. 读者要熟悉曲线的切线与曲面的切平面方程的计算及向量代数的基本知识；了解一些常见曲面的几何特征与代数特征. 几何问题还常与极值问题相交互，极端现象常有它的几何特征.

例13 设曲面为 $\mathbf{e}^{2x + y - z} = f(x - 2y + z)$ , f 可微，求证：该曲面上任一点处的切平面都平行于某一过原点的直线（要求写出直线的方程）.

分析 只需证明曲面上任一点处的法向量都与一固定方向（直线的方向向量）垂直.

证明 令 $F(x,y,z) = e^{2x + y - z} - f(x - 2y + z)$ , 则

$$F_{x} = 2e^{2x + y - z} - f'(x - 2y + z),F_{y} = e^{2x + y - z} + 2f'(x - 2y + z),F_{z}(x,y,z) = - e^{2x + y - z} - f'(x - 2y + z)$$

曲面上点 $(x,y,z)$ 处的法向量为

$$\mathbf{n} = \left( F_{x},F_{y},F_{z} \right) = \left( 2e^{2x + y - z} - f'(x - 2y + z),e^{2x + y - z} + 2f'(x - 2y + z), - e^{2x + y - z} - f'(x - 2y + z) \right)$$

取直线的方向向量为 $\mathbf{s} = (1,3,5)$ ，由于

$$\mathbf{s} \cdot \mathbf{n} = 2e^{2x + y - z} - f'(x - 2y + z) + 3e^{2x + y - z} + 6f'(x - 2y + z) - 5e^{2x + y - z} - 5f'(x - 2y + z) = 0,$$

所以曲面上任一点处的切平面都平行于过原点的直线 $l:\ \frac{x}{1} = \frac{y}{3} = \frac{z}{5}.$

评注 易验证，方程 $e^{2x + y - z} = f(x - 2y + z)$ 所确定曲面S是一柱面：

设 $(x_{0},y_{0},z_{0})$ 是曲面 S 上的任一点，过该点作直线 $l:\left\{ \begin{matrix}
x = x_{0} + t \\
y = y_{0} + 3t \\
z = z_{0} + 5t
\end{matrix} \right.\$ ，将l的方程代入曲面方程成为

一般而言，由方程 $F(a_{1}x + b_{1}y + c_{1}z,a_{2}x + b_{2}y + c_{2}z) = 0$ 所确定的曲面S都是柱面. 其原因如下：设 $P_{0}(x_{0},y_{0},z_{0})$ 是曲面S上的任一点，记

$$\mathbf{n}_{i} = (a_{i},b_{i},c_{i})(i = 1,2)$$
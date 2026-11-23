chars=11687 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第4章 多元函数微分学 | part=2/7
\$\[ \\overline { { { \\cal M } \_ { 0 } { \\cal M } } } , s \_ { 1 } , s \] = 0\$ ，即 $\left| \begin{matrix}
1 & - 1 & 5 \\
1 & - 1 & 1 \\
l & m & n
\end{matrix} \right| = 0$

由此得到

$$l + m = 0$$

此外，由于 与平面L $\pi_{1}$ 的夹角为 $\alpha_{0} = \pi$ ，即 与平面L ${\dot{\pi}}_{1}$ 平行，所以

$$\mathbf{s} \cdot \mathbf{n} = 3l - 2m + n = 0$$

由①，②式解得 $l = - \frac{1}{5}n,m = \frac{1}{5}n$ ，所以 的方向向量可取为 L s = -( 1,1,5)，L方程为

$$\frac{x - 2}{- 1} = \frac{y + 1}{1} = \frac{z - 3}{5}.$$

方法2 只需求得直线L与已知直线 $L_{1}$ 的交点.

过点M(2, 1,3)- 作与已知平面 $\pi_{1}$ 平行的平面π： $3(x - 2) - 2(y + 1) + (z - 3) = 0$ ，求得平面π与直线 $L_{1}$ 的交点为 $N\left( \frac{8}{3}, - \frac{5}{3}, - \frac{1}{3} \right)$

由于L 过点M(2, 1,3)- 且与平面 $\pi_{1}$ 平行，所以点N也是L与 $L_{1}$ 的交点，由此可写出L的方程.

方法3 直线 $L_{1}$ 的参数形式为 $\left\{ \begin{matrix}
x = 1 + t \\
y = - t \\
z = - 2 + t
\end{matrix} \right.\$ ，设L与 $L_{1}$ 的交点为 $N(1 + t, - t, - 2 + t)$ ，由L平行于 $\pi_{1}$ ，

得

$$\overrightarrow{MN} \cdot \mathbf{n} = 0,\text{即}3(t - 1) - 2(1 - t) + (t - 5) = 0.$$

求得 $t = \frac{5}{3}$ ，得点 $N\left( \frac{8}{3}, - \frac{5}{3}, - \frac{1}{3} \right)$

评注 几何问题通常有多种解法；求直（曲）线与某平（曲）面的交点，用直（曲）线的参数式方程便于计算.

例3 设 n是曲面 $2x^{2} + 3y^{2} + z^{2} = 6$ 在点P(1, 1, 1)处指向外侧的法向量，求函数 $u = \frac{\sqrt{6x^{2} + 8y^{2}}}{z}$ 在点P 处沿方向n的方向导数. 函数在该点沿什么方向的方向导数最大，最大值为多少？

分析 计算n方向的方向导数必须要先求得n的表达式；函数沿梯度方向的方向导数最大，最大值为梯度的模.

解 $\mathbf{n} = (4x,6y,2z)|_{P} = 2(2,3,1)$ ，方向余弦为

$$\cos\alpha = \frac{2}{\sqrt{14}},\quad\cos\beta = \frac{3}{\sqrt{14}},\quad\cos\gamma = \frac{1}{\sqrt{14}}$$

而 $\left. \ \frac{\partial u}{\partial x} \right|_{P} = \frac{6x}{z\sqrt{6x^{2} + 8y^{2}}}|_{P} = \frac{6}{\sqrt{14}}$ ，同理得 $\left. \ \frac{\widehat{\sigma}u}{\widehat{\sigma}y} \right|_{P} = \frac{8}{\sqrt{14}}\ :,\left. \ \frac{\widehat{\sigma}u}{\widehat{\sigma}z} \right|_{P} = - \sqrt{14}$

所以

$$\left. \ \frac{\partial u}{\partial\mathbf{n}} \right|_{P} = \left( \frac{\partial u}{\partial x}\cos\alpha + \frac{\partial u}{\partial y}\cos\beta + \frac{\partial u}{\partial z}\cos\gamma \right)|_{(1,1,1)} = \frac{1}{14}(6 \times 2 + 8 \times 3 - 14 \times 1) = \frac{11}{7}.$$

函数在该点沿梯度方向 $gradu|_{(1,1,1)} = \left( \frac{6}{\sqrt{14}},\frac{8}{\sqrt{14}}, - \sqrt{14} \right)$ 的方向导数最大，最大值为

$$\left. \parallel gradu \right.\parallel_{(1,1,1)} = \sqrt{\left( \frac{6}{\sqrt{14}} \right)^{2} + \left( \frac{8}{\sqrt{14}} \right)^{2} + ( - \sqrt{14})^{2}} = 2\sqrt{\frac{37}{7}}.$$

评注 （1）方向导数公式

$$\left. \ \frac{\partial f}{\partial l} \right|_{P} = \left( \frac{\partial f}{\partial x}\cos\alpha + \frac{\partial f}{\partial y}\cos\beta + \frac{\partial f}{\partial z}\cos\gamma \right)|_{P}$$

成立的条件是函数f 在点P 可微. 否则，上面公式可能不成立. 如上面例 2（1）中的方向导数用该公式计算就不正确.

（2）函数沿梯度方向的方向导数最大，即梯度的方向是函数增长最快的方向，其增长率就是梯度的模 $\left. \parallel gradf \right.\parallel$

例4 试证函数

$$f(x,y) = \left\{ \begin{matrix}
xy\sin\frac{1}{\sqrt{x^{2} + y^{2}}}, & x^{2} + y^{2} \neq 0 \\
0, & x^{2} + y^{2} = 0
\end{matrix}. \right.\ $$

在点(0,0)连续且偏导数存在，但偏导数在点(0,0)不连续，而f 在点(0,0)可微.

分析 由于点(0,0)是分段点，所以其偏导数要用定义计算；偏导数的连续性要考察其极限值是否存在且等于偏导数的函数值；f 在点(0, 0)的可微性需检验是否有 $\Delta f = (f_{x}(0,0) \cdot \Delta x + f_{\nu}(0,0) \cdot \Delta y) + o(\rho)$

解 取极坐标 $x = \rho\cos\theta,\ y = \rho\sin\theta$ ，则

$$\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{\rho \rightarrow 0}\rho^{2}\sin\theta\cos\theta \cdot \sin\frac{1}{\rho} = 0 = f(0,0)$$

所以 $f(x,y)$ 在点(0,0) 连续.

由偏导数的定义易得 $f_{x}(0,0) = f_{\nu}(0,0) = 0$

当 $(x,y) \neq (0,0)$ 时，

$$f_{x}(x,y) = y\sin\frac{1}{\sqrt{x^{2} + y^{2}}} - \frac{x^{2}y}{\sqrt{\left( x^{2} + y^{2} \right)^{3}}}\cos\frac{1}{\sqrt{x^{2} + y^{2}}},$$

当点 $P(x,y)$ 沿直线 $y = x$ 趋于 (0,0) 时，

$$\lim_{(x,x) \rightarrow (0,0)}f_{x}(x,y) = \lim_{x \rightarrow 0}\left( x\sin\frac{1}{\sqrt{2}|x|} - \frac{x^{3}}{2\sqrt{2}|x|^{3}}\cos\frac{1}{\sqrt{2}|x|} \right),$$

该极限不存在，所以 $f_{x}(x,y)$ 在(0,0)不连续. 同理可得 $f_{y}(x,y)$ 在 (0,0) 不连续.

而

$$\begin{aligned}
\Delta f - (f_{x}(0,0) \cdot \Delta x + f_{y}(0,0) \cdot \Delta y) & = \Delta f = f(\Delta x,\Delta y) - f(0,0) \\
 & = \Delta x \cdot \Delta y \cdot \sin\frac{1}{\sqrt{(\Delta x)^{2} + (\Delta y)^{2}}} \\
 & \left| \Delta x \cdot \Delta y \cdot \sin\frac{1}{\sqrt{(\Delta x)^{2} + (\Delta y)^{2}}} \right| \leq \frac{1}{2}\lbrack(\Delta x)^{2} + (\Delta y)^{2}\rbrack = \frac{1}{2}\rho^{2} \\
 & \frac{\left| \Delta f - (f_{x}(0,0) \cdot \Delta x + f_{y}(0,0) \cdot \Delta y) \right|}{\rho} \leq \frac{1}{2}\rho \rightarrow 0(\rho \rightarrow 0).
\end{aligned}$$

即 $\Delta f = (f_{x}(0,0) \cdot \Delta x + f_{\nu}(0,0) \cdot \Delta y) + o(\rho)$ ，故f 在点(0,0)可微，且 $\left. \ df \right|_{(0,0)} = 0$

评注 （1）全微分的概念：

$z = f(x,y)$ 在点 $(x_{0},y_{0})$ 的可微

$$\begin{matrix}
 \Leftrightarrow \Delta z = f_{x}(x_{0},y_{0}) \cdot \Delta x + f_{y}(x_{0},y_{0}) \cdot \Delta y + o(\rho)\quad\left( \rho = \sqrt{(x - x_{0})^{2} + (y - y_{0})^{2}} \right) \\
 \Leftrightarrow \lim_{\rho \rightarrow 0}\frac{\Delta f - \left( f_{x}(x_{0},y_{0}) \cdot \Delta x + f_{y}(x_{0},y_{0}) \cdot \Delta y \right)}{\rho} = 0.
\end{matrix}$$

（2）函数的可微性、连续性、偏导数及方向导数之间的关系如下：

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId106.jpg){width="6.0in" height="3.7485258092738407in"}

例5 设二元函数 $f(x,y) = \left\{ \begin{matrix}
xy\frac{x^{2} - y^{2}}{x^{2} + y^{2}}, & x^{2} + y^{2} \neq 0 \\
0, & x^{2} + y^{2} = 0
\end{matrix} \right.\$ ，求 $f_{xy}(0,0)$ 与 $f_{yx}(0,0)$

分析 由于(0,0)是函数的分段点，所以其一阶与二阶偏导数只能用定义计算.

解 由偏导数的定义得

$$f_{x}(0,0) = \lim_{x \rightarrow 0}\frac{f(x,0) - f(0,0)}{x - 0} = 0,\quad f_{y}(0,0) = \lim_{y \rightarrow 0}\frac{f(0,y) - f(0,0)}{y - 0} = 0.$$

此外 当, $y \neq 0$ 时 ,

$$f_{x}(0,y) = \frac{\partial}{\partial x}\left( xy\frac{x^{2} - y^{2}}{x^{2} + y^{2}} \right)|_{x = 0} = \frac{y\left( x^{4} + 4x^{2}y^{2} - y^{4} \right)}{\left( x^{2} + y^{2} \right)^{2}}|_{x = 0} = - y,$$

当 $x \neq 0|$ 时

$$f_{y}(x,0) = \frac{\partial}{\partial y}\left( xy\frac{x^{2} - y^{2}}{x^{2} + y^{2}} \right)|_{y = 0} = \frac{x\left( x^{4} - 4x^{2}y^{2} - y^{4} \right)}{\left( x^{2} + y^{2} \right)^{2}}|_{y = 0} = x.$$

所以

$$\begin{matrix}
f_{xy}(0,0) = \lim_{y \rightarrow \infty}\frac{f_{x}(0,y) - f_{x}(0,0)}{y} = \lim_{y \rightarrow 0}\frac{- y}{y} = - 1, \\
f_{yx}(0,0) = \lim_{x \rightarrow 0}\frac{f_{y}(x,0) - f_{y}(0,0)}{x} = \lim_{x \rightarrow 0}\frac{x}{x} = 1.
\end{matrix}$$

评注 混合偏导数 $f_{xy}(x,y)$ 与 $f_{yx}(x,y)$ 不一定相等，但在它们的连续点处是相等的. 对高阶混合偏导数也有相应的结论.

例 6 设 $u(x,y)$ 有二阶连续偏导数，证明 $u(x,y) = f(x)g(y)$ 的充分必要条件是 $u\frac{\partial^{2}u}{\partial x\partial y} = \frac{\partial u}{\partial x}$ $\frac{\partial u}{\partial y}\ (u \neq 0)$

分析 对函数 $u(x,y) = f(x)g(y)$ 求二阶混合偏导数，很容易验证必要性成立；对充分性部分，由于 $u\frac{\partial^{2}u}{\partial x\partial y} = \frac{\partial u}{\partial x} \cdot \frac{\partial u}{\partial y}$ 是一个二阶方程，令 $\frac{\partial u}{\partial y} = \nu,$ 可将方程降为一阶，再凑微分求解方程，最后可求得方程的解为 $u(x,y) = f(x)g(y)$

证明 必要性：若 $u(x,y) = f(x)g(y)$ ，则

$$\frac{\partial u}{\partial x} = f'(x)g(y),\quad\frac{\partial u}{\partial y} = f(x)g'(y),\quad\frac{\partial^{2}u}{\partial x\partial y} = f'(x)g'(y)$$

所以

$$u\frac{\partial^{2}u}{\partial x\partial y} = f(x)g(y)f'(x)g'(y) = \frac{\partial u}{\partial x} \cdot \frac{\partial u}{\partial y}$$

充分性：令 $\frac{\partial u}{\partial y} = \nu,$ 则 $\frac{\partial^{2}u}{\partial x\partial y} = \frac{\partial}{\partial x}\left( \frac{\partial u}{\partial y} \right) = \frac{\partial\nu}{\partial x}$

由 $u\frac{{\widehat{\sigma}}^{2}u}{\widehat{\sigma}x\widehat{\sigma}y} = \frac{\widehat{\sigma}u}{\widehat{\sigma}x} \cdot \frac{\widehat{\sigma}u}{\widehat{\sigma}y}$ ，有

$$u \cdot \frac{\partial v}{\partial x} = v \cdot \frac{\partial u}{\partial x}$$

变形为

$$\frac{u \cdot \frac{\partial v}{\partial x} - v \cdot \frac{\partial u}{\partial x}}{u^{2}} = 0,\text{即}\frac{\partial}{\partial x}\left( \frac{v}{u} \right) = 0.$$

两边对x积分得

$$\frac{v}{u} = \varphi(y),\text{即}\frac{\frac{\partial u}{\partial y}}{u} = \varphi(y),\frac{\partial(\ln u)}{\partial y} = \varphi(y).$$

对 $y$ 积分得 $\ln u = \int\varphi(y)dy + h(x)$ ，即

$$u = e^{\int\varphi(y)dy + h(x)} = e^{h(x)} \cdot e^{\int\varphi(y)dy} = f(x)g(y).$$

例7 设二元函数 $f(x,y)$ 有一阶连续偏导数，且 $f(0,1) = f(1,0)$ . 证明：在单位圆周 $x^{2} + y^{2} = 1$ 上至少存在两个不同的点满足方程 $y \cdot \frac{\partial f}{\partial x} = x \cdot \frac{\partial f}{\partial y}$

分析 在单位圆周上 $f(x,y) = f(\cos\theta,\sin\theta)$ 为 $\theta \in \lbrack 0,2\pi\rbrack$ 的一元函数，只需在对应区间上应用罗尔中值定理.

证明 在单位圆周上 $f(x,y) = f(\cos\theta,\sin\theta),\theta \in \lbrack 0,2\pi\rbrack$ . 令 $F(\theta) = f(\cos\theta,\sin\theta)$ ，则 $F(\theta)$ 可导.且 $F(0) = F\left( \frac{\pi}{2} \right) = F(2\pi)$ ，由罗尔定理知 $\exists\xi \in \left( 0,\frac{\pi}{2} \right),\eta \in \left( \frac{\pi}{2},2\pi \right)$ ，使得 $F'(\xi) = F'(\eta) = 0$

而 $F'(\theta) = - \sin\theta f_{1} + \cos\theta f_{2}$ ，将 $\xi,\eta$ 代入即得所证.

例 8 设函数 $f(x,y,z)$ 有连续偏导数，且 $f(0,0,0) = 1$ ，当 $x^{2} + y^{2} + z^{2} \leq 9$ 时， $\left. \parallel gradf \right.\parallel \leq 1$ ，证明在球体 $x^{2} + y^{2} + z^{2} \leq 9$ 上， $\left| f(x,y,z) \right| \leq 4$

分析 因为 $\left. \parallel gradf \right.\parallel \leq 1$ ，可考虑将 $f(x,y,z)$ 在 $x^{2} + y^{2} + z^{2} \leq 9$ 内作零阶泰勒展开.

证明 由泰勒公式

$$\begin{aligned}
f(x,y,z) & = f(0,0,0) + f_{x}(\xi,\eta,\zeta)x + f_{y}(\xi,\eta,\zeta)y + f_{z}(\xi,\eta,\zeta)z \\
 & = 1 + gradf(\xi,\eta,\zeta) \cdot (x,y,z)
\end{aligned}$$

其中 $\xi,\eta,\zeta$ 分别在0与x，0与 $y,\ 0$ 与 $z\dot{\mathcal{Z}}\dot{\mathbb{H}}$ ，故有

$$\begin{matrix}
\left| f(x,y,z)\left| \leq 1 + \left| gradf(\xi,\eta,\zeta) \cdot (x,y,z)\left| \leq 1 + \right.\parallel gradf(\xi,\eta,\zeta) \right.\parallel \cdot \right.\parallel(x,y,z) \right.\parallel \\
 \leq 1 + \sqrt{x^{2} + y^{2} + z^{2}} \leq 4.
\end{matrix}$$

评注 关于二元函数的n阶泰勒公式有以下定理：

定理 设 $f(x,y) \in C^{(n + 1)}(U(x_{0},y_{0})),(x_{0} + h,y_{0} + k) \ggg \not{}U(x_{0},y_{0})$ 中任一点，则∃ $\theta \in (0,1)$ 使得

$$\begin{matrix}
f(x_{0} + h,y_{0} + k) = f(x_{0},y_{0}) + \left( h\frac{\partial}{\partial x} + k\frac{\partial}{\partial y} \right)f(x_{0},y_{0}) + \frac{1}{2!}\left( h\frac{\partial}{\partial x} + k\frac{\partial}{\partial y} \right)^{2}f(x_{0},y_{0}) \\
\quad\quad + \ldots + \frac{1}{n!}\left( h\frac{\partial}{\partial x} + k\frac{\partial}{\partial y} \right)^{n}f(x_{0},y_{0}) + R_{n}
\end{matrix}$$

其中 $R_{n} = \frac{1}{(n + 1)!}(h\frac{\widehat{\sigma}}{\widehat{\sigma}x} + k\frac{\widehat{\sigma}}{\widehat{\sigma}y})^{n + 1}f(x_{0} + \theta k,y_{0} + \theta k)$ （称为 Lagrange 型余项），或 $R_{n} = o(\rho^{n})$ $\rho = \sqrt{k^{2} + h^{2}}$ （称为Peano型余项）.

## 2.复合函数、隐函数的微分法

多元复合函数的偏导计算关键是要弄清楚函数的复合结构，按链式法则从外层到内层逐层计算；隐函数的偏导数可由公式计算，也可利用复合函数求导法则在方程两边对某一变量求偏导数（或求微分）再求解；对求由方程组所确定的隐函数的偏导数，最好采用方程两边求微分的方法求解

例 9 设 $f(x,y)$ 在点(1,1)处可微，且 $f(1,1) = 1,f_{x}(1,1) = 2,f_{\nu}(1,1) = 3,\varphi(x) = f(x,f(x,x))$ , 求$\left. \ \frac{d\lbrack\varphi^{3}(x)\rbrack}{dx} \right|_{x =}$

分析 $\varphi(x)$ 虽然是一元函数，但却有多重复合关系，记 $w = f(u,\nu)$ ，则函数的结构图如图4.1所示。

解

$$\frac{d\lbrack\varphi^{3}(x)\rbrack}{dx} = 3\varphi^{2}(x)\varphi'(x).$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId110.jpg){width="1.9027777777777777in" height="0.9027777777777778in"}

记 $f(x,y)$ 的两个变量分别为1, 2，则

$$\varphi'(x) = f_{1}\left( x,f(x,x) \right) + f_{2}\left( x,f(x,x) \right)\left\lbrack f_{1}(x,x) + f_{2}(x,x) \right\rbrack,$$

图 4.1

又 $\varphi(1) = f\lbrack 1,f(1,1)\rbrack = f(1,1) = 1$ ，则

$$\varphi'(1) = f_{1}\lbrack 1,f(1,1)\rbrack + f_{2}\lbrack 1,f(1,1)\rbrack\left\lbrack f_{1}(1,1) + f_{2}(1,1) \right\rbrack = 2 + 3(2 + 3) = 17$$

所以

$$\left. \ \frac{d\lbrack\varphi^{3}(x)\rbrack}{dx} \right|_{x = 1} = 3 \cdot 1^{2} \cdot 17 = 51.$$

例 10 设 $f(u,\nu)$ 有一阶连续偏导数， $z = f(x^{2} - y^{2},\cos xy),x = r\cos\theta,y = r\sin\theta.$ 试证明.

$$\cos\theta \cdot \frac{\partial z}{\partial r} - \frac{1}{r}\sin\theta \cdot \frac{\partial z}{\partial\theta} = 2x\frac{\partial z}{\partial u} - y\frac{\partial z}{\partial v}\sin xy$$
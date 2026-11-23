chars=5490 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 高等数学 | part=5/5
$$\Delta = \left| \begin{matrix}
2 & - \frac{2x}{\sqrt{2 - x^{2}}} \\
 - 2 & \frac{18}{y^{2}}
\end{matrix} \right| = 4\left( \frac{9}{y^{2}} - \frac{x}{\sqrt{2 - x^{2}}} \right) = 0.$$

事实上，若 $\Delta \neq 0$ ，则上述齐次方程组只有零解

$$\left\{ \begin{matrix}
x - y = 0, \\
\sqrt{2 - x^{2}} - \frac{9}{y} = 0.
\end{matrix} \right.\ $$

因此 $x = y,\sqrt{2 - x^{2}} = \frac{9}{y}$ , 即 $x^{4} - 2x^{2} + 81 = 0$ , 此方程无实数解. 故在驻点处 $\Delta = 0$ , 即 $\frac{x}{\sqrt{2 - x^{2}}} = \frac{9}{y^{2}}$ . 这样, 整理驻点条件得 $\frac{x}{\sqrt{2 - x^{2}}} = \frac{y^{2}}{9}$ . 注意到 $x > 0$ ,$y > 0$ ，求得 $x = 1,y = 3$ . 即 $f(x)$ 在 $D$ 内只有一个驻点 $(1,3)$ . 而当 $y \rightarrow + \infty$ 或 $y \rightarrow 0^{+}$ 时， $f(x,y) \rightarrow + \infty$ ，则 $f$ 在 $D$ 内无最大值. 因此， $(x,y) = (1,3)$ 为 $f$ 的最小点，而 $f_{\min}(1,3) = 8$ .

方法2 根据 $f(x,y)$ 的形式, 可知它是 $\mathbb{R}^{2}$ 中某类点 $P(x)$ 与另一类点 $Q(y)$ 之间的欧氏距离的平方.

令点 $P(x) = (x,\sqrt{2 - x^{2}}) \in \mathbb{R}^{2}$ ，点 $Q(y) = \left( y,\frac{9}{y} \right) \in \mathbb{R}^{2}$ 。显然点集

$$\begin{aligned}
M & = \left\{ P(x) \in \mathbb{R}^{2} \mid 0 < x < \sqrt{2} \right\} \\
 & = \{(u,v) \in \mathbb{R}^{2} \mid u^{2} + v^{2} = 2,u > 0,v > 0\}
\end{aligned}$$

为圆周在第一象限内的部分,而点集

$$N = \{ Q(y) \in \mathbb{R}^{2} \mid y > 0\} = \{(u,v) \in \mathbb{R}^{2} \mid uv = 9,u > 0,v > 0\}$$

为双曲线在第一象限中的一支.

以 $\rho(P(x),Q(y))$ 表示 $\mathbb{R}^{2}$ 中点 $P,Q$ 之间的欧氏距离，则

$$f(x,y) = (x - y)^{2} + \left( \sqrt{2 - x^{2}} - \frac{9}{y} \right)^{2} = \lbrack\rho(P(x),Q(y))\rbrack^{2}.$$

设 $C(1,1)$ 为圆周 $M$ 上一点， $H(3,3)$ 为双曲线 $N$ 上一点，下证 $\rho(C,H)$ 为 $\rho(P(x),Q(y))$ 的最小值.

在平面 $Ouv$ 中， $u + v = 2$ 与 $u + v = 6$ 分别是圆周 $M$ 在点 $C(1,1)$ 处和双曲线 $N$ 在点 $H(3,3)$ 处的切线，此两切线平行且与线段 $CH$ 垂直，对圆周上除 $C$ 外的任何点 $P(x) \in M$ ，由于

$$(u + v)^{2} = u^{2} + 2uv + v^{2} < 2(u^{2} + v^{2}) = 4,$$

即满足 $u + v < 2$ ；而双曲线上除 $H$ 外的任何点 $Q(y) \in N$ ，因

$$u + v > 2\sqrt{uv} = 6,$$

故满足 $u + v > 6$ ，因而

$$\rho(P(x),Q(y)) \geq \rho(C,H).$$

即

$$f(x,y) \geq \lbrack\rho(C,H)\rbrack^{2} = (3 - 1)^{2} + (3 - 1)^{2} = 8.$$

例1.28 将均匀的抛物形体 $\Omega:x^{2} + y^{2} \leq z \leq 1$ 放在水平桌面上，证明：当形体处于稳定平衡时，它的轴线与桌面的夹角为 $\theta = \arctan\sqrt{\frac{3}{2}}$ .

解 当重心最低时,物体处于稳定平衡状态.由于

$$M = \iiint_{\Omega}^{}dv = \int_{0}^{2\pi}d\varphi\int_{0}^{1}\rho d\rho\int_{\rho^{2}}^{1}dz = \frac{\pi}{2},$$

$$M_{xy} = \iiint_{\Omega}^{}zdv = \int_{0}^{2\pi}d\varphi\int_{0}^{1}\rho d\rho\int_{\rho^{2}}^{1}zdz = \frac{\pi}{3},$$

于是 $\overline{z} = \frac{M_{xy}}{M} = \frac{2}{3}$ . 所以，物体的重心为 $P\left( 0,0,\frac{2}{3} \right)$ .

求点 $P$ 到抛物面 $z = x^{2} + y^{2}$ 的最短距离. 作拉格朗日函数

$$F(x,y,z,\lambda) = x^{2} + y^{2} + \left( z - \frac{2}{3} \right)^{2} + \lambda(x^{2} + y^{2} - z),$$

由

$$\left\{ \frac{\partial F}{\partial x} = 2x + 2\lambda x = 0, \right.\ $$

$$\left\{ \frac{\partial F}{\partial y} = 2y + 2\lambda y = 0, \right.\ $$

$$\left\lfloor \frac{\partial F}{\partial z} = 2\left( z - \frac{2}{3} \right) - \lambda = 0 \right.\ $$

解得 $x = y = \frac{1}{\sqrt{12}},z = \frac{1}{6}$ . 记 $Q\left( \frac{1}{\sqrt{12}},\frac{1}{\sqrt{12}},\frac{1}{6} \right)$ , 则

$$\overrightarrow{QP} = \left\lbrack - \frac{1}{\sqrt{12}}, - \frac{1}{\sqrt{12}},\frac{1}{2} \right\rbrack = \sqrt{\frac{5}{12}}\left\lbrack - \sqrt{\frac{1}{5}}, - \sqrt{\frac{1}{5}},\sqrt{\frac{3}{5}} \right\rbrack.$$

所以， $\sin\theta = \cos\gamma = \sqrt{\frac{3}{5}}$ ，故 $\tan\theta = \sqrt{\frac{3}{2}}$ ，因此 $\theta = \arctan\sqrt{\frac{3}{2}}$ .

例1.29 设 $f(x,y)$ 在 $\mathbb{R}^{2}$ 中连续， $f(0,0) = 0$ ，存在偏导数且当 $x^{2} + y^{2} \leq 5$ 时， $|gradf| \leq 1$ ，求证： $|f(1,2)| \leq \sqrt{5}$ .

证 由二元函数的中值公式,有 $f(1,2) = f(1,2) - f(0,0) = f_{x}'(\xi,\eta) + 2f_{y}'(\xi,\eta)$ , 故

$$\begin{aligned}
|f(1,2)|^{2} & = |f_{x}^{'2}(\xi,\eta) + 4f_{y}^{'2}(\xi,\eta) + 4f_{x}'(\xi,\eta)f_{x}'(\xi,\eta)| \\
 & \leq f_{x}^{'2}(\xi,\eta) + 4f_{y}^{'2}(\xi,\eta) + 2|2f_{x}'(\xi,\eta)||f_{y}'(\xi,\eta)| \\
 & \leq f_{x}^{'2}(\xi,\eta) + 4f_{y}^{'2}(\xi,\eta) + 4f_{x}^{'2}(\xi,\eta) + f_{y}^{'2}(\xi,\eta) \\
 & = 5|f_{x}'(\xi,\eta) + f_{y}'(\xi,\eta)| \leq 5,
\end{aligned}$$

所以， $|f(1,2)| \leq \sqrt{5}$ .

例1.30 设 $\mathbf{A} = \lbrack a_{ij}\rbrack$ 为 $n$ 阶对称矩阵，求二次型函数

$$f(x_{1},x_{2},\ldots,x_{n}) = \sum_{i,j = 1}^{n}a_{ij}x_{i}x_{j}$$

在 $R^{n}$ 上的单位球面 $S:x_{1}^{2} + x_{2}^{2} + \cdots + x_{n}^{2} = 1$ 上的最大值与最小值.

解 构造拉格朗日辅助函数

$$L(x_{1},x_{2},\ldots,x_{n},\lambda) = \sum_{i,j = 1}^{n}a_{ij}x_{i}x_{j} - \lambda\left( \sum_{i = 1}^{n}x_{i}^{2} - 1 \right),$$

令

$$\left\{ \begin{matrix}
\frac{\partial L}{\partial x_{1}} = \frac{\partial f}{\partial x_{1}} - \lambda\frac{\partial g}{\partial x_{1}} = 2\lbrack(a_{11} - \lambda)x_{1} + a_{12}x_{2} + \ldots + a_{1n}x_{n}\rbrack = 0, \\
\frac{\partial L}{\partial x_{2}} = \frac{\partial f}{\partial x_{2}} - \lambda\frac{\partial g}{\partial x_{2}} = 2\lbrack a_{11}x_{1} + (a_{12} - \lambda)x_{2} + \ldots + a_{1n}x_{n}\rbrack = 0, \\
 \vdots \\
\frac{\partial L}{\partial x_{n}} = \frac{\partial f}{\partial x_{n}} - \lambda\frac{\partial g}{\partial x_{n}} = 2\lbrack a_{11}x_{1} + a_{12}x_{2} + \ldots + (a_{1n} - \lambda)x_{n}\rbrack = 0,
\end{matrix} \right.\ $$

以及

$$\frac{\partial L}{\partial\lambda} = 1 - \sum_{i = 1}^{n}x_{i}^{2} = 0,$$

方程组①有非零解 ${\bar{x}}_{1},{\bar{x}}_{2},\cdots,{\bar{x}}_{n}$ 的充分必要条件是 $\lambda$ 为A的特征值.设 ${\bar{x}}_{1}$ ， ${\bar{x}}_{2},\cdots,{\bar{x}}_{n}$ 为方程组①的非零解，将它代入方程组①，各方程分别乘上 ${\bar{x}}_{1},{\bar{x}}_{2},\cdots,{\bar{x}}_{n}$ ，然后相加，并代入约束条件②得 $f({\bar{x}}_{1},{\bar{x}}_{2},\cdots,{\bar{x}}_{n}) = \lambda$ .

所以,二次型函数在单位球面上的最大值与最小值只能是矩阵 A 的特征值.于是,所求最大值与最小值分别是矩阵 A 的最大与最小特征值.

大学数学竞赛指导
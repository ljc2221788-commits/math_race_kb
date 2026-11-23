chars=11052 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 空间解析几何 | part=1/1
<!-- src_book=《大学数学竞赛指导》 | volume=vol1 | chapter=# 空间解析几何 -->
# 空间解析几何

(第6讲

例6.1 求母线平行于直线 $L:x = y = z$ ，准线为 $\Gamma:\left\{ \begin{matrix}
x^{2} + y^{2} + z^{2} = 1, \\
x + y + z = 0
\end{matrix} \right.\$ 的柱面方程.

$$(u,v,w)$$

$$\frac{x - u}{1} = \frac{y - v}{1} = \frac{z - w}{1}$$

$$(x,y,z)$$

立方程组 $\Gamma:\left\{ \begin{matrix}
u^{2} + v^{2} + w^{2} = 1, \\
u + v + w = 0, \\
x - u = y - v = z - w = t
\end{matrix} \right.\$ 中消去 $u,v,w$ , 得

$$(x - t)^{2} + (y - t)^{2} + (z - t)^{2} = 1,\quad t = \frac{x + y + z}{3}.$$

再消去参数 t，化简整理得柱面方程：

$$x^{2} + y^{2} + z^{2} - xy - yz - xz = \frac{3}{2}.$$

例6.2 求直线 $L:\frac{x}{a} = \frac{y - b}{0} = \frac{z}{1}$ 绕 $z$ 轴旋转一周所成的曲面方程，并指出它为何曲面，其中 $a,b$ 为常数.

解 直线 $L$ 的参数方程为 $x = at,y = b,z = t$ ，则 $L$ 绕 $z$ 轴旋转一周所成曲面的参数方程为

$$S:x = \sqrt{(at)^{2} + b^{2}}\cos\theta,\quad y = \sqrt{(at)^{2} + b^{2}}\sin\theta,\quad z = t.$$

消去参数 $\theta,t$ ，得

$$x^{2} + y^{2} = a^{2}z^{2} + b^{2}.$$

(1) 当 a=0, b=0 时, S 为 z 轴;

(2) 当 $a = 0,b \neq 0$ 时，S 为圆柱面；

(3) 当 $a \neq 0,b = 0$ 时，S 为圆锥面；

(4) 当 $a \neq 0,b \neq 0$ 时，S 为旋转单叶双曲面.

注（1）将 $L$ 的方程写为 $\left\{ \begin{matrix}
x = az, \\
y = b,
\end{matrix} \right.\$ 直接得旋转曲面 $S$ 的方程为 $x^{2} + y^{2} = a^{2}z^{2} + b^{2}$ .

(2) 空间曲线 $x = \varphi(t)$ , $y = \phi(t)$ , $z = \psi(t)$ 绕 z 轴旋转一周所成曲面的参数方程为

$$S:x = \sqrt{\varphi^{2}(t) + \phi^{2}(t)}\cos\theta,\quad y = \sqrt{\varphi^{2}(t) + \phi^{2}(t)}\sin\theta,\quad z = \psi(t).$$

例6.3 试讨论两个平面 $\pi_{1}:A_{1}x + B_{1}y + C_{1}z = D_{1}$ 与 $\pi_{2}:A_{2}x + B_{2}y + C_{2}z = D_{2}$ 的空间位置关系.

解 平面 $\pi_{1}$ 与 $\pi_{2}$ 的位置关系取决于线性方程组

$$\left\{ \begin{matrix}
A_{1}x + B_{1}y + C_{1}z = D_{1}, \\
A_{2}x + B_{2}y + C_{2}z = D_{2}
\end{matrix} \right.\ $$

的解的情况. 设系数矩阵为 $\mathbf{A}$ , 增广矩阵为 $\bar{\mathbf{A}}$ , 则 $1 \leq r(\mathbf{A}) \leq 2,1 \leq r(\bar{\mathbf{A}}) \leq 2$ . 于是, 得

(1) 平面 $\pi_{1}$ 与 $\pi_{2}$ 重合的充分必要条件是 $\mathbf{r}(\mathbf{A}) = \mathbf{r}(\bar{\mathbf{A}}) = 1$ ;

(2) 平面 $\pi_{1}$ 与 $\pi_{2}$ 平行但不重合的充分必要条件是 $r(A) = 1,r(\bar{A}) = 2$ ;

(3) 平面 $\pi_{1}$ 与 $\pi_{2}$ 相交成一条直线的充分必要条件是 $\mathbf{r}(\mathbf{A}) = \mathbf{r}(\bar{\mathbf{A}}) = 2$ .

例6.4 试讨论两条直线

$$L_{1}:\left\{ \begin{matrix}
A_{1}x + B_{1}y + C_{1}z = D_{1}, \\
A_{2}x + B_{2}y + C_{2}z = D_{2}
\end{matrix} \right.\ \quad\text{与}\quad L_{2}:\left\{ \begin{matrix}
A_{3}x + B_{3}y + C_{3}z = D_{3}, \\
A_{4}x + B_{4}y + C_{4}z = D_{4}
\end{matrix} \right.\ $$

的空间位置关系.

解 设 $A = \begin{pmatrix}
A_{1} & B_{1} & C_{1} \\
A_{2} & B_{2} & C_{2} \\
A_{3} & B_{3} & C_{3}
\end{pmatrix},\overline{A} = \begin{pmatrix}
A_{1} & B_{1} & C_{1} & D_{1} \\
A_{2} & B_{2} & C_{2} & D_{2} \\
A_{3} & B_{3} & C_{3} & D_{3}
\end{pmatrix}$ ，则 $2 \leq r(A) \leq 3,2 \leq$

$\mathbf{r}(\overline{\mathbf{A}}) \leq 4.$ 于是，得

(1) 直线 $L_{1}$ 与 $L_{2}$ 重合的充分必要条件是 $\mathbf{r}(\mathbf{A}) = \mathbf{r}(\bar{\mathbf{A}}) = 2$ ;

(2) 直线 $L_{1}$ 与 $L_{2}$ 平行但不重合的充分必要条件是 $\mathbf{r}(\mathbf{A}) = 2,\mathbf{r}(\bar{\mathbf{A}}) = 3$ ;

(3) 直线 $L_{1}$ 与 $L_{2}$ 相交的充分必要条件是 $\mathbf{r}(\mathbf{A}) = \mathbf{r}(\bar{\mathbf{A}}) = 3$ ;

(4) 直线 $L_{1}$ 与 $L_{2}$ 为异面直线的充分必要条件是 $\mathbf{r}(\mathbf{A}) = 3,\mathbf{r}(\overline{\mathbf{A}}) = 4.$

例6.5 试利用矩阵的秩，讨论直线 $L:\left\{ \begin{matrix}
A_{1}x + B_{1}y + C_{1}z = D_{1}, \\
A_{2}x + B_{2}y + C_{2}z = D_{2}
\end{matrix} \right.\$ 与平面 $\pi:Ax + By + Cz = D$ 的位置关系.

解 直线 $L$ 与平面 $\pi$ 的位置关系取决于线性方程组

$$\left\{ \begin{matrix}
A_{1}x + B_{1}y + C_{1}z = D_{1}, \\
A_{2}x + B_{2}y + C_{2}z = D_{2}, \\
Ax + By + Cz = D
\end{matrix} \right.\ $$

解的情形.

设方程组的系数矩阵为 $\mathbf{A}$ , 增广矩阵为 $\overline{\mathbf{A}}$ , 则 $2 \leq r(\mathbf{A}) \leq r(\overline{\mathbf{A}}) \leq 3$ , 因此只有下面 3 种情形:

(1) $\mathbf{r}(\mathbf{A}) = \mathbf{r}(\overline{\mathbf{A}}) = 3$ ，方程组①只有唯一解 $\Leftrightarrow$ 直线 L 与平面 $\pi$ 相交于一点；

(2) $\mathbf{r}(\mathbf{A}) = 2,\mathbf{r}(\bar{\mathbf{A}}) = 3$ ，方程组①无解 $\Leftrightarrow$ 直线 $L$ 与平面 $\pi$ 平行；

(3) $\mathbf{r}(\mathbf{A}) = \mathbf{r}(\bar{\mathbf{A}}) = 2$ ，方程组①有无穷多解 $\Leftrightarrow$ 直线 $L$ 在平面 $\pi$ 上.

例6.6 讨论3个平面

$$\begin{matrix}
\pi_{1}:A_{1}x + B_{1}y + C_{1}z = D_{1}, \\
\pi_{2}:A_{2}x + B_{2}y + C_{2}z = D_{2}, \\
\pi_{3}:A_{3}x + B_{3}y + C_{3}z = D_{3}
\end{matrix}$$

的位置关系,画出图形,并说明理由.

解 设 $\mathbf{A} = \begin{bmatrix}
A_{1} & B_{1} & C_{1} \\
A_{2} & B_{2} & C_{2} \\
A_{3} & B_{3} & C_{3}
\end{bmatrix},\overline{\mathbf{A}} = \begin{bmatrix}
A_{1} & B_{1} & C_{1} & D_{1} \\
A_{2} & B_{2} & C_{2} & D_{2} \\
A_{3} & B_{3} & C_{3} & D_{3}
\end{bmatrix}$ , 其中 $\mathbf{A}$ 的行向量对

应平面的法向量，分别记作 $\alpha_{1},\alpha_{2},\alpha_{3}$ ，记 $\overline{A}$ 的行向量为 $\beta_{1},\beta_{2},\beta_{3}$ ，则 $1 \leq r(A) \leq$ $\mathbf{r}(\overline{\mathbf{A}}) \leq 3$ ，且 $\mathbf{r}(\overline{\mathbf{A}}) \leq \mathbf{r}(\mathbf{A}) + 1.$

(1) 如果 $\mathbf{r}(\bar{\mathbf{A}}) = \mathbf{r}(\mathbf{A}) = 1$ ，则三平面重合.

(2) 如果 $r(A) = 1,r(\bar{A}) = 2$ ，则三平面平行，且又分两种情况：

① 当 $\beta_{1},\beta_{2},\beta_{3}$ 两两线性无关时，三平面平行且互异；

② 当 $\beta_{1},\beta_{2},\beta_{3}$ 有两个线性相关时，三平面平行，但其中两平面重合.

（3）如果 $\mathbf{r}(\mathbf{A}) = \mathbf{r}(\overline{\mathbf{A}}) = 2$ ，则方程组的导出组的解空间是一维空间，从而三平面交于一条直线，且又分两种情况：

① 当 $\beta_{1},\beta_{2},\beta_{3}$ 两两线性无关时，三平面互异且交于一条直线，如图6.1(a)所示；

② 当 $\beta_{1},\beta_{2},\beta_{3}$ 有两个线性相关时，两平面重合，且与第三平面交于一条直线.

（4）如果 $\mathbf{r}(\mathbf{A}) = 2,\mathbf{r}(\overline{\mathbf{A}}) = 3$ ，则 $\alpha_{1},\alpha_{2},\alpha_{3}$ 共面，且有两个向量不共线，又分两种情况：

① 当 $\alpha_{1},\alpha_{2},\alpha_{3}$ 两两线性无关（不共线）时，三平面两两相交于不同直线，

如图 6.1(b) 所示；

② 当 $\alpha_{1},\alpha_{2},\alpha_{3}$ 中有两个线性相关时，则两平面平行，且与第三平面交于一条直线，如图6.1(c)所示.

(5) 如果 $r(A) = r(\bar{A}) = 3$ ，则方程组有唯一解，从而三平面互异且交于一点，如图 6.1(d) 所示.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId66.jpg){width="5.458333333333333in" height="4.527777777777778in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId69.jpg){width="4.569444444444445in" height="4.527777777777778in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId72.jpg){width="4.680555555555555in" height="4.638888888888889in"}

图6.1

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId75.jpg){width="5.458333333333333in" height="5.444444444444445in"}

例6.7 记曲面 $z = x^{2} + y^{2} - 2x - y$ 在区域 $D:x \geq 0,y \geq 0,2x + y \leq 4$ 上的最低点 $P$ 处的切平面为 $\pi$ , 曲线 $\left\{ \begin{matrix}
x^{2} + y^{2} + z^{2} = 6, \\
x + y + z = 0
\end{matrix} \right.\$ 在点 $Q(1,1, - 2)$ 处的切线为 $l$ , 求点 $P$ 到直线 $l$ 在平面 $\pi$ 上的投影 $l'$ 的距离 $d$ .

解 由 $z_{x}' = 2x - 2 = 0,z_{y}' = 2y - 1 = 0$ ，得驻点为 $\left( 1,\frac{1}{2} \right)$ ，在驻点处

$$A = z_{xx}^{''} = 2,\quad B = z_{xy}^{''} = 0,\quad C = z_{yy}^{''} = 2,$$

$\Delta = B^{2} - AC = - 4 < 0$ ，且 $A > 0$ ，所以 $z\left( 1,\frac{1}{2} \right) = - \frac{5}{4}$ 为极小值，而驻点唯一，故 $P\left( 1,\frac{1}{2}, - \frac{5}{4} \right)$ 为曲面的最低点，曲面在 $P$ 处的切平面 $\pi$ 的方程为 $z = - \frac{5}{4}$ .

曲面 $x^{2} + y^{2} + z^{2} = 6$ 在点 $Q(1,1, - 2)$ 处的法向量为 $\mathbf{n}_{1} = \lbrack 2,2, - 4\rbrack$ ；平面 $x + y + z = 0$ 在点 $Q(1,1, - 2)$ 处的法向量为 $\mathbf{n}_{2} = \lbrack 1,1,1\rbrack$ ；其交线在点 $Q(1,1, - 2)$ 处的切向量为 $\mathbf{n} = \mathbf{n}_{1} \times \mathbf{n}_{2} = \lbrack 2,2, - 4\rbrack \times \lbrack 1,1,1\rbrack = 6\lbrack 1, - 1,0\rbrack$ ，于是直线 $l$ 的方程为

$$\frac{x - 1}{1} = \frac{y - 1}{- 1} = \frac{z + 2}{0},$$

其一般式方程为

$$\left\{ \begin{matrix}
x + y - 2 = 0, \\
z + 2 = 0.
\end{matrix} \right.\ $$

设过直线 $l$ 的平面束方程为 $(x + y - 2) + \lambda(z + 2) = 0$ ，法向量 $n_{\lambda} = \lbrack 1,1,\lambda\rbrack$ ，而切平面的法向量 $n_{\pi} = \lbrack 0,0,1\rbrack$ ，令 $n_{\lambda} \perp n_{\pi}$ ，得 $\lambda = 0$ ，即直线 $l$ 在平面 $\pi$ 上的投影 $l'$ 的方程为

$$\left\{ \begin{matrix}
x + y - 2 = 0, \\
z + \frac{5}{4} = 0.
\end{matrix} \right.\ $$

则点 $P\left( 1,\frac{1}{2}, - \frac{5}{4} \right)$ 到直线 $l'$ 的距离为

$$d = \frac{\left| 1 + \frac{1}{2} - 2 \right|}{\sqrt{1 + 1}} = \frac{1}{2\sqrt{2}}.$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId78.jpg){width="6.0in" height="6.752238626421697in"}

图 6.2 给出了题中点、线、面的关系示意图.

图6.2

例6.8 证明：三平面 $x = cy + bz,y = az + cx,z = bx + ay$ 经过同一直线的充要条件是： $a^{2} + b^{2} + c^{2} + 2abc = 1$ .

证 显然, 三个平面都过原点. 只要证明它们通过异于原点的某一点即可. 此时, 齐次方程组

$$\left\{ \begin{matrix}
 - x + cy + bz = 0, \\
cx - y + az = 0, \\
bx + ay - z = 0
\end{matrix} \right.\ $$

有非零解的充要条件是

$$\left| \begin{matrix}
 - 1 & c & b \\
c & - 1 & a \\
b & a & - 1
\end{matrix} \right| = 0,$$

即 $a^{2} + b^{2} + c^{2} + 2abc = 1$ .

例 6.9 从椭球面 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1$ 的中心引三条相互垂直的射线 OA，OB, OC 交椭球面于 A, B, C 三点，试证： $\frac{1}{OA^{2}} + \frac{1}{OB^{2}} + \frac{1}{OC^{2}} =$ 常数.

证 记 $r_{1} = \overrightarrow{OA},r_{2} = \overrightarrow{OB},r_{3} = \overrightarrow{OC}$ , 且 $r_{i} = m_{i}\lbrack\cos\alpha_{i},\cos\beta_{i},\cos\gamma_{i}\rbrack,i = 1,2,$

3.  以 $r_{1},r_{2},r_{3}$ 为新坐标架，坐标原点不变，则

$$\begin{bmatrix}
x \\
y \\
z
\end{bmatrix} = \begin{bmatrix}
\cos\alpha_{1} & \cos\alpha_{2} & \cos\alpha_{3} \\
\cos\beta_{1} & \cos\beta_{2} & \cos\beta_{3} \\
\cos\gamma_{1} & \cos\gamma_{2} & \cos\gamma_{3}
\end{bmatrix}\begin{bmatrix}
x_{1} \\
y_{1} \\
z_{1}
\end{bmatrix} = A\begin{bmatrix}
x_{1} \\
y_{1} \\
z_{1}
\end{bmatrix}$$

其中，A 为正交矩阵，从而 $AA^{T} = E$ 。故

$$\begin{aligned}
\cos^{2}\alpha_{1} + \cos^{2}\alpha_{2} + \cos^{2}\alpha_{3} & = \cos^{2}\beta_{1} + \cos^{2}\beta_{2} + \cos^{2}\beta_{3} \\
 & = \cos^{2}\gamma_{1} + \cos^{2}\gamma_{2} + \cos^{2}\gamma_{3} = 1.
\end{aligned}$$

将 A, B, C 三点代入椭球面方程, 整理得

$$\frac{1}{OA^{2}} = \frac{\cos^{2}\alpha_{1}}{a^{2}} + \frac{\cos^{2}\beta_{1}}{b^{2}} + \frac{\cos^{2}\gamma_{1}}{c^{2}},$$

$$\frac{1}{OB^{2}} = \frac{\cos^{2}\alpha_{2}}{a^{2}} + \frac{\cos^{2}\beta_{2}}{b^{2}} + \frac{\cos^{2}\gamma_{2}}{c^{2}},$$

$$\frac{1}{OC^{2}} = \frac{\cos^{2}\alpha_{3}}{a^{2}} + \frac{\cos^{2}\beta_{3}}{b^{2}} + \frac{\cos^{2}\gamma_{3}}{c^{2}},$$

故 $\frac{1}{OA^{2}} + \frac{1}{OB^{2}} + \frac{1}{OC^{2}} = \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}}.$

例6.10 有一束平行于直线 $l:x = y = - z$ 的平行光照射不透明的球面 $S:x^{2} + y^{2} + z^{2} = 2z$ . 求球面在 $xOy$ 面上留下的阴影部分的边界线方程.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId81.jpg){width="6.0in" height="5.155962379702538in"}

图6.3

解 如图 6.3 所示, 过球心 $(0,0,1)$ 作垂直于 l 的平面, 其方程为 $\pi:x + y - (z - 1) = 0$ , 该平面与球面 S 的交线为

$$\Gamma:\left\{ \begin{matrix}
x + y - z + 1 = 0, \\
x^{2} + y^{2} + (z - 1)^{2} = 1.
\end{matrix} \right.\ $$

在光束面上任取一点 $M(x,y,z)$ ，作平行于 $l$ 的直线交 $\Gamma$ 于点 $P(u,v,w)$ ，则 $\frac{x - u}{1} = \frac{y - v}{1} = \frac{z - w}{- 1} = t,\quad\text{即}\quad u = x - t,v = y - t,w = z + t.$

代入 $\Gamma$ 的第一个方程得 $t = \frac{x + y - z + 1}{3}$ ，再代入 $\Gamma$ 的第二个方程，并整理得投影柱面方程为

$$x^{2} + y^{2} + z^{2} - xy + yz + zx - x - y - 2z = \frac{1}{2}.$$

令 z=0 得投影曲线方程：

$$C:\left\{ \begin{matrix}
x^{2} + y^{2} - xy - x - y = \frac{1}{2}, \\
z = 0.
\end{matrix} \right.\ $$

注 作变换： $X = \frac{x - y}{\sqrt{2}}$ , $Y = \frac{x + y - 2}{\sqrt{2}}$ ，可将 C 的方程表示为 $\frac{X^{2}}{1} + \frac{Y^{2}}{3} = 1$ . 进一步知，曲线 C 所围成的面积为 $\sqrt{3}\pi$ .

从另一角度也可直接算出 $C$ 的面积. 事实上, 圆周 $\Gamma$ 所围的面积为 $\pi$ , 圆周 $\Gamma$ 所在平面法向量为 $\lbrack\cos\alpha,\cos\beta,\cos\gamma\rbrack = \frac{1}{\sqrt{3}}\lbrack 1,1,1\rbrack$ , 则曲线 $C$ 所围成的面积为 $\frac{\pi}{\cos\gamma} = \sqrt{3}\pi$ .
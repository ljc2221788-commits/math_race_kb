chars=11602 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第4章 多元函数微分学 | part=5/7
8.  设 $z = f(x,y)$ 在区域D有连续的偏导数，Γ： $\mathbf{x} = \mathbf{x}(t),\mathbf{y} = \mathbf{y}(t)(\mathbf{a} \leq t \leq b)$ 是D中的光滑曲线，Γ的端点为A，B. 若 $f(A) = f(B)$ ，求证：存在点 $M_{0}(x_{0},y_{0}) \in \Gamma$ ，使得 $\frac{\partial f(M_{0})}{\partial l} = 0$ ，其中 $\overrightarrow{l}$ 是Γ在 $M_{0}$ 点的切线的方向向量.

9.  已 知 $(axy^{3} - y^{2}\cos x)dx + (1 + by\sin x + 3x^{2}y^{2})dy$ 为某函数f x y( , )的全微分，求a b, 的值.

10. 设函数 $f(x,y)$ 可微，又 $f(0,0) = 0,f_{x}(0,0) = a,f_{\nu}(0,0) = b$ , 且 $\varphi(t) = f\lbrack t,f(t,t^{2})\rbrack$ ，求 $\varphi'(0)$ 11. 设 $u = f(x,y,z)$ 有连续的一阶偏导数，又函数 $y = y(x)$ 及 $z = z(x)$ 分别由下列两式确定：$\mathbf{e}^{xy} - xy = 2$ 和 $\mathbf{e}^{x} = \int_{0}^{x - z}\frac{\sin t}{t}dt$ ，求 $\frac{du}{dx}$ .

11. 设 $x = \frac{1}{u} + \frac{1}{\nu},y = \frac{1}{u^{2}} + \frac{1}{\nu^{2}},z = \frac{1}{u^{3}} + \frac{1}{\nu^{3}} + e^{x}$ ，求 $\frac{\partial z}{\partial y},\frac{\partial z}{\partial\nu}$

12. 对于函数 $F(x,y)$ ，如果存在常数k，使得对于任何 $x,y$ 及 $t > 0$ 恒有 $F(tx,ty) = t^{k}F(x,y)$ 成立，则称 $F(x,y)$ 是k次齐次函数. 证明：可微函数 $F(x,y)$ 是k次齐次函数的充要条件为对任何 $x,y$ 恒有$xF_{1}(x,y) + yF_{2}(x,y) = kF(x,y)$ 成立.

13. 设 $f\ (u,\nu)$ 具有二阶连续偏导数，且满足 $\frac{\partial^{2}f}{\partial u^{2}} + \frac{\partial^{2}f}{\partial\nu^{2}} = 1$ ，又 $g(x,y) = f\left\lbrack xy,\frac{1}{2}(x^{2} - y^{2}) \right\rbrack$ 求 $\frac{{\widehat{\sigma}}^{2}g}{{\widehat{\sigma}}^{2}} + \frac{{\widehat{\sigma}}^{2}g}{{\widehat{\sigma}}^{2}}$

14. 设 函 数 u x y( , )二阶连续可微，且满足 $u_{xx} - u_{yy} = 0$ 与 $u(x,2x) = x,u_{x}(x,2x) = x^{2}$ ， 求$u_{xx}(x,\ 2x)$ $u_{xy}(x,2x),u_{yy}(x,2x)$

15. 设 $z^{3} - 3xyz = a^{3}$ ，求 $\Delta z = z_{xx} + z_{yy}$

16. 已 知 $C^{(2)}$ 函数 $z = z(x,y)$ 满足方程 $\frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}x^{2}} + \frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}x\widehat{\sigma}y} + \frac{\widehat{\sigma}z}{\widehat{\sigma}x} = z$ . 试证：经变换 $u = \frac{1}{2}(x + y)$ $\nu = \frac{1}{2}(x - y),w = z\mathbf{e}^{y}$ ，以 $u,\nu$ 作自变量，w作因变量，方程可化为 $\frac{\partial^{2}w}{\partial u^{2}} + \frac{\partial^{2}w}{\partial u\partial\nu} = 2w$

## 4.3 多元函数微分学的应用

这里只讨论函数的极（最）值与微分学的几何应用.

## 1.函数的极值与最值

函数的极值是个局部概念，极值的判定常用到定义、泰勒公式或在驻点处函数黑塞（Hesse）矩阵的正（负）定性.

函数的最值则是个整体概念，有界闭区域上连续函数的最值可通过比较函数在区域内的可能极值与区域边界上的可能最值的大小来确定.

条件极值问题一般是求函数的最大与最小值问题，可用降元的方式求解，即把约束条件中的某些变量解出代入目标函数，使目标函数中的变量个数减少并转化为无条件极值问题求解；当用降元法求解困难时，常用拉格朗日（Lagrange）乘数法（升元法）. 拉格朗日乘数法是一种求条件极值的有效方法，当求得拉格朗日函数的驻点后，可通过比较目标函数值的大小来确定是最大值还是最小值. 当驻点唯一时，可根据问题的实际意义来确定它是最大值点还是最小值点.

例 1 已知f (x,y)在点(0,0)的某邻域内连续，且 \$\\operatorname\* { l i m } \_ { x \\to 0 \\atop 1 - \\cos \\sqrt { x \^ { 2 } + y \^ { 2 } } } = 1\$ , 试证：点(0,0)是 $f(x,y)$ 的驻点也是 $f(x,y)$ 的极小值点.

分析 由极限与函数的关系得到函数在点(0,0)附近的局部表达式，再作所需证明

解 因为 $\lim_{\overset{x \rightarrow 0}{y \rightarrow 0}}\frac{f(x,y) - xy^{2}}{1 - \cos\sqrt{x^{2} + y^{2}}} = \frac{1}{2}\lim_{\overset{x \rightarrow 0}{y \rightarrow 0}}\frac{f(x,y) - xy^{2}}{x^{2} + y^{2}} = 1$ ，则

$$\frac{f(x,y) - xy^{2}}{x^{2} + y^{2}} = 2 + \alpha(\rho)\left( \rho = \sqrt{x^{2} + y^{2}} \right),\text{其中}\lim_{\rho \rightarrow 0}\alpha(\rho) = 0$$

从而

$$f(x,y) = 2x^{2} + (x + 2)y^{2} + o(\rho^{2})$$

由 $f(x,y)$ 在点(0,0)连续知， $f(0,0) = 0$ ，且

$$f_{x}(0,0) = \lim_{x \rightarrow 0}\frac{f(x,0)}{x} = \lim_{x \rightarrow 0}(2x + o(x)) = 0,f_{y}(0,0) = \lim_{y \rightarrow 0}\frac{f(0,y)}{y} = \lim_{y \rightarrow 0}(2y + o(y)) = 0.$$

即(0,0)是f (x,y)的驻点.

再由（\*）式知，当 $0 < \mid x \mid < 1,0 < \mid y$ \| 1 ＜ 时，必有

$$f(x,y) > f(0,0)$$

所以也是 $f(x,y)$ 的极小值点.

评注 函数的极值是一个局部概念，它是函数在一点的值与附近（邻域）函数值比较而定义的，所以它常常与极限或函数的局部表达式相关联

例 2 设 $f(x,y) = (x^{2} - y^{2})e^{- x^{2} - y^{2}}$ ，求f的极值与最值.

分析 求函数的驻点，再判定在驻点处是否取得极值. f 在 $\mathbf{R}^{2}$ 上均有定义，要确定最值，需考虑$r = \sqrt{x^{2} + y^{2}}\infty$ 时函数的极限值.

解 求函数的一、二阶偏导数得到

$$\frac{\partial z}{\partial x} = - 2x\left( x^{2} - y^{2} - 1 \right)e^{- x^{2} - y^{2}},\quad\frac{\partial z}{\partial y} = - 2y\left( x^{2} - y^{2} + 1 \right)e^{- x^{2} - y^{2}},$$

$$\frac{\partial^{2}z}{\partial x^{2}} = 2\left( 2x^{4} - 2x^{2}y^{2} - 5x^{2} + y^{2} + 1 \right)e^{- x^{2} - y^{2}},$$

$$\frac{\partial^{2}z}{\partial x\partial y} = - 4xy(x^{2} - y^{2})e^{- x^{2} - y^{2}},$$

$$\frac{\partial^{2}z}{\partial y^{2}} = - 2\left( 2y^{4} - 2x^{2}y^{2} - 5y^{2} + x^{2} + 1 \right)e^{- x^{2} - y^{2}}.$$

令 $\frac{\partial z}{\partial x} = \frac{\partial z}{\partial y} = 0$ ，得到函数的 5 个驻点 (0,0), (0, 1) ( 1,0)± 以及 ± .

在点 $\therefore(0,0)$ ，有

$$A = \frac{\partial^{2}z}{\partial x^{2}}|_{(0,0)} = 2,\quad B = \frac{\partial^{2}z}{\partial x\partial y}|_{(0,0)} = 0,\quad C = \frac{\partial^{2}z}{\partial y^{2}}|_{(0,0)} = - 2$$

此时 $AC - B^{2} = - 4 < 0$ ，不是极值点.

在点 (0, 1) ± ，有

$$A = \frac{\partial^{2}z}{\partial x^{2}}|_{(0, \pm 1)} = 4e^{- 1},\quad B = \frac{\partial^{2}z}{\partial x\partial y}|_{(0, \pm 1)} = 0,\quad C = \frac{\partial^{2}z}{\partial y^{2}}|_{(0, \pm 1)} = 4e^{- 1}$$

此时 $AC - B^{2} = 16e^{- 2} > 0$ $A > 0$ ，是极小值点，极小值为 $- \mathbf{e}^{- 1}$

在点 ( 1,0) ± ，有

$$A = \frac{\partial^{2}z}{\partial x^{2}}|_{( \pm 1,0)} = - 4e^{- 1},\quad B = \frac{\partial^{2}z}{\partial x\partial y}|_{( \pm 1,0)} = 0,\quad C = \frac{\partial^{2}z}{\partial y^{2}}|_{( \pm 1,0)} = - 4e^{- 1}$$

此时 $AC - B^{2} = 16e^{- 2} > 0\ ,\quad A < 0$ ，是极大值点，极大值为 $e^{- 1}$

所给函数的定义域为 \${ \\bf R } \^ { 2 }\$ . 令 $x = r\cos\theta,y = r\sin\theta$ ，则

$$f(x,y) = \left( \cos^{2}\theta - \sin^{2}\theta \right)r^{2}e^{- r^{2}},$$

易看出当 $r = \sqrt{x^{2} + y^{2}}\infty$ 时，有 $f0$ . 取充分大的R，使得在 $\overline{D}:\sqrt{x^{2} + y^{2}} \leq \mathbf{R}$ 内含有函数的全部极值点，而在此之外有 $- e^{- 1} < f(x,y) < e^{- 1}$ . 则在点( 1,0)± 处函数取得在 $\bar{D}$ 上的最大值 $e^{- 1}$ ，在点 $(0, \pm 1)$ 处函数取得在 $\bar{D}$ 上的最小值 $- \ e^{- 1}$ ，从而它们也是函数在定义域 \${ \\bf R } \^ { 2 }\$ 上的最大值和最小值.

评注 求连续函数在某区域上的最值，只需将函数在该区域内的可能极值点（驻点与奇点）处的函数值与区域边界上函数的最值作比较. 如果区域是无界的，则需与自变量趋于无穷时函数的极限值作比较.

例 3 设 $f(x,y)$ 有二阶连续偏导数，且 $f(x,y) = 1 - x - y + o(\sqrt{(x - 1)^{2} + y^{2}})$ ，若 $g(x,y) =$ $f(e^{xy},x^{2} + y^{2})$ ，证明： $g(x,y)$ 在(0,0)取得极值，判断此极值是极大值还是极小值，并求出此极值.

分析 只需证明(0,0) 是函数 $g(x,y)$ 的驻点，且在该点有 $AC - B^{2} > 0$ . 为此需计算 $g(x,y)$ 在点(0,0)处的一阶与二阶偏导数，因而需先求得f 在点(1,0)的一阶偏导数值.

解 由于 $f(x,y) = 1 - x - y + o(\sqrt{(x - 1)^{2} + y^{2}})$ ，由全微分的定义知

$$f(1,0) = 0,f_{1}(1,0) = f_{2}(1,0) = - 1$$

则

$$\begin{matrix}
g_{x} = f_{1} \cdot e^{xy}y + f_{2} \cdot 2x,g_{y} = f_{1} \cdot e^{xy}x + f_{2} \cdot 2y, \\
g_{x}(0,0) = 0,g_{y}(0,0) = 0,
\end{matrix}$$

又

$$g_{xx} = (f_{11} \cdot e^{xy}y + f_{12} \cdot 2x)e^{xy}y + f_{1} \cdot e^{xy}y^{2} + (f_{21} \cdot e^{xy}y + f_{22} \cdot 2x)2x + 2f_{2},$$

$$g_{xy} = \left( f_{11} \cdot e^{xy}x + f_{12} \cdot 2y \right)e^{xy}y + f_{1} \cdot \left( e^{xy}xy + e^{xy} \right) + \left( f_{21} \cdot e^{xy}x + f_{22} \cdot 2y \right)2x,$$

$$g_{yy} = \left( f_{11} \cdot e^{xy}x + f_{12} \cdot 2y \right)e^{xy}x + f_{1} \cdot e^{xy}x^{2} + \left( f_{21} \cdot e^{xy}x + f_{22} \cdot 2y \right)2y + 2f_{2},$$

$$A = g_{xx}(0,0) = 2f_{2}(1,0) = - 2,\quad B = g_{xy}(0,0) = f_{1}(1,0) = - 1,\quad C = g_{yy}(0,0) = 2f_{2}(1,0) = - 2.$$

因此， $AC - B^{2} = 3 > 0$ ，且 $A < 0$ ，故 $g(0,0) = f(1,0) = 0$ 是极大值.

例 4 设函数 $f(x,y)$ 在 $\mathbf{R}^{2}$ 上有一阶连续偏导数， $r = \sqrt{x^{2} + y^{2}}$ ，试证：若 $\lim_{r \rightarrow + \infty}\left( x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} \right) =$ $a > 0$ ，则 f( , )x y 在 $\mathbf{R}^{2}$ 上有最小值.

分析 由 $\lim_{r + \infty}(x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}) = a > 0$ 知，当r较大时，f 沿任意方向的方向导数均为正，从而f 的最小值只可能在某有界闭圆内取得，由f 的连续性知有界闭圆内必有最小值

证明 由 $\lim_{r + \infty}(x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y}) = a > 0$ ，知存在R ＞0，当 $r \geq \mathbf{R}$ 时，有 $x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} > 0$

令 $x = r\cos\theta\ ,y = r\sin\theta\ ,\overrightarrow{e} = (\cos\theta,\sin\theta)$ ，则有

$$\frac{\partial f}{\partial\mathbf{e}} = \frac{\partial f}{\partial x}\cos\theta + \frac{\partial f}{\partial y}\sin\theta = \frac{1}{r}\left( x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} \right) > 0$$

如图 4.4 所示，设 $M_{0}$ 是圆 $r = R$ 上的点，L 是过 $O,M_{0}$ 的射线，则当$M \in L$ ，且 $OM > OM_{0}$ 时，有 $f(M) > f(M_{0})$ . 因此，当 $r \geq R$ 时， $f(x,y)$ 在圆 $r = R$ 上取得最小值.

又 $f(x,y)$ 在有界闭区域 $r \leq R$ 上有最小值，则该最小值也是 $f(x,y)$ 在全平面上的最小值.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId120.jpg){width="4.458333333333333in" height="4.333333333333333in"}

例5 设f 是在 $x^{2} + y^{2} \leq 1$ 上有偏导数，且 $\left| f(x,y) \right| \leq 1$ ，求证：在这单位元内存在一点 $(x_{0},y_{0})$ 满足 $\left( \frac{\partial f}{\partial x}(x_{0},y_{0}) \right)^{2} + \left( \frac{\partial f}{\partial y}(x_{0},y_{0}) \right)^{2} \leq 16$

图 4.4

分析 由于函数 $z = 2(x^{2} + y^{2})$ 在单位圆内处处满足所证结论. 因此只需选取 $(x_{0},y_{0})$ 为函数$f(x,y) + 2(x^{2} + y^{2})$ 在单位圆内的极值点即可.

解 令 $g(x,y) = f(x,y) + 2(x^{2} + y^{2})$ ，在单位圆 $x^{2} + y^{2} = 1$ 上由于 $\left| f(x,y) \right| \leq 1$ ，则有 $g(x,y) \geq 1$

而在原点 $g(0,0) \leq 1$ ，故 $g(x,y)$ 在 $x^{2} + y^{2} < 1$ 内取得极小值，令 $(x_{0},y_{0})$ 是 $g(x,y)$ 在圆内的极小值点，则

$$\frac{\partial f\left( x_{0},y_{0} \right)}{\partial x} = \frac{\partial g\left( x_{0},y_{0} \right)}{\partial x} - 4x_{0} = - 4x_{0},\quad\frac{\partial f\left( x_{0},y_{0} \right)}{\partial y} = \frac{\partial g\left( x_{0},y_{0} \right)}{\partial y} - 4y_{0} = - 4y_{0}$$

$$\left( \frac{\partial f\left( x_{0},y_{0} \right)}{\partial x} \right)^{2} + \left( \frac{\partial f\left( x_{0},y_{0} \right)}{\partial y} \right)^{2} = 16\left( x_{0}^{2} + y_{0}^{2} \right) \leq 16.$$

例6 证明：当 $0 < x < 1,0 < y < + \infty$ 时，有 $ey(1 - x) < x^{- y}$

分析 所证不等式变形为 $yx^{y}(1 - x) < \mathsf{e}^{- 1}$ ，记 $f(x,y) = yx^{y}(1 - x)$ ，只需证 \$\\displaystyle \\operatorname\* { s u p } \_ { 0 \< x \< 1 \\atop 0 \< y \< + \\infty } f ( x , y ) \\leqslant \\mathsf { e } \^ { - 1 }\$ . 故

需要讨论函数的最大值.

证明 方法 1 令 $f(x,y) = yx^{y}(1 - x)\ ,\ (0 < x < 1,0 < y < + \infty)$ ，由

$$f_{x} = yx^{y - 1}(y - xy - x) = 0,\quad f_{y} = x^{y}(1 - x)(1 + y\ln x) = 0$$

得驻点所满足的方程

$$y(1 - x) = x,\quad x^{y} = e^{- 1}$$

在驻点处有

$$A = f_{xx} = - (y + 1)yx^{y - 1} + y(y - xy - x)(y - 1)x^{y - 2} = - (y + 1)yx^{y - 1} < 0$$

$$B = f_{xy} = - x^{y}(1 + y\ln x) + x^{y - 1}y(1 - x)(2 + y\ln x) = x^{y - 1}y(1 - x) = e^{- 1}$$

$$C = f_{yy} = x^{y}(1 - x)(2 + y\ln x)\ln x = e^{- 1}(1 - x)\ln x$$

由于

$$AC - B^{2} = - e^{- 1}(y + 1)yx^{y - 1}(1 - x)\ln x - e^{- 2} = \left( \frac{1}{x} - 1 \right)e^{- 2} > 0$$

所以满足（\*）式的点 $(x_{0},y_{0})$ 是函数f的极大值点，也是最大值点. 所以

$$f(x,y) = yx^{y}(1 - x) \leq x_{0}e^{- 1} < e^{- 1}.$$

方法 2 对 $\forall y_{0} > 0$ $f(x,y_{0}) = y_{0}x^{y_{0}}(1 - x)$ 是定义在(0,1)内的一元恒正连续函数. 由于

$$\lim_{x \rightarrow 0^{+}}f(x,y_{0}) = \lim_{x \rightarrow 1^{-}}f(x,y_{0}) = 0.$$

则 $f(x,y_{0})$ 在(0,1)内必有最大值，令

$$f_{x}(x,y_{0}) = y_{0}x^{y_{0} - 1}(y_{0} - xy_{0} - x) = 0$$

得函数的唯一驻点 $x = \frac{y_{0}}{1 + y_{0}}$ ，这也是 $f(x,y_{0})$ 的最大值点，其最大值为

$$g\left( y_{0} \right) = f\left( \frac{y_{0}}{1 + y_{0}},y_{0} \right) = \left( \frac{y_{0}}{1 + y_{0}} \right)^{y_{0} + 1} = \frac{1}{\left( 1 + \frac{1}{y_{0}} \right)^{y_{0} + 1}}$$

由于当 $y_{0} \rightarrow + \infty$ （此时 $x_{0}1^{-})$ 时， $g(y_{0})$ 递增地趋于 $e^{- 1}$ ，所以 $e^{- 1}$ 是 $f(x,y)$ 在所给区域内的上确界. 故所证不等式成立.

评注 证明多元函数不等式常用的方法有：

（1）变形、移项，将不等式的一端视为某个变量的一元函数，利用一元函数不等式的证明方法；

（2）利用多元函数的极值（最值）或条件极值等；

（3）利用泰勒公式；

（4）利用一些已知不等式，如均值不等式、柯西不等式、凸函数的Jensen不等式等.

例7 给定半径为R的圆，问：是否存在该圆的一个外切三角形使其面积为圆面积的 $\frac{3}{2}$ 倍？是否存在该圆的一个外切三角形使其面积为圆面积的2倍？证明你的结论.

分析 由于圆外切三角形面积一定有最小值而无最大值，所以只需将其最小值与 $\frac{3}{2}\pi R^{2}$ （圆面积的 $\frac{3}{2}$ 倍值）及 $2\pi R^{2}$ （圆面积的2倍值）作比较，就可做出判断.

解 做该圆的任一外切三角形，连接圆心与三个切点，设三个圆心角分别为 $x,y,2\pi - (x + y)$ ，则外切三角形的面积

$$S(x,y) = R^{2}\left( \tan\frac{x}{2} + \tan\frac{y}{2} - \tan\frac{x + y}{2} \right)$$

其定义域为 $D = \{(x,y)|0 < x,y < \pi,x + y > \pi\}$ . 令

$$\frac{\partial S}{\partial x} = \frac{R^{2}}{2\cos^{2}\frac{x}{2}} - \frac{R^{2}}{2\cos^{2}\frac{x + y}{2}} = 0,$$
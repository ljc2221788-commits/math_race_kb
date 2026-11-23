# 卡片: puheping_vol1_ch005_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第4章 多元函数微分学
卷/分册: vol1 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId120.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\frac{f(x,y) - xy^{2}}{x^{2} + y^{2}} = 2 + \alpha(\rho)\left( \rho = \sqrt{x^{2} + y^{2}} \right),\text{其中}\lim_{\rho \rightarrow 0}\alpha(\rho) = 0$
- $f(x,y) = 2x^{2} + (x + 2)y^{2} + o(\rho^{2})$
- $f_{x}(0,0) = \lim_{x \rightarrow 0}\frac{f(x,0)}{x} = \lim_{x \rightarrow 0}(2x + o(x)) = 0,f_{y}(0,0) = \lim_{y \rightarrow 0}\frac{f(0,y)}{y} = \lim_{y \rightarrow 0}(2y + o(y)) = 0.$
- $f(x,y) > f(0,0)$
- $\frac{\partial z}{\partial x} = - 2x\left( x^{2} - y^{2} - 1 \right)e^{- x^{2} - y^{2}},\quad\frac{\partial z}{\partial y} = - 2y\left( x^{2} - y^{2} + 1 \right)e^{- x^{2} - y^{2}},$
- $\frac{\partial^{2}z}{\partial x^{2}} = 2\left( 2x^{4} - 2x^{2}y^{2} - 5x^{2} + y^{2} + 1 \right)e^{- x^{2} - y^{2}},$
- $\frac{\partial^{2}z}{\partial x\partial y} = - 4xy(x^{2} - y^{2})e^{- x^{2} - y^{2}},$
- $\frac{\partial^{2}z}{\partial y^{2}} = - 2\left( 2y^{4} - 2x^{2}y^{2} - 5y^{2} + x^{2} + 1 \right)e^{- x^{2} - y^{2}}.$
- $A = \frac{\partial^{2}z}{\partial x^{2}}|_{(0,0)} = 2,\quad B = \frac{\partial^{2}z}{\partial x\partial y}|_{(0,0)} = 0,\quad C = \frac{\partial^{2}z}{\partial y^{2}}|_{(0,0)} = - 2$
- $A = \frac{\partial^{2}z}{\partial x^{2}}|_{(0, \pm 1)} = 4e^{- 1},\quad B = \frac{\partial^{2}z}{\partial x\partial y}|_{(0, \pm 1)} = 0,\quad C = \frac{\partial^{2}z}{\partial y^{2}}|_{(0, \pm 1)} = 4e^{- 1}$
- $A = \frac{\partial^{2}z}{\partial x^{2}}|_{( \pm 1,0)} = - 4e^{- 1},\quad B = \frac{\partial^{2}z}{\partial x\partial y}|_{( \pm 1,0)} = 0,\quad C = \frac{\partial^{2}z}{\partial y^{2}}|_{( \pm 1,0)} = - 4e^{- 1}$
- $f(x,y) = \left( \cos^{2}\theta - \sin^{2}\theta \right)r^{2}e^{- r^{2}},$
- $f(1,0) = 0,f_{1}(1,0) = f_{2}(1,0) = - 1$
- $$
\begin{matrix}
g_{x} = f_{1} \cdot e^{xy}y + f_{2} \cdot 2x,g_{y} = f_{1} \cdot e^{xy}x + f_{2} \cdot 2y, \\
g_{x}(0,0) = 0,g_{y}(0,0) = 0,
\end{matrix}
$$
- $g_{xx} = (f_{11} \cdot e^{xy}y + f_{12} \cdot 2x)e^{xy}y + f_{1} \cdot e^{xy}y^{2} + (f_{21} \cdot e^{xy}y + f_{22} \cdot 2x)2x + 2f_{2},$
- $g_{xy} = \left( f_{11} \cdot e^{xy}x + f_{12} \cdot 2y \right)e^{xy}y + f_{1} \cdot \left( e^{xy}xy + e^{xy} \right) + \left( f_{21} \cdot e^{xy}x + f_{22} \cdot 2y \right)2x,$
- $g_{yy} = \left( f_{11} \cdot e^{xy}x + f_{12} \cdot 2y \right)e^{xy}x + f_{1} \cdot e^{xy}x^{2} + \left( f_{21} \cdot e^{xy}x + f_{22} \cdot 2y \right)2y + 2f_{2},$
- $A = g_{xx}(0,0) = 2f_{2}(1,0) = - 2,\quad B = g_{xy}(0,0) = f_{1}(1,0) = - 1,\quad C = g_{yy}(0,0) = 2f_{2}(1,0) = - 2.$
- $\frac{\partial f}{\partial\mathbf{e}} = \frac{\partial f}{\partial x}\cos\theta + \frac{\partial f}{\partial y}\sin\theta = \frac{1}{r}\left( x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} \right) > 0$
- $\frac{\partial f\left( x_{0},y_{0} \right)}{\partial x} = \frac{\partial g\left( x_{0},y_{0} \right)}{\partial x} - 4x_{0} = - 4x_{0},\quad\frac{\partial f\left( x_{0},y_{0} \right)}{\partial y} = \frac{\partial g\left( x_{0},y_{0} \right)}{\partial y} - 4y_{0} = - 4y_{0}$

## 二级结论与解题套路
- 条件极值问题一般是求函数的最大与最小值问题，可用降元的方式求解，即把约束条件中的某些变量解出代入目标函数，使目标函数中的变量个数减少并转化为无条件极值问题求解；当用降元法求解困难时，常用拉格朗日（Lagrange）乘数法（升元法）. 拉格朗日乘数法是一种求条件极值的有效方法，当求得拉格朗日函数的驻点后，可通过比较目标函数值的大小来确定是最大值还是最小值. 当驻点唯一时，可根据问题的实际意义来确定它是最大值点还是最小值点.
- 评注 函数的极值是一个局部概念，它是函数在一点的值与附近（邻域）函数值比较而定义的，所以它常常与极限或函数的局部表达式相关联
- 评注 求连续函数在某区域上的最值，只需将函数在该区域内的可能极值点（驻点与奇点）处的函数值与区域边界上函数的最值作比较. 如果区域是无界的，则需与自变量趋于无穷时函数的极限值作比较.
- 分析 由于函数 $z = 2(x^{2} + y^{2})$ 在单位圆内处处满足所证结论. 因此只需选取 $(x_{0},y_{0})$ 为函数$f(x,y) + 2(x^{2} + y^{2})$ 在单位圆内的极值点即可.
- 证明 方法 1 令 $f(x,y) = yx^{y}(1 - x)\ ,\ (0 < x < 1,0 < y < + \infty)$ ，由
- 方法 2 对 $\forall y_{0} > 0$ $f(x,y_{0}) = y_{0}x^{y_{0}}(1 - x)$ 是定义在(0,1)内的一元恒正连续函数. 由于
- 评注 证明多元函数不等式常用的方法有：
- （1）变形、移项，将不等式的一端视为某个变量的一元函数，利用一元函数不等式的证明方法；
- 例7 给定半径为R的圆，问：是否存在该圆的一个外切三角形使其面积为圆面积的 $\frac{3}{2}$ 倍？是否存在该圆的一个外切三角形使其面积为圆面积的2倍？证明你的结论.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 1 已知f (x,y)在点(0,0)的某邻域内连续，且 \$\\operatorname\* { l i m } \_ { x \\to 0 \\atop 1 - \\cos \\sqrt { x \^ { 2 } + y \^ { 2 } } } = 1\$ , 试证：点(0,0)是 $f(x,y)$ 的驻点也是 $f(x,y)$ 的极小值点 — 点(0,0)是 $f(x,y)$ 的驻点也是 $f(x,y)$ 的极小值点. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 2 设 $f(x,y) = (x^{2} - y^{2})e^{- x^{2} - y^{2}}$ ，求f的极值与最值 — 求函数的一、二阶偏导数得到 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 3 设 $f(x,y)$ 有二阶连续偏导数，且 $f(x,y) = 1 - x - y + o(\sqrt{(x - 1)^{2} + y^{2}})$ ，若 $g(x,y) =$ $f(e^{xy},x^{2} + y^{2})$ ， — 明： $g(x,y)$ 在(0,0)取得极值，判断此极值是极大值还是极小值，并求出此极值. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 4 设函数 $f(x,y)$ 在 $\mathbf{R}^{2}$ 上有一阶连续偏导数， $r = \sqrt{x^{2} — 若 $\lim_{r \rightarrow + \infty}\left( x\frac{\partial f}{\partial x} + y\frac{\partial f}{\partial y} \right) =$ $a > 0$ ，则 f( , )x y 在 $\mathbf{R}^{ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例5 设f 是在 $x^{2} + y^{2} \leq 1$ 上有偏导数，且 $\left| f(x,y) \right| — 在这单位元内存在一点 $(x_{0},y_{0})$ 满足 $\left( \frac{\partial f}{\partial x}(x_{0},y_{0}) \right)^{2} + \left( \frac{\partial f}{\partial y}(x_{0},y_{0}) \righ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例6  — 明：当 $0 < x < 1,0 < y < + \infty$ 时，有 $ey(1 - x) < x^{- y}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例7 给定半径为R的圆，问：是否存在该圆的一个外切三角形使其面积为圆面积的 $\frac{3}{2}$ 倍？是否存在该圆的一个外切三角形使其面积为圆面积的2倍？ — 明你的结论. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]

---
*字符数: 11693 | 切片: puheping_vol1_ch005_p5*
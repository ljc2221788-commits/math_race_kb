# 卡片: puheping_vol1_ch005_p7
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第4章 多元函数微分学
卷/分册: vol1 | 片段: _p7
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $xF_{x} + yF_{y} + zF_{z} = kF$
- $F_{x}(M_{0})(x - x_{0}) + F_{y}(M_{0})(y - y_{0}) + F_{z}(M_{0})(z - z_{0}) = 0$
- $xF_{x}(M_{0}) + yF_{y}(M_{0}) + zF_{z}(M_{0}) = 0$
- $\overrightarrow{P_{0}A} = \left( x_{1} - x_{0},y_{1} - y_{0} \right),\quad\overrightarrow{P_{0}B} = \left( x_{2} - x_{0},y_{2} - y_{0} \right),\quad\overrightarrow{P_{0}C} = \left( x_{3} - x_{0},y_{3} - y_{0} \right)$
- $$
\left\{ \begin{matrix}
\frac{\partial f}{\partial x} = \sum_{i = 1}^{3}\frac{x - x_{i}}{\sqrt{(x - x_{i})^{2} + (y - y_{i})^{2}}} \\
\frac{\partial f}{\partial y} = \sum_{i = 1}^{3}\frac{y - y_{i}}{\sqrt{(x - x_{i})^{2} + (y - y_{i})^{2}}}
\end{matrix} \right.\
$$
- $$
\left\{ \begin{matrix}
 - \frac{x_{0} - x_{1}}{\sqrt{\left( x_{0} - x_{1} \right)^{2} + \left( y_{0} - y_{1} \right)^{2}}} = \sum_{i = 2}^{3}\frac{x_{0} - x_{i}}{\sqrt{\left( x_{0} - x_{i} \right)^{2} + \left( y_{0} - y_{i} \right)^{2}}} \\
 - \frac{y_{0} - y_{1}}{\sqrt{\left( x_{0} - x_{1} \right)^{2} + \left( y_{0} - y_{1} \right)^{2}}} = \sum_{i = 2}^{3}\frac{y_{0} - y_{i}}{\sqrt{\left( x_{0} - x_{i} \right)^{2} + \left( y_{0} - y_{i} \right)^{2}}}
\end{matrix} \right.\
$$
- $\cos\left( \overrightarrow{P_{0}B},\overrightarrow{P_{o}C} \right) = \frac{\left( x_{0} - x_{2} \right)\left( x_{0} - x_{3} \right) + \left( y_{0} - y_{2} \right)\left( y_{0} - y_{3} \right)}{\sqrt{\left( x_{0} - x_{2} \right)^{2} + \left( y_{0} - y_{2} \right)^{2}}\sqrt{\left( x_{0} - x_{3} \right)^{2} + \left( y_{0} - y_{3} \right)^{2}}} = - \frac{1}{2}$
- $L(x,y,z,u,v,w,\lambda,\mu) = f(x,y,z,u,v,w) + \lambda F(x,y,z) + \mu F(u,v,w)$
- $$
\left\{ \begin{matrix}
2(x_{0} - u_{0}) + \lambda_{0}F_{x}(x_{0},y_{0},z_{0}) = 0 \\
2(y_{0} - v_{0}) + \lambda_{0}F_{y}(x_{0},y_{0},z_{0}) = 0 \\
2(z_{0} - w_{0}) + \lambda_{0}F_{z}(x_{0},y_{0},z_{0}) = 0 \\
 - 2(x_{0} - u_{0}) + \mu_{0}F_{u}(u_{0},v_{0},w_{0}) = 0 \\
 - 2(y_{0} - v_{0}) + \mu_{0}F_{v}(u_{0},v_{0},w_{0}) = 0 \\
 - 2(z_{0} - w_{0}) + \mu_{0}F_{w}(u_{0},v_{0},w_{0}) = 0
\end{matrix} \right.\
$$
- $gradz = \frac{\partial z}{\partial x}\mathbf{i} + \frac{\partial z}{\partial y}\mathbf{j} = \left( - \frac{x}{4\sqrt{1 - \frac{x^{2}}{16} - \frac{y^{2}}{36}}}, - \frac{y}{9\sqrt{1 - \frac{x^{2}}{16} - \frac{y^{2}}{36}}} \right)$
- $\frac{dy}{dx} = \frac{4y}{9x},$
- $$
\left\{ \begin{matrix}
z = 4\sqrt{1 - \frac{x^{2}}{16} - \frac{y^{2}}{36}} \\
y = 3x^{\frac{4}{9}}
\end{matrix} \right.\
$$
- $R = 15 + 14x_{1} + 32x_{2} - 8x_{1}x_{2} - 2x_{1}^{2} - 10x_{2}^{2}$
- $$
\left\{ \begin{matrix}
x = 0 \\
y - z = 0
\end{matrix},\left\{ \begin{matrix}
x = 0 \\
x + y - z = - 2
\end{matrix},\left\{ \begin{matrix}
x = \sqrt{2} \\
y - z = 0
\end{matrix} \right.\  \right.\  \right.\
$$

## 二级结论与解题套路
- 评注 若F对任意t均有 $F(tx,ty,tz) = t^{k}F(x,y,z)$ ，则称F为 $x,y,z$ 的k次齐次函数. 易验证：若$F(x,y,z)$ 为 $x,y,z$ 的齐次函数，则曲面 $F(x - x_{0},y - y_{0},z - z_{0}) = 0$ 是以 $(x_{0},y_{0},z_{0})$ 为顶点的锥面，锥面上任一点的切平面都过顶点.
- 分析 S 上两个相距最远点是两点间的距离函数满足曲面方程 $F(x,y,z) = 0$ 的最大值点，因而是对应Lagrange函数的驻点，由此可推出所证结论.
- 16. 在空间（平面）中，设 $P_{1},P_{2}$ 分别属于点集 $T_{1},T_{2}$ ，如果距离\| $P_{1}P_{2}|$ 是 $T_{1},T_{2}$ 中任意两点距离中的最小（大）值，则称 $P_{1},P_{2}$ 是点集 $T_{1},T_{2}$ 的最近（远）点. 则下列结论成立：
- 注：以上结论统称为最近（远）距离的垂线原理
- 14. 在A,B两种物质的溶液中，我们想提取出物质A，可采取这样的方法：在A,B的溶液中加入第三种物质C，而C 与B不互溶，利用A 在C中的溶解度较大的特点，将A 提取出来. 这种方法就是化工中的萃取过程.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 14 设 $F(x,y,z)$ 具有连续偏导数，且对任意实数t有 $F(tx,ty,tz) = t^{k}F(x,y,z)$ （k是自然数），试证：曲面 $F(x,y,z) = 0$ 上任意点的切平面相交于一点 — 曲面 $F(x,y,z) = 0$ 上任意点的切平面相交于一点. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例15 已知锐角 $\bigtriangleup ABC$ ，若取点 $P(x,y)$ ，令 $f(x,y) = \mid AP \mid + \mid BP \mid + \mid CP \mid ( \mid \cdot \mid$ 表示线段的长度） — 明：在 $f(x,y)$ 取极值的点 $P_{0}$ 处，向量 $\overrightarrow{P_{0}A},\overrightarrow{P_{0}B},\overrightarrow{P_{0}C}$ 所夹的角相等. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例16 设光滑闭曲面S： $F(x,y,z) = 0$ ， — 明：S上任意两个相距最远点处的切平面相互平行，且垂直于这两点的连线. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例17 设一礼堂的顶部是一个半椭球面，其方程为 $z = 4\sqrt{1 - \frac{x^{2}}{16} - \frac{y^{2}}{36}}$ ，求下雨时过房顶上点$P(1,3,\sqrt{11})$ 处的雨水流下的路线方程（不计摩擦） — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]

---
*字符数: 11090 | 切片: puheping_vol1_ch005_p7*
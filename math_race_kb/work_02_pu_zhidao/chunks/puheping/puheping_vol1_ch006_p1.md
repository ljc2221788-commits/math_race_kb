chars=11593 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第5章 多元数量值函数积分学 | part=1/5
<!-- src_book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | volume=vol1 | chapter=# 第5章 多元数量值函数积分学 -->
# 第5章 多元数量值函数积分学

知识结构

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId128.jpg){width="6.0in" height="4.384615048118985in"}

多元数量值函数的积分包括二、三重积分和第一型曲线与曲面积分. 这些积分与定积分类似都是以积分和式的极限来定义的，只是所对应的几何形体不同. 如果将被积函数视为对应几何形体的密度，则积分就是其质量. 这类积分与定积分有相同的积分性质，在应用上也都涉及同类型的问题（如几何度量、质量、重心、转动惯量、引力等）. 学习这章要掌握不同类型积分的计算以及解决问题的方法

## 5.1 二重积分

## 1.二重积分的计算与简单应用

二重积分是化为二次积分来计算的，计算中要把握好两个重要环节：一是根据被积函数和积分区域的特点，选择适当的坐标系和相宜的积分顺序，否则有可能使二次积分难以进行；二是根据已确定的坐标系与积分顺序，正确的定出积分限. 对具有对称性的情况，利用对称性可使计算更为简便

例 1 设 $f(x,y)$ 连续，且 $f(x,y) = e^{x^{2} + y^{2}} + xy\int_{D_{1}}^{}xyf(x,y)dxdy,D_{1}:0 \leq x \leq 1,0 \leq y \leq 1$ . 计算积分$\iint_{D_{\cdot}}^{}f(x,y)dxdy$ ，其中 $D_{2}:\ x > 0,y > 0,x^{2} + y^{2} \leq 1$

分析 注意 \$\\iint \_ { \\cal D \_ { 1 } } x y f ( x , y ) \\mathrm { d } x \\mathrm { d } y\$ 为常数，需先确定此常数再作积分.

解 令 \$\\iint \_ { \\negmedspace D \_ { 1 } } x y f ( x , y ) \\mathrm { d } x \\mathrm { d } y = A .\$ . 则 $f(x,y) = e^{x^{2} + y^{2}} + Axy,xyf(x,y) = xye^{x^{2} + y^{2}} + Ax^{2}y^{2}$

两边在区域 $D_{1}$ 上积分得

$$\begin{matrix}
A = \iint_{D_{1}}^{}xyf(x,y)dxdy = \iint_{D_{1}}^{}xye^{x^{2} + y^{2}}dxdy + A\iint_{D_{1}}^{}x^{2}y^{2}dxdy \\
 = \left( \int_{0}^{1}xe^{x^{2}}dx \right)^{2} + A\left( \int_{0}^{1}x^{2}dx \right)^{2} = \frac{1}{4}(e - 1)^{2} + \frac{1}{9}A
\end{matrix}$$

解得 $A = \frac{9}{32}(\mathsf{e} - 1)^{2}$ ，所以 $f(x,y) = e^{x^{2} + y^{2}} + \frac{9}{32}(e - 1)^{2}xy$

利用极坐标，在 $D_{2}$ 上作积分，有

$$\begin{aligned}
\iint_{D_{2}}^{}f(x,y)dxdy & = \int_{0}^{\pi/2}d\varphi\int_{0}^{1}e^{\rho^{2}}\rho d\rho + \frac{9}{32}(e - 1)^{2}\int_{0}^{\pi/2}\cos\varphi\sin\varphi d\varphi\int_{0}^{1}\rho^{3}d\rho \\
 & = \frac{\pi}{4}(e - 1) + \frac{9}{256}(e - 1)^{2}
\end{aligned}$$

评注 在 $D_{2}$ 上积分时，由于被积函数中含有 $e^{x^{2} + y^{2}}$ 项，无法利用直角坐标系计算，而选用极坐标计算就十分方便. 一般情况下，当积分区域为圆域、环形域、扇形域及极坐标曲线围成的区域，被积函数形如 $f(x^{2} + y^{2})g\left( \frac{y}{x} \right)$ 时，宜选用极坐标计算.

例2 计算 $I = \int_{1/4}^{1/2}dy\int_{1/2}^{\sqrt{y}}e^{\frac{y}{x}}dx + \int_{1/2}^{1}dy\int_{y}^{\sqrt{y}}e^{\frac{y}{x}}dx$

分析 先对x积分有困难，交换积分次序再积分.

解 积分区域由两部分构成

$$D_{1}:\frac{1}{2} \leq x \leq \sqrt{y},\frac{1}{4} \leq y \leq \frac{1}{2},D_{2}:y \leq x \leq \sqrt{y},\frac{1}{2} \leq y \leq 1$$

将它们表示为X型区域（如图5.1所示）为 $D:x^{2} \leq y \leq x,\frac{1}{2} \leq x \leq 1$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId132.jpg){width="4.638888888888889in" height="4.291666666666667in"}

所以 \$I = \\int \\displaylimits \_ { 1 / 2 } \^ { 1 } \\mathrm { d } x \\int \\displaylimits \_ { x \^ { 2 } } \^ { x } \\mathrm { e } \^ { \\frac { y } { x } } \\mathrm { d } y = \\int \\displaylimits \_ { 1 / 2 } \^ { 1 } x ( \\mathrm { e } - \\mathrm { e } \^ { x } ) \\mathrm { d } x = \\frac { 3 } { 8 } \\mathrm { e } - \\frac { 1 } { 2 } \\sqrt { \\mathrm { e } }\$

图 5.1

评注 （1）积分次序的选择原则：

$1^{0}$ 容易积分的先计算. 如果被积函数出现以下形式之一，必须先对 x 后对 y 积分.

$$e^{y^{2}},e^{\frac{x}{y}},\frac{e^{y}}{y},\sin y^{2},\sin\frac{x}{y},\frac{\sin y}{y},\frac{\ln y}{1 + y}$$

$2^{0}$ 使积分区域不分块或少分块为佳.

（2）交换积分次序的方法：由已知二次积分的上下限写出积分区域的不等式组， ${\underline{\overline{\mathbb{E}}}}_{I}$ 出对应区域，确定交换次序后的积分上下限，有时需改变坐标系再确定相应的二次积分的上下限.

例3 计算 $\lim_{n \rightarrow \infty}\sum_{i = 1}^{n}{\sum_{j = 1}^{2n}\frac{2}{n^{2}}}\left\lbrack \frac{2i + j}{n} \right\rbrack$ ，这里\[ \]x 是不超过x的最大整数

分析 这是一个积分和的极限，利用二重积分的定义可将极限转化为二重积分. 关键要找准积分区域与被积函数.

解 $\sum_{i = 1}^{n}{\sum_{j = 1}^{2n}\frac{2}{n^{2}}}\left\lbrack \frac{2i + j}{n} \right\rbrack$ 是函数 $f(x,y) = \lbrack x + y\rbrack$ 在方形区域 $D:0 \leq x \leq 2\ ,0 \leq y \leq 2$ 上的一个积分和. 将x轴上的区间 n 等分， y 轴上的区间 2n 等分，则各小矩形面积为 $\Delta\sigma_{i} = \frac{2}{n^{2}}$ ，取 $\Delta\sigma_{i}$ 的右上顶点 $\left( \frac{2i}{n},\frac{j}{n} \right)$ 的函数值，由于 $f(x,y)$ 在区域D 上分片连续，则二重积分存在，即有

$$\lim_{n \rightarrow \infty}\sum_{i = 1}^{n}{\sum_{j = 1}^{2n}\frac{2}{n^{2}}}\left\lbrack \frac{2i + j}{n} \right\rbrack = \iint_{D}^{}\lbrack x + y\rbrack dxdy$$

直线 $x + y = i(i = 1,2,3)$ 将D 分为 $D_{1},D_{2},D_{3},D_{4}$ 四部分（如图5.2所示），其面积分别为 $\frac{1}{2},\frac{3}{2},\frac{3}{2},\frac{1}{2}$ ，各小区域内函数值分别为 $^{0,1,2,3}$ . 于是

$$\begin{aligned}
\lim_{n \rightarrow \infty} & \sum_{i = 1}^{n}{\sum_{j = 1}^{2n}\frac{2}{n^{2}}}\left\lbrack \frac{2i + j}{n} \right\rbrack = \iint_{D_{1}}^{}0dxdy + \iint_{D_{2}}^{}1dxdy + \iint_{D_{3}}^{}2dxdy + \iint_{D_{4}}^{}3dxdy \\
 & = 1 \cdot \frac{3}{2} + 2 \cdot \frac{3}{2} + 3 \cdot \frac{1}{2} = 6.
\end{aligned}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId135.jpg){width="3.0972222222222223in" height="3.4166666666666665in"}

图 5.2

评注 当被积函数为分段函数时，如绝对值函数、取整函数、最大（小）值函数等，要用函数的分段线将积分区域分块作积分.

例 4 设 $f(x,y) = \left\{ 3xy\max\left\{ x,y \right\} \right.\$ $0 \leq x \leq 1,0 \leq y \leq 1$ ，求 $F(t) = \iint_{x + y \leq t}^{}f(x,y)d\sigma$

分析 由于被积函数是分段函数，而积分区域与t的取值有关，所以需对t的取值作分段讨论.解 记 $D:x + y \leq t$ ，对每个确定的t值， $x + y = t$ 表示 $xOy$ 面上斜率为-1的直线.

当 $t \leq 0$ 时，由于在D （如图5.3(a)所示）上有 $f(x,y) = 0.$ , 故 $F(t) = \int\int_{D}^{}0dxdy = 0$

当 $0 < t \leq 1$ 时，仅在D 的子集 $D_{1}$ （如图5.3(b)所示）上有 $f(x,y) = \left\{ \begin{matrix}
3x^{2}y,y < x, \\
3xy^{2},x \leq y.
\end{matrix} \right.\$ 由于 $D_{1}$ 关于 $y = x$ 对称，且 $f(x,y) = f(y,x)$ ，则

$$F(t) = \iint_{D_{1}}^{}f(x,y)dxdy = 2\int_{0}^{\frac{t}{2}}dx\int_{x}^{t - x}3xy^{2}dy = \frac{3}{32}t^{5};$$

当 $t > 2$ 时，仅在D的子集 $D_{3}$ （如图5.3(d)所示）上有 $f(x,y) = \left\{ \begin{matrix}
3x^{2}y,y < x, \\
3xy^{2},x \leq y.
\end{matrix} \right.\$ 由对称性

$$F(t) = \iint_{D_{3}}^{}f(x,y)dxdy = 2\int_{0}^{1}dx\int_{x}^{1}3xy^{2}dy = \frac{3}{5};$$

当 $1 < t \leq 2$ 时，仅在D的子集 $D_{2}$ （如图5.3(c)所示）上有 $f(x,y) = \left\{ \begin{matrix}
3x^{2}y,y < x, \\
3xy^{2},x \leq y.
\end{matrix} \right.\$ 由对称性

$$\begin{matrix}
F(t) = \iint_{D_{2}}^{}f(x,y)dxdy = \iint_{D_{3}}^{}f(x,y)dxdy - 2\int_{\frac{t}{2}}^{1}dy\int_{t - y}^{y}3xy^{2}dx \\
 = \frac{5}{3} - \frac{3}{2}t + t^{2} - \frac{1}{32}t^{5}.
\end{matrix}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId138.jpg){width="3.5277777777777777in" height="3.875in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId141.jpg){width="3.2083333333333335in" height="3.5972222222222223in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId144.jpg){width="3.0694444444444446in" height="3.486111111111111in"}

图 5.3

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId147.jpg){width="3.375in" height="3.4444444444444446in"}

综上有

$$F(t) = \left\{ \begin{matrix}
0, & t \leq 0 \\
\frac{3}{32}t^{5}, & 0 < t \leq 1 \\
\frac{5}{3} - \frac{3}{2}t + t^{2} - \frac{1}{32}t^{5}, & 1 < t \leq 2 \\
\frac{3}{5}, & t > 2
\end{matrix} \right.\ $$

评注 （1）当被积函数为分段 $\mathbb{E}^{{\overrightarrow{x}}_{J}}.$ 数，而积分区域又依赖于某个参数变化时，就需要根据被积函数的分段情况对确定区域的参数作相应的讨论.

（2）二重积分的轮换对称性：

设平面区域 D 关于直线 $y = x$ 对称， $D_{1}$ 是D位于 $y = x -$ 侧的部分，则有

$$\iint_{D}^{}f(x,y)d\sigma = \left\{ \begin{matrix}
0, & \text{若}f(x,y) = - f(y,x) \\
2\iint_{D_{1}}^{}f(x,y)d\sigma, & \text{若}f(x,y) = f(y,x)
\end{matrix}. \right.\ $$

例5 计算 $\iint_{D}^{}x^{2}y^{2}dxdy,$ D，其中 由直线 $y = 0,y = 2,x = - 2$ 及曲线 $x = - \sqrt{2y - y^{2}}$ .所围成

分析 积分区域由直线与圆弧所围成，对方形区域用直角坐标计算较简便，对圆形区域用极坐标计算较简便. 因此可将积分区域视为方形区域与圆形区域的差.

解 记半圆形区域为 $D_{1}$ ，即 $D_{1}: - \sqrt{2y - y^{2}} \leq x \leq 0$ （如图 5.4 所示），则

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId150.jpg){width="4.069444444444445in" height="3.75in"}

而

$$\begin{matrix}
\iint_{D}^{}x^{2}y^{2}dxdy = \iint_{D + D_{1}}^{}x^{2}y^{2}dxdy - \iint_{D_{1}}^{}x^{2}y^{2}dxdy, \\
\iint_{D + D_{1}}^{}x^{2}y^{2}dxdy = \int_{- 2}^{0}dx\int_{0}^{2}x^{2}y^{2}dy = \frac{64}{9},
\end{matrix}$$

图 5.4

在极坐标系中

$$\begin{aligned}
\iint_{D_{1}}^{}x^{2}y^{2}dxdy & = \int_{\frac{\pi}{2}}^{\pi}d\varphi\int_{0}^{2\sin\varphi}(\rho\cos\varphi)^{2}(\rho\sin\varphi)^{2}\rho d\rho = \frac{32}{3}\int_{\frac{\pi}{2}}^{\pi}\sin^{8}\varphi(1 - \sin^{2}\varphi)d\varphi \\
 & = \frac{32}{3}\left( \int_{0}^{\frac{\pi}{2}}\sin^{8}tdt - \int_{0}^{\frac{\pi}{2}}\sin^{10}tdt \right)\left( \text{令}\varphi = t + \frac{\pi}{2} \right) \\
 & = \frac{32}{3}\left( \frac{7!!}{8!!}\frac{\pi}{2} - \frac{9!!}{10!!}\frac{\pi}{2} \right) = \frac{7\pi}{48} \\
 & \quad\iint_{D}^{}x^{2}y^{2}dxdy = \frac{64}{9} - \frac{7\pi}{48}
\end{aligned}$$

所以

评注 （1）对积分区域作适当的"割补"以适合选取不同的坐标系，使计算简便

（2）计算中用到了瓦里斯（Wallis）公式

$$\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = \left\{ \begin{matrix}
\frac{(n - 1)!!}{n!!} \cdot \frac{\pi}{2}, & n\text{为偶数} \\
\frac{(n - 1)!!}{n!!}, & n\text{为奇数}
\end{matrix} \right.\ $$

例6 设f( )u 是连续函数，求 $\iint_{D}^{}x\lbrack 1 + yf(x^{2} + y^{2})\rbrack dxdy$ ，其中D由 $y = x^{3},y = 1,x = - 1$ 所围成.

分析 由于被积函数中含有抽象函数，所以积分没法直接计算，通常采用设置原函数或用分部积分的方法.

解 方法 1 令 $\cdot F(x) = \int_{0}^{x}f(t)dt$ ( )f x为 的一个原函数，区域D如图5$\begin{aligned}
 & I = \iint xdxdy + \iint xyf(x^{2} + y^{2}) \parallel xxdy \\
 & = \int_{- 1}^{1}xdx\int_{x^{+}}^{1}dy + \int_{- 1}^{1}xdx\int_{x^{+}}^{1}yf(x^{2} + y^{2})dy \\
 & = - \int_{- 1}^{1}x^{4}dx + \frac{1}{2}\int_{- 1}^{1}x \cdot F(x^{2} + y^{2})\int_{x^{+}}^{1}dx \\
 & = - \frac{2}{5} + \frac{1}{2}\int_{- 1}^{1}x\lbrack F(x^{2} + 1) - F(x^{2} + x^{6})\rbrack dx \\
 & = - \frac{2}{5}\quad(x\lbrack F(x^{2} + 1) - F(x^{2} + x^{6})\rbrack)\gamma\chi\left( fl\frac{x}{H^{(2)}H^{(3)}} \right)
\end{aligned}$ .数）

方法2 添辅助线 $y = - x^{3}$ （如图5.5(b)所示），将D分成关于y轴与x轴对称的两块 $D_{1}$ 与 $D_{2}$ ，由被积函数的奇偶性可知

$$\iint_{D_{1}}^{}xyf\left( x^{2} + y^{2} \right)d\sigma = \iint_{D_{2}}^{}xyf\left( x^{2} + y^{2} \right)d\sigma = 0$$

所以

$$\iint_{D}^{}x\left\lbrack 1 + yf\left( x^{2} + y^{2} \right) \right\rbrack d\sigma = \iint_{D}^{}xd\sigma = - \frac{2}{5}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId153.jpg){width="4.361111111111111in" height="4.069444444444445in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId156.jpg){width="3.8333333333333335in" height="4.305555555555555in"}

图 5.5

评注 （1）二重积分的对称性：

设平面区域 D 关于x=0对称， $D_{1}$ 是D位于x=0一侧的部分，则有

$$\iint_{D}^{}f(x,y)d\sigma = \left\{ \begin{matrix}
0, & \text{若}f( - x,y) = - f(x,y) \\
2\iint_{D_{1}}^{}f(x,y)d\sigma, & \text{若}f( - x,y) = f(x,y)
\end{matrix}. \right.\ $$

D 关于 $y = 0$ 对称有类似的结果（以上结论可推广到三重积分、曲线与曲面积分）.

（2）当被积函数是某个变量的奇函数，而积分区域作适当的"割补"有对称性时，要利用对称性来简化计算.

例7 计算 $\iint_{D}^{}\frac{dxdy}{xy}$ ，其中 D： $\left\{ \begin{matrix}
2 \leq \frac{x}{x^{2} + y^{2}} \leq 4 \\
2 \leq \frac{y}{x^{2} + y^{2}} \leq 4
\end{matrix} \right.\ .$

分析 积分区域由四个圆弧所围成，选用极坐标计算较好. 关键是把D的边界曲线用极坐标表示，从而确定二次积分的上、下限. 并注意该题中的积分区域与被积函数均关于 $x,y$ 对称.

解 D的四条边界曲线为： $x^{2} + y^{2} = \frac{1}{2}x\ ,x^{2} + y^{2} = \frac{1}{4}x\ ,x^{2} + y^{2} = \frac{1}{2}y\ ,x^{2} + y^{2} = \frac{1}{4}y$ ，在极坐标系中，它们的方程分别为： $\rho = \frac{1}{2}cos\varphi,\rho = \frac{1}{4}cos\varphi,\rho = \frac{1}{2}sin\varphi,\rho = \frac{1}{4}sin\varphi$

求得D 的边界曲线的四个交点分别为（如图 5.6 所示）： $\left( \frac{\sqrt{2}}{4},\frac{\pi}{4} \right),\left( \frac{\sqrt{2}}{8},\frac{\pi}{4} \right),\left( \frac{\sqrt{5}}{10},\arctan\frac{1}{2} \right)$

$\left( \frac{\sqrt{5}}{10},\arctan 2 \right)$ . 利用对称性，得

$$\begin{aligned}
\iint_{D}^{}\frac{dxdy}{xy} & = 2\int_{\arctan\frac{1}{2}}^{\frac{\pi}{4}}d\varphi\int_{\frac{\cos\varphi}{4}}^{\frac{\sin\varphi}{2}}\frac{d\rho}{\rho\sin\varphi\cos\varphi} \\
 & = 2\int_{\arctan\frac{1}{2}}^{\frac{\pi}{4}}\frac{1}{\sin\varphi\cos\varphi}\ln(2\tan\varphi)d\varphi \\
 & = 2\int_{\arctan\frac{1}{2}}^{\frac{\pi}{4}}\frac{1}{\tan\varphi}(\ln 2 + \ln\tan\varphi)d\tan\varphi \\
 & = 2\left( \ln 2 \cdot \ln\tan\varphi + \frac{1}{2}\ln^{2}\tan\varphi \right)|_{\arctan\frac{1}{2}}^{\frac{\pi}{4}} = \ln^{2}2
\end{aligned}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId159.jpg){width="5.833333333333333in" height="5.611111111111111in"}

图 5.6

例8 求二重积分 $I = \iint_{x^{2} + \nu^{2} \leq 1}^{}|x^{2} + y^{2} - x - y|\mathsf{d}x\mathsf{d}y$
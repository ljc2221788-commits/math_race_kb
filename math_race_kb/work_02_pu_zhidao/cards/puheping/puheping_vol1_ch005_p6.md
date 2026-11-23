# 卡片: puheping_vol1_ch005_p6
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第4章 多元函数微分学
卷/分册: vol1 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\frac{\partial S}{\partial y} = \frac{R^{2}}{2\cos^{2}\frac{y}{2}} - \frac{R^{2}}{2\cos^{2}\frac{x + y}{2}} = 0.$
- $\min_{(x,y) \in D}S(x,y) = S(x_{0},y_{0}) = 3\sqrt{3}R^{2} > \frac{3}{2}\pi R^{2}.$
- $f(x) = S\left( x,\frac{2\pi}{3} \right) = R^{2}\left\lbrack \tan\frac{\pi}{3} + \tan\frac{x}{2} - \tan\left( \frac{\pi}{3} + \frac{x}{2} \right) \right\rbrack$
- $f\left( \frac{2\pi}{3} \right) = 3\sqrt{3}R^{2} < 2\pi R^{2}$
- $L(x,y,\lambda) = Ax^{2} + 2Bxy + Cy^{2} + \lambda\left( 1 - \frac{x^{2}}{a^{2}} - \frac{y^{2}}{b^{2}} \right),$
- $$
\left\{ \begin{matrix}
\frac{\partial L}{\partial x} = 2\left\lbrack \left( A - \frac{\lambda}{a^{2}} \right)x + By \right\rbrack = 0 \\
\frac{\partial L}{\partial y} = 2\left\lbrack Bx + \left( C - \frac{\lambda}{b^{2}} \right)y \right\rbrack = 0 \\
\frac{\partial L}{\partial\lambda} = 1 - \frac{x^{2}}{a^{2}} - \frac{y^{2}}{b^{2}} = 0
\end{matrix} \right.\
$$
- $\left( A - \frac{\lambda_{1}}{a^{2}} \right)x_{1} + By_{1} = 0,\quad Bx_{1} + \left( C - \frac{\lambda_{1}}{b^{2}} \right)y_{1} = 0$
- $\left( A - \frac{\lambda}{a^{2}} \right)\left( C - \frac{\lambda}{b^{2}} \right) - B^{2} = 0,\text{即}\lambda^{2} - (Aa^{2} + Cb^{2})\lambda + (AC - B^{2})a^{2}b^{2} = 0.$
- $\frac{2x}{a^{2}} + \frac{2yy'}{b^{2}} = 0,\quad y' = - \frac{b^{2}x}{a^{2}y}$
- $Y - y = \frac{a^{2}y}{b^{2}x}(X - x)$
- $d^{2} = \frac{\left( - \frac{a^{2}y}{b^{2}} + y \right)^{2}}{\left( \frac{a^{2}y}{b^{2}x} \right)^{2} + 1} = \frac{(a^{2} - b^{2})x^{2}y^{2}}{a^{4}y^{2} + b^{4}x^{2}} = \frac{(a^{2} - b^{2})\frac{x^{2}}{a^{2}}\frac{y^{2}}{b^{2}}}{b^{2}\frac{x^{2}}{a^{2}} + a^{2}\frac{y^{2}}{b^{2}}}$
- $$
\begin{matrix}
L(u,v,\lambda) = \frac{uv}{b^{2}u + a^{2}v} + \lambda(u + v - 1) \\
\left\{ \begin{matrix}
L_{u} = \frac{a^{2}v^{2}}{(b^{2}u + a^{2}v)^{2}} + \lambda = 0 \\
L_{v} = \frac{b^{2}u^{2}}{(b^{2}u + a^{2}v)^{2}} + \lambda = 0 \\
L_{\lambda} = u + v - 1 = 0
\end{matrix} \right.\ 
\end{matrix}
$$
- $Y - \sqrt{\frac{b^{3}}{a + b}} = \pm \sqrt{\frac{a}{b}}\left( X \mp \sqrt{\frac{a^{3}}{a + b}} \right),\quad Y + \sqrt{\frac{b^{3}}{a + b}} = \pm \sqrt{\frac{a}{b}}\left( X \pm \sqrt{\frac{a^{3}}{a + b}} \right).$
- $\mathbf{n} = \left( F_{x},F_{y},F_{z} \right) = 2(x,3y,z)$
- $$
\begin{matrix}
x(X - x) + 3y(Y - y) + z(Z - x) = 0 \\
xX + 3yY + zZ = 1,
\end{matrix}
$$
- $V = \frac{1}{6} \cdot \frac{1}{x} \cdot \frac{1}{3y} \cdot \frac{1}{z}$
- $xyz = \frac{1}{\sqrt{3}}\sqrt{x^{2} \cdot 3y^{2} \cdot z^{2}} \leq \frac{1}{\sqrt{3}}\sqrt{\left( \frac{x^{2} + 3y^{2} + z^{2}}{3} \right)^{3}} = \frac{1}{9}$
- $$
\begin{matrix}
S = \frac{1}{2}\left. \parallel\overrightarrow{AB} \times \overrightarrow{AC} \right.\parallel = \frac{1}{2}\left. \parallel\left( - \frac{1}{x},\frac{1}{3y},0 \right) \times \left( - \frac{1}{x},0,\frac{1}{z} \right) \right.\parallel \\
 = \frac{1}{2}\left. \parallel\left( \frac{1}{3yz},\frac{1}{zx},\frac{1}{3xy} \right) \right.\parallel = \frac{1}{2}\sqrt{\frac{1}{9y^{2}z^{2}} + \frac{1}{z^{2}x^{2}} + \frac{1}{9x^{2}y^{2}}}
\end{matrix}
$$
- $$
\begin{matrix}
L(x,y,z,\lambda) = \frac{1}{9y^{2}z^{2}} + \frac{1}{z^{2}x^{2}} + \frac{1}{9x^{2}y^{2}} + \lambda\left( x^{2} + 3y^{2} + z^{2} - 1 \right) \\
\left\{ \begin{matrix}
L_{x} = - \frac{2}{9x^{3}}\left( \frac{9}{z^{2}} + \frac{1}{y^{2}} \right) + 2x\lambda = 0 \\
L_{y} = - \frac{2}{9y^{3}}\left( \frac{1}{z^{2}} + \frac{1}{x^{2}} \right) + 6y\lambda = 0 \\
L_{z} = - \frac{2}{9z^{3}}\left( \frac{9}{x^{2}} + \frac{1}{y^{2}} \right) + 2z\lambda = 0 \\
L_{\lambda} = x^{2} + 3y^{2} + z^{2} - 1 = 0
\end{matrix} \right.\ 
\end{matrix}
$$
- $x = z = \frac{\sqrt{6}}{4},y = \frac{\sqrt{3}}{6}$

## 二级结论与解题套路
- 由f( )x 是x的连续函数，根据介值定理，故存在 $\xi \in \left( \frac{2\pi}{3},x_{1} \right)$ ，使 $f(\xi) = 2\pi R^{2}$ ，即存在面积等于圆面积2倍的外切三角形.
- 分析 最值的存在性可由闭区域上连续函数的性质得到. 其后半问可利用条件极值的Lagrange乘数法得到.
- 评注 当目标函数的表达式较复杂时，其 L 函数的驻点就难以计算. 如果做适当的变量代换化简L函数，就可使计算更为简便.
- 评注 （1）解方程组求驻点时，要尽量利用 L 函数中自变量的对称性，使计算简便. 若该题中没有 $x,y,z > 0$ 的限制，其对称性表现为 $\mathbf{x}_{\cdot}\  \pm \mathbf{z}$ 对称，则有 $x = \pm z$
- 两式相减得 $x^{2} = z^{2}$ .注意到 $x > 0,z > 0.$ ,故 $x = z$ ，且 $8x^{2} - 11x^{2} + 3 = 0$ ，解该方程可求得驻点.
- 评注 （1）该题若用降元法求解也可取目标函数为 $f = \ln x + \ln y + 3\ln z$
- 评注 易验证，方程 $e^{2x + y - z} = f(x - 2y + z)$ 所确定曲面S是一柱面：

## 典型例题一句话思路索引 (书名 | 章节)
- 例 8 求证： $f(x,y) = Ax^{2} + 2Bxy + Cy^{2}$ 在约束条件 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ 下有最大值和最小值，且它们是方程 $k^{2} - (Aa^{2} + Cb^{2})k + (AC - B^{2})a^{2}b^{2} = 0$ 的根 — $f(x,y) = Ax^{2} + 2Bxy + Cy^{2}$ 在约束条件 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ 下有最大值和最小值，且它们是方程 $k^{2} - (Aa^{2} + Cb^{2})k + (AC - B^{2})a^{ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例9 在椭圆 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ 上引一条距原点最远的法线 — 方程 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ 两边对x求导得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例10 设椭球面 $\sum:\ x^{2} + 3y^{2} + z^{2} = 1$ ，π为 $\Sigma$ 在第一卦限内的切平面，求 — 记 $F(x,y,z) = x^{2} + 3y^{2} + z^{2} - 1$ ，则椭球面 $\Sigma$ 在第一卦限内的点 $P(x,y,z)$ 处的法向量为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 11 设有一小山，取它的底面所在的平面为 $xOy$ 坐标面，其底部所占的区域为$D = \{(x,y)\}|x^{2} + y^{2} - xy \leq 75|$ ，小山的高度函数为 $h(x,y) = 75 - x^{2} - y^{2} + xy$ — 因为grad $h(x,y) = (y - 2x)\mathbf{i} + (x - 2y)\mathbf{j}$ ，则 $h(x,y)$ 在点(x,y)处的最大方向导数为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例12  — 明：对任何正实数 $^{a,b,c}$ ，恒有不等式 $abc^{3} \leq 27\left( \frac{a + b + c}{5} \right)^{5}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例13 设曲面为 $\mathbf{e}^{2x + y - z} = f(x - 2y + z)$ , f 可微，求证：该曲面上任一点处的切平面都平行于某一过原点的直线（要求写出直线的方程） — 该曲面上任一点处的切平面都平行于某一过原点的直线（要求写出直线的方程）. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]

---
*字符数: 11586 | 切片: puheping_vol1_ch005_p6*
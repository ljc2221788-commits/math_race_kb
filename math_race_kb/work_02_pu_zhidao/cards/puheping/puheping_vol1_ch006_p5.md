# 卡片: puheping_vol1_ch006_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第5章 多元数量值函数积分学
卷/分册: vol1 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId205.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
J = \frac{\partial(x,y,z)}{\partial(u,v,z)} = \left| \begin{matrix}
0 & - \frac{z}{v^{2}} & \frac{1}{v} \\
 - \frac{1}{2}\sqrt{\frac{z}{u^{3}}} & 0 & \frac{1}{2}\sqrt{\frac{1}{uz}} \\
0 & 0 & 1
\end{matrix} \right| = - \frac{z}{2v^{2}}\left( \frac{z}{u} \right)^{3/2}
$$
- $$
\begin{matrix}
I_{2} = \iiint_{\Omega}^{}(u)^{3/2}\cos u|J|dudvdz = \iiint_{\Omega}^{}(u)^{3/2}\cos u \cdot \frac{z}{2v^{2}}\left( \frac{z}{u} \right)^{3/2}dudvdz \\
 = \frac{1}{2}\int_{1}^{4}\cos udu\int_{1}^{2}\frac{1}{v^{2}}dv\int_{0}^{2}z^{5/2}dz = \frac{4\sqrt{2}}{7}(\sin 4 - \sin 1)
\end{matrix}
$$
- $\int_{0}^{v}du\int_{0}^{u}f(t)dt = \int_{0}^{v}dt\int_{t}^{v}f(t)du = \int_{0}^{v}(v - t)f(t)dt$
- $$
\begin{aligned}
\int_{0}^{x} & \left\lbrack \int_{0}^{v}\left( \int_{0}^{u}f(t)dt \right)du \right\rbrack dv = \int_{0}^{x}dv\int_{0}^{v}(v - t)f(t)dt \\
 & = \int_{0}^{x}dt\int_{t}^{x}(v - t)f(t)dv = \frac{1}{2}\int_{0}^{x}(x - t)^{2}f(t)dt
\end{aligned}
$$
- $L_{x} = 1 + 2\lambda x = 0,L_{y} = 2 + 2\lambda y = 0,L_{z} = - 2 + 2\lambda z = 0,L_{\lambda} = x^{2} + y^{2} + z^{2} - 1 = 0.$
- $\frac{4\sqrt[3]{2\pi}}{3} = \iiint_{\Omega}^{}\sqrt[3]{2\pi}dV \leq \iiint_{\Omega}^{}\sqrt[3]{x + 2y - 2z + 5}dV \leq \iiint_{\Omega}^{}2dV = \frac{8\pi}{3}$
- $\pi:x_{0}(x - x_{0}) + y_{0}(y - y_{0}) + (z_{0} + 1)(z - z_{0}) = 0,\text{即}x_{0}x + y_{0}y + (z_{0} + 1)(z + 1) = 4$
- $x^{2} + y^{2} + z^{2} = 4t^{2},\quad x^{2} + y^{2} + z^{2} + z = 4t$
- $(x^{2} + y^{2} + z^{2} + z)^{2} = 4(x^{2} + y^{2} + z^{2})$
- $V = \int_{0}^{2\pi}d\varphi\int_{0}^{\pi}\sin\theta d\theta\int_{0}^{2 - \cos\theta}r^{2}dr = \frac{2\pi}{3}\int_{0}^{\pi}(2 - \cos\theta)^{3}d(2 - \cos\theta) = \frac{40\pi}{3}$
- $(t - 2)y - z + 2 = 0$
- $$
\begin{matrix}
V(t) = \iint_{D}^{}\lbrack(t - 2)y + 2\rbrack dxdy = \int_{\frac{2}{2 - t}}^{1}dy\int_{- \sqrt{1 - y^{2}}}^{\sqrt{1 - y^{2}}}\lbrack(t - 2)y + 2\rbrack dx \\
 = 2\int_{\frac{2}{2 - t}}^{1}\lbrack(t - 2)y + 2\rbrack\sqrt{1 - y^{2}}dy \\
 = 2t\int_{\frac{2}{2 - t}}^{1}y\sqrt{1 - y^{2}}dy + 4\int_{\frac{2}{2 - t}}^{1}(1 - y)\sqrt{1 - y^{2}}dy
\end{matrix}
$$

## 二级结论与解题套路
- 评注 （1）若空间积分区域作图有困难，可画出它在坐标平面上的投影区域，以帮助正确定出积分限.
- 评注 交换三次积分顺序的关键是正确定出交换后的积分限，这可通过空间区域的图形来确定，也可仿照本例的方法，通过改变二次积分的顺序来达到改变三次积分顺序的目的，而且这样做会更容易些.
- 分析 只需求出被积函数在积分区域上的最大与最小值，再利用积分的不等式性质就可得证.

## 典型例题一句话思路索引 (书名 | 章节)
- 例6  — 明 $\int_{0}^{x}\left\lbrack \int_{0}^{\nu}\left( \int_{0}^{u}f(t)dt \right)du \right\rbrack d\nu = \frac{1}{2}\int_{0}^{x}(x - t)^{2}f(t)dt.$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例7 设Ω： $x^{2} + y^{2} + z^{2} \leq 1$ ， — 明 $\frac{4\sqrt[3]{2\pi}}{3} \leq \int\int\int\int \supset \sqrt[3]{x + 2y - 2z + 5}dV \leq \frac{8\pi}{3}.$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例 8 设一球面的方程为 $x^{2} + y^{2} + (z + 1)^{2} = 4$ ，从原点向球面上任一点 Q 处的切平面作垂线，垂足为点P，当点Q在球面上变动时，点P的轨迹形成一封闭曲面S，求此封闭曲面S所围成的立体Ω的体积 — 过球面上点 $Q(x_{0},y_{0},z_{0})$ 的切平面方程为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例9 某仪器上有一只圆柱形的无盖水桶，桶高6 cm，半径为1 cm，在桶壁上钻有两个小孔，用于安装支架，使水桶可以自由倾斜，两个小孔距桶底2 cm，且两孔连线恰为直径，水可以从两个小孔向外流出，当水桶以不同角度倾斜放置且没有水漏出时，这时水桶最多可装多少水？ — 建立如图5.18所示坐标系，设两孔位置为A(1,0,2)， $B( - 1,0,2)$ . 桶向y轴正方向倾斜时，水面所在平面经过A,B及点 $M(0,1,t)(2 \leq t \leq 6)$ ，经过此三点的平面方程为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]

---
*字符数: 4424 | 切片: puheping_vol1_ch006_p5*
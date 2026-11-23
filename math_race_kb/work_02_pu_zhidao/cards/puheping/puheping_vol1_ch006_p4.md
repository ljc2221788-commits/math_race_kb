# 卡片: puheping_vol1_ch006_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第5章 多元数量值函数积分学
卷/分册: vol1 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId192.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId195.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
3. D:\math_race_kb\work_02_pu_zhidao\media/media/rId199.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
4. D:\math_race_kb\work_02_pu_zhidao\media/media/rId202.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $g(x,y) = \int_{0}^{x}{\int_{0}^{y}g}(u,v)dudv$
- $\mid g(x,y) \mid \leq \int_{0}^{x}{\int_{0}^{y} \mid}g(u,v) \mid dudv \leq \int_{0}^{x}{\int_{0}^{y}M}dudv = Mxy$
- $|g(x,y)| \leq M\frac{x^{n}}{n!}\frac{y^{n}}{n!}$
- $|g(x,y)| \leq \int_{0}^{x}{\int_{0}^{y}|}g(u,v)|dudv \leq \int_{0}^{x}{\int_{0}^{y}M}\frac{u^{k}}{k!}\frac{v^{k}}{k!}dudv = M\frac{x^{k + 1}}{(k + 1)!}\frac{y^{k + 1}}{(k + 1)!}$
- $\iiint_{\Omega}^{}f(x,y,z)dV = \iint_{D}^{}dxdy\int_{z_{1}(x,y)}^{z_{2}(x,y)}f(x,y,z)dz$
- $\iiint_{\Omega}^{}f(x,y,z)dV = \int_{c}^{d}dz\iint_{D(z)}^{}f(x,y,z)dxdy$
- $\iiint_{\Omega}^{}f(x,y,z)dV = \iiint_{\Omega}^{}f(r\sin\theta\cos\varphi,r\sin\theta\sin\varphi,r\cos\theta)r^{2}\sin\theta drd\theta d\varphi$
- $$
\begin{aligned}
\iiint_{\Omega}^{}\frac{1}{x^{2} + y^{2}}dv & = \int_{1}^{2}dx\int_{0}^{x}\frac{1}{x^{2} + y^{2}}dy\int_{0}^{2y}dz \\
 & = \int_{1}^{2}dx\int_{0}^{x}\frac{2y}{x^{2} + y^{2}}dy = \int_{1}^{2}\lbrack\ln(2x^{2}) - \ln x^{2}\rbrack dx = \ln 2.
\end{aligned}
$$
- $I = \iiint_{\Omega}^{}\left( x^{2} + y^{2} \right)dxdydz - 2\iiint_{\Omega}^{}xydxdydz$
- $$
\begin{matrix}
I = \iiint_{\Omega}^{}(x^{2} + y^{2})dxdydz = \int_{0}^{2\pi}d\varphi\int_{0}^{\frac{\pi}{4}}d\theta\int_{0}^{2a\cos\theta}r^{4}\sin^{3}\theta dr \\
 = 2\pi \cdot \frac{32a^{5}}{5}\int_{0}^{\frac{\pi}{4}}\cos^{5}\theta\sin^{3}\theta d\theta = \frac{11}{30}\pi a^{5}.
\end{matrix}
$$
- $$
D_{z}:\left\{ \begin{matrix}
\{(x,y)|x^{2} + y^{2} \leq z^{2}\},\quad 0 \leq z \leq a \\
\{(x,y)|x^{2} + y^{2} \leq 2az - z^{2}\},a \leq z \leq 2a
\end{matrix} \right.\
$$
- $$
\begin{matrix}
I = \int_{0}^{2a}dz\iint_{D_{z}}^{}(x^{2} + y^{2})d\sigma = \int_{0}^{a}dz\int_{0}^{2\pi}d\varphi\int_{0}^{z}\rho^{3}d\rho + \int_{a}^{2a}dz\int_{0}^{2\pi}d\varphi\int_{0}^{\sqrt{2az - z^{2}}}\rho^{3}d\rho \\
 = \frac{\pi}{10}a^{5} + \frac{4\pi}{15}a^{5} = \frac{11}{30}\pi a^{5}
\end{matrix}
$$
- $\Omega:\frac{1}{\cos\theta} \leq r \leq 2\cos\theta,0 \leq \theta \leq \frac{\pi}{4},0 \leq \varphi \leq \pi.$
- $$
\begin{matrix}
I = \iiint_{\Omega}^{}\frac{1}{r}r^{2}\sin\theta d\theta d\varphi dr = \int_{0}^{\pi}d\varphi\int_{0}^{\frac{\pi}{4}}\sin\theta d\theta\int_{\frac{1}{\cos\theta}}^{2\cos\theta}rdr \\
 = \frac{1}{2}\pi\int_{0}^{\frac{\pi}{4}}\sin\theta\left( 4\cos^{2}\theta - \frac{1}{\cos^{2}\theta} \right)d\theta = \frac{\pi}{6}(7 - 4\sqrt{2})
\end{matrix}
$$
- $I = \iiint_{\Omega}^{}\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} + \frac{2xy}{ab} + \frac{2yz}{bc} + \frac{2zx}{ca} \right)dV$
- $\iiint_{\Omega}^{}\frac{2xy}{ab}dV = \iiint_{\Omega}^{}\frac{2yz}{bc}dV = \iiint_{\Omega}^{}\frac{2zx}{ca}dV = 0$
- $\iiint_{\Omega}^{}x^{2}dV = \iiint_{\Omega}^{}y^{2}dV = \iiint_{\Omega}^{}z^{2}dV$
- $$
\begin{matrix}
I = \frac{1}{a^{2}}\iiint_{\Omega}^{}x^{2}dV + \frac{1}{b^{2}}\iiint_{\Omega}^{}y^{2}dV + \frac{1}{c^{2}}\iiint_{\Omega}^{}z^{2}dV \\
 = \left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\iiint_{\Omega}^{}x^{2}dV = \frac{1}{3}\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\iiint_{\Omega}^{}(x^{2} + y^{2} + z^{2})dV \\
 = \frac{1}{3}\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\int_{0}^{2\pi}d\varphi\int_{0}^{\pi}d\theta\int_{0}^{R}r^{2} \cdot r^{2}\sin\theta dr = \frac{4}{15}\pi R^{5}\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)
\end{matrix}
$$
- $\iiint_{\Omega}^{}f(x,y,z)dV = \iiint_{\Omega}^{}f(y,z,x)dV = \iiint_{\Omega}^{}f(z,x,y)dV.$
- $I_{1} = \iint_{D}^{}dydz\int_{\frac{1}{2}z}^{z}x^{2}dx = \int_{0}^{2}dz\int_{\frac{1}{2}\sqrt{z}}^{\sqrt{z}}dz\int_{\frac{1}{2}z}^{z}x^{2}dx = \frac{14}{27}\sqrt{2}$

## 二级结论与解题套路
- 三重积分的计算与二重积分的计算类似，是化为累次积分进行的. 由于积分变量更多，积分顺序的选取方式也更多，不同方式对积分的难易有很大的影响 为便于计算，首先要根据积分区域的形状以及被积函数的特点选择适当的坐标系. 在选定坐标系后再确定化累次积分的方法. 在直角坐标或柱面坐标系中常用方法有两种：
- 除了坐标系与积分顺序的选择，还要注意利用积分区域的对称性和被积函数关于变量的奇偶性与对称性来简化计算.
- 评注 当积分区域由平面，柱面，抛物面等围成时，宜选用直角坐标系中的"先一后二法"计算.例2 计算 $I = \int_{\Omega}^{}\iint(x - y)^{2}dxdydz,$ Ω其中 ： $x^{2} + y^{2} + (z - a)^{2} \leq a^{2},z \geq \sqrt{x^{2} + y^{2}}$
- 分析 积分区域由球面与锥面所围成，选球面坐标计算较好. 首先需将曲面方程化为球面坐标形式并根据图形确定积分限. 要注意利用对称性简化计算
- 评注 （1）当积分区域由旋转曲面所围成，被积函数形如 $f(x^{2} + y^{2})g\left( \frac{y}{x} \right)$ 时，常用柱坐标计算；当积分区域由球面、圆锥面等所围成，被积函数形如 $f(x^{2} + y^{2} + z^{2})g\left( \frac{z}{\sqrt{x^{2} + y^{2}}} \right)$ 时，常用球坐标计算；当积分区域介于两平行平面之间，且被积函数在平行于这两个平面的
- （2）直角坐标与柱坐标中的"先一后二法"（也叫投影法）确定"先一"的积分限时，是用平行于坐标轴的直线去穿积分区域来确定；球坐标中积分限的确定是作一条从原点出发的射线去穿积分区域来确定. 计算中要注意各自不同的定限方法.
- 评注 （1）三重积分的对称性与二重积分完全类似，见第5.1节例6评注.
- （2）由于被积函数直接作积分困难，不能采用（1）中的方法. 可利用换元积分法，化简被积函数再作积分.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 1 计算 $\iiint_{\Omega}^{}\frac{1}{x^{2} + y^{2}}dV$ ，其中 Ω 是由；六个顶点 A B C D E (1, 0, 0), (1,1, 0), (1,1, 2), (2, 0, 0), (2, 2, 0) ，F(2,2,4) 组成的三棱锥台 — 如图5.14 所示，Ω在 面上的投影为梯形xOy ABED. Ω 是以梯形 ABED 为底，以梯形 ACFD 为顶的柱体. 由于 梯形 所在ACFD平面过 轴x , 设其方程为 $ay + bz = 0,$ ,平面又过 $C(1,1,2)$ 点，得其方程为$z - 2y = 0$ . 所以积分区域为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例2 计算 $I = \int_{\Omega}^{}\iint(x - y)^{2}dxdydz,$ Ω其中 ： $x^{2} + y^{2} + (z - a)^{2} \leq a^{2},z \geq \sqrt{x^{2} + y^{2}}$ — 为便于比较，这里用球坐标，柱坐标，直角坐标分别作出计算. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例3 计算 $I = \int_{- 1}^{1}dx\int_{0}^{\sqrt{1 - x^{2}}}dy\int_{1}^{1 + \sqrt{1 - x^{2} - y^{2}}}\frac{1}{\sqrt{x^{2} + y^{2} + z^{2}}}dz$ — 积分区域为 $\Omega:\ 1 \leq z \leq 1 + \sqrt{1 - x^{2} - y^{2}},\ 0 \leq y \leq \sqrt{1 - x^{2}}, - 1 \leq x \leq 1$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例4 计算积分 $\iint_{\Omega}^{}\left( \frac{x}{a} + \frac{y}{b} + \frac{z}{c} \right)^{2}dV,\Omega:x^{2} + y^{2} + z^{2} \leq R^{2}$ — $$I = \iiint_{\Omega}^{}\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} + \frac{2xy}{ab} + \frac{2yz}{bc} + \frac{2zx}{ca} \rig [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例6 评注 — （1）如图5.17所示，Ω 在 $yOz$ 面上的投影区域为D： $\left\{ \begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例5 设Ω 是由曲面 $z = y^{2},z = 4y^{2}(y > 0)$ ，平面 $z = x,z = 2x$ 及 $z = 2$ 所围成的区域 — （1）如图5.17所示，Ω 在 $yOz$ 面上的投影区域为D： $\left\{ \begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]

---
*字符数: 11524 | 切片: puheping_vol1_ch006_p4*
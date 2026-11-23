# 卡片: puheping_vol1_ch006_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第5章 多元数量值函数积分学
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId162.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId165.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
3. D:\math_race_kb\work_02_pu_zhidao\media/media/rId168.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
4. D:\math_race_kb\work_02_pu_zhidao\media/media/rId171.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
5. D:\math_race_kb\work_02_pu_zhidao\media/media/rId174.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
6. D:\math_race_kb\work_02_pu_zhidao\media/media/rId177.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
7. D:\math_race_kb\work_02_pu_zhidao\media/media/rId180.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
8. D:\math_race_kb\work_02_pu_zhidao\media/media/rId183.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $I = 2\int_{\pi/4}^{5\pi/4}d\varphi\int_{0}^{1}\left| \rho - \sqrt{2}\sin\left( \varphi + \frac{\pi}{4} \right) \right|\rho^{2}d\rho\overset{\varphi = \theta - \pi/4}{=}2\int_{0}^{\pi}d\varphi\int_{0}^{1}|\rho - \sqrt{2}\cos\theta|\rho^{2}d\rho$
- $D_{1}:0 \leq \theta \leq \frac{\pi}{2},0 \leq \rho \leq 1,D_{2}:\frac{\pi}{2} \leq \theta \leq \pi,0 \leq \rho \leq 1.$
- $D_{3}:\frac{\pi}{4} \leq \theta \leq \frac{\pi}{2},\sqrt{2}\cos\theta \leq \rho \leq 1.$
- $$
\begin{matrix}
I_{3} = \int_{\pi/4}^{\pi/2}d\theta\int_{\sqrt{2}\cos\theta}^{1}(\rho - \sqrt{2}\cos\theta)\rho^{2}d\rho = \frac{3\pi}{32} + \frac{1}{4} - \frac{\sqrt{2}}{3} \\
I_{1} = \iint_{D_{1}}^{}(\sqrt{2}\cos\theta - \rho)\rho^{2}d\theta d\rho + 2I_{3} = \frac{\sqrt{2}}{3} - \frac{\pi}{8} + 2I_{3} = \frac{\pi}{16} + \frac{1}{2} - \frac{\sqrt{2}}{3} \\
I_{2} = \iint_{D_{2}}^{}(\rho - \sqrt{2}\cos\theta)\rho^{2}d\theta d\rho = \frac{\pi}{8} + \frac{\sqrt{2}}{3} \\
I = 2(I_{1} + I_{2}) = 1 + \frac{3\pi}{8}
\end{matrix}
$$
- $$
\begin{aligned}
D & = \left\{ (\rho,\varphi) \mid 0 \leq \rho \leq \frac{1}{\cos\varphi + \sin\varphi},0 \leq \varphi \leq \frac{\pi}{2} \right\} \\
\iint_{D}^{}\cos\frac{x - y}{x + y}d\sigma & = \int_{0}^{\frac{\pi}{2}}d\varphi\int_{0}^{\frac{1}{\cos\varphi + \sin\varphi}}\cos\left( \frac{\cos\varphi - \sin\varphi}{\cos\varphi + \sin\varphi} \right)\rho d\rho \\
 & = \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\cos\left( \frac{1 - \tan\varphi}{1 + \tan\varphi} \right) \cdot \frac{1}{(\cos\varphi + \sin\varphi)^{2}}d\varphi \\
 & = \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\cos\left\lbrack \tan\left( \varphi - \frac{\pi}{4} \right) \right\rbrack\frac{1}{2\cos^{2}\left( \varphi - \frac{\pi}{4} \right)}d\left( \varphi - \frac{\pi}{4} \right) \\
 & = \frac{1}{4}\int_{0}^{\frac{\pi}{2}}\cos\left\lbrack \tan\left( \varphi - \frac{\pi}{4} \right) \right\rbrack d\tan\left( \varphi - \frac{\pi}{4} \right) \\
 & = \frac{1}{4}\sin\left\lbrack \tan\left( \varphi - \frac{\pi}{4} \right) \right\rbrack_{0}^{\frac{\pi}{2}} = \frac{1}{2}\sin 1.
\end{aligned}
$$
- $$
\begin{matrix}
I = \iint_{D'}^{}\cos\frac{u}{v}|J|dudv = \frac{1}{2}\int_{0}^{1}dv\int_{- v}^{v}\cos\frac{u}{v}du \\
 = \frac{1}{2}\int_{0}^{1}2\sin 1 \cdot vdv = \frac{1}{2}\sin 1.
\end{matrix}
$$
- $\iint_{D}^{}f(x,y)dxdy = \iint_{D'}^{}f\lbrack x(u,v),y(u,v)\rbrack|J(u,v)|dudv.$
- $L(\rho) = 2\delta\theta = 2\delta\arccos\left( \frac{r^{2} - \rho^{2} - \delta^{2}}{2\rho\delta} \right)$
- $$
\begin{matrix}
a = \lim_{\delta \rightarrow 0^{+}}\frac{1}{\delta^{2}}\int_{0}^{2\pi}{\int_{0}^{r}L}(\rho)\rho d\rho d\varphi \\
 = \lim_{\delta \rightarrow 0^{+}}\frac{1}{\delta^{2}}\int_{0}^{2\pi}{\int_{r - \delta}^{r}2}\delta\rho\arccos\left( \frac{r^{2} - \rho^{2} - \delta^{2}}{2\rho\delta} \right)d\rho d\varphi \\
 = \lim_{\delta \rightarrow 0^{+}}\frac{4\pi}{\delta}\int_{r - \delta}^{r}\rho\arccos\left( \frac{r^{2} - \rho^{2} - \delta^{2}}{2\rho\delta} \right)d\rho
\end{matrix}
$$
- $a = \lim_{\delta \rightarrow 0^{+}}4\pi\int_{0}^{1}(r - \delta u)\arccos\left( \frac{2ur - \delta\left( 1 + u^{2} \right)}{2(r - \delta u)} \right)du$
- $$
\begin{matrix}
a = 4\pi\int_{0}^{1}\lim_{\delta \rightarrow 0^{+}}(r - \delta u)\arccos\left( \frac{2ur - \delta(1 + u^{2})}{2(r - \delta u)} \right)du = 4\pi\int_{0}^{1}r\arccos udu \\
 = 4\pi r\lbrack u\arccos u\rbrack|_{0}^{1} + 4\pi r\int_{0}^{1}\frac{udu}{\sqrt{1 - u^{2}}} = 0 + 4\pi r\lbrack - \sqrt{1 - u^{2}}\rbrack|_{0}^{1} = 4\pi r.
\end{matrix}
$$
- $$
\begin{matrix}
2x_{0}(x - x_{0}) + 2y_{0}(y - y_{0}) - (z - z_{0}) = 0 \\
z = 2x_{0}x + 2y_{0}y + (2 - z_{0})
\end{matrix}
$$
- $V = \iint_{D}^{}\left\lbrack \left( 1 + x^{2} + y^{2} \right) - \left( 2x_{0}x + 2y_{0}y + 2 - z_{0} \right) \right\rbrack dxdy,\text{其中}D:(x - 1)^{2} + y^{2} \leq 1.$
- $V = \frac{5}{2}\pi - \lbrack 2\pi x_{0} + (2 - z_{0})\pi\rbrack$
- $L(x,y,z,\lambda) = \frac{5}{2}\pi - \lbrack 2\pi x + (2 - z)\pi\rbrack + \lambda\lbrack 1 + x^{2} + y^{2} - z\rbrack$
- $\mathbf{n} = (2x,2y, - 1) \mid_{(1,0,2)} = (2,0, - 1)$
- $2 \cdot (x - 1) + 0 \cdot (y - 0) - 1 \cdot (z - 2) = 0,\text{即}z = 2x$
- $V = \iint_{D}^{}\left\lbrack \left( 1 + x^{2} + y^{2} \right) - 2x \right\rbrack dxdy = \frac{\pi}{2},\text{其中}D:(x - 1)^{2} + y^{2} \leq 1.$
- $\rho_{1}^{2} = \frac{a^{2}}{\cos 2\varphi},\rho_{2}^{2} = \frac{2b^{2}}{\sin 2\varphi},\rho_{3}^{2} = \frac{- a^{2}}{\cos 2\varphi}$
- $$
\begin{matrix}
V = 4\iint_{D}^{}\frac{1}{c}(x^{2} + y^{2})dxdy \\
 = \frac{4}{c}\int_{0}^{\alpha}d\varphi\int_{0}^{\rho_{1}(\varphi)}\rho^{3}d\rho + \frac{4}{c}\int_{\alpha}^{\beta}d\varphi\int_{0}^{\rho_{2}(\varphi)}\frac{1}{c}\rho^{3}d\rho + \frac{4}{c}\int_{\beta}^{\frac{\pi}{2}}d\varphi\int_{0}^{\rho_{3}(\varphi)}\frac{1}{c}\rho^{3}d\rho \\
 = \frac{1}{c}\int_{0}^{\alpha}\frac{a^{4}}{\cos^{2}2\varphi}d\varphi + \frac{1}{c}\int_{\alpha}^{\beta}\frac{4b^{4}}{\sin^{2}2\varphi}d\varphi + \frac{1}{c}\int_{\beta}^{\frac{\pi}{2}}\frac{a^{4}}{\cos^{2}2\varphi}d\varphi
\end{matrix}
$$

## 二级结论与解题套路
- 注意到 $\left( \rho - \sqrt{2}\cos\theta \right)\rho^{2}$ 在 $D_{1} \smallsetminus D_{3},D_{2},D_{3}$ 的符号分别为负，正，正，则
- 解 方法1 画出区域D如图5.7(a)所示. 直线 $x + y = 1$ 的极坐标方程为 $\rho = \frac{1}{\cos\varphi + \sin\varphi}$ 如图，则
- 方法2 令 $u = x - y,\nu = x + y$ ，则 $x = \frac{u + \nu}{2},y = \frac{\nu - u}{2}$ . 在该变换 \$\\operatorname { \\mathrm { \~ \\text F \~ } }\$ ，直线 $x = 0$ $y = 0$ $x + y = 1$
- 评注 （1）二重积分的换元公式：
- 当 $r - \delta < \rho \leq r$ 时，对 $\bigtriangleup OPQ$ （如图5.8(b)所示），由余弦定理知
- 解 方法 1 抛物面 $z = 1 + x^{2} + y^{2}$ 2 的法向量为 $\mathbf{\eta} = (2x,2y, - 1)$ ，设切点为 $(x_{0},y_{0},z_{0})$ ，则切平面方程为
- 方法2 由图5.9来看，由图形的几何特性知，要使所求的体积达到最小，切点只能是圆柱的中心线 $\left\{ \begin{matrix}

## 典型例题一句话思路索引 (书名 | 章节)
- 例9 计算积分 $\iint_{D}^{}{cos}\frac{x - y}{x + y}d\sigma,$ ，其中 $D = \{(x,y)|x + y \leq 1,x \geq 0,y \geq 0\}$ — 方法1 画出区域D如图5.7(a)所示. 直线 $x + y = 1$ 的极坐标方程为 $\rho = \frac{1}{\cos\varphi + \sin\varphi}$ 如图，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例 10 设D 是半径为 r 的一个圆所围成的平面区域 — 取已知圆圆心为原点，设点 $(x,y) \in D$ 的极坐标为 $(\rho,\varphi)$ ，则 $l(x,y) = L(\rho)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例11 求抛物面 $z = 1 + x^{2} + y^{2}$ 的一个切平面，使得它与该抛物面及圆柱面 $(x - 1)^{2} + y^{2} = 1$ 围成的体积最小 — 方法 1 抛物面 $z = 1 + x^{2} + y^{2}$ 2 的法向量为 $\mathbf{\eta} = (2x,2y, - 1)$ ，设切点为 $(x_{0},y_{0},z_{0})$ ，则切平面方程为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例12 求由曲面 $x^{2} + y^{2} = cz,x^{2} - y^{2} = \pm a^{2},xy = \pm b^{2}$ 和 $z = 0$ 围成区域的体积（其中 $a,b,c$ 为正实数） — 由所给曲面的对称性可知，所求体积是第一卦限中体积的四倍. 第一卦限中立体在 $xOy$ 面的投影区域D由曲线 $x^{2} - y^{2} = \pm a^{2},xy = b^{2}$ 及两坐标轴所围成（如图5.10所示），记其中区域 $OABO$ 为 $D_{1}$ ，$\angle AOB$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例13 求曲线 $y^{2} = x$ 与直线 $x = 1$ 围成的均匀薄板关于通过原点的任一直线的转动惯量，并讨论该转动惯量在何种情况下取得最大值、最小值？ — 设薄板的密度为1，过原点的直线为 $l:\ y = kx\quad(0 \leq k < + \infty)$ . 薄片上任一点 $(x,y)$ 到该直线l的距离为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]
- 例14 一块均匀的平面薄板以任意方式沉侵在液体中，试证薄板一侧所受液体的侧压力等于当此薄板水平放在和它的质心同样深度时，板上液柱的重量 — 薄板一侧所受液体的侧压力等于当此薄板水平放在和它的质心同样深度时，板上液柱的重量. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第5章 多元数量值函数积分学]

---
*字符数: 11672 | 切片: puheping_vol1_ch006_p2*
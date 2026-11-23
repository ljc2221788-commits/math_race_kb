# 卡片: puheping_vol2_ch001_p10
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第6章 多元向量值函数积分学
卷/分册: vol2 | 片段: _p10
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId100.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId103.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
3. D:\math_race_kb\work_02_pu_zhidao\media/media/rId106.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
4. D:\math_race_kb\work_02_pu_zhidao\media/media/rId109.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $f^{''}(x) + f(x) = 0,$
- $f(x) = C_{1}\left( \cos x + \frac{1 + \sin 1}{\cos 1}\sin x \right)$
- $y = e^{r_{1}x}\left( \int e^{- r_{1}x}\left( e^{r_{2}x}\int e^{- r_{2}x}f(x)dx + C_{1} \right)dx + C_{2} \right)$
- $(y' - r_{1}y)' - r_{2}(y' - r_{1}y) = f(x)$
- $u' - r_{2}u = f(x)$
- $u = e^{r_{2}x}\left( \int e^{- r_{2}x}f(x)dx + C_{1} \right)$
- $y' - r_{1}y = e^{r_{2}x}\left( \int e^{- r_{2}x}f(x)dx + C_{1} \right)$
- $y = e^{r_{1}x}\left( \int e^{- r_{1}x}\left( e^{r_{2}x}\int e^{- r_{2}x}f(x)dx + C_{1} \right)dx + C_{2} \right)$
- $\int\left\lbrack (2x^{4} - 1)\cos x + (8x^{3} - x^{2} - 1)\sin x \right\rbrack dx = F(x)\cos x + G(x)\sin x + C.$
- $\lbrack xy(x + y) - f(x)y\rbrack dx + \lbrack f'(x) + x^{2}y\rbrack dy = 0$
- $$
\left\{ \begin{matrix}
\frac{dx}{dt} = 1 \\
x(0) = 0
\end{matrix},\quad\left\{ \begin{matrix}
\frac{dy}{dt} = \frac{1}{12}, \\
y(0) = 5
\end{matrix} \right.\  \right.\
$$
- $\int_{0}^{t}f^{2}(x)dx = \int_{0}^{t}f(x)\sqrt{1 + \left\lbrack f'(x) \right\rbrack^{2}}dx$
- $\alpha = \theta + \varphi \Rightarrow \tan\alpha = \tan(\theta + \varphi) = \frac{\tan\theta + \tan\varphi}{1 - \tan\theta \cdot \tan\varphi}$
- $\frac{\left| y^{''} \right|}{\sqrt{\left( 1 + y^{2} \right)^{3}}} = \frac{1}{\sqrt{\left( yy' \right)^{2} + y^{2}}}$
- $$
\left\{ \begin{matrix}
yy^{''} = 1 + (y')^{2} \\
y(1) = 1,\quad y'(1) = 0
\end{matrix} \right.\
$$
- $\int_{0}^{x}\sqrt{1 + y^{'2}}dx/v_{0}t = v_{1}/v_{0}$
- $- x\frac{dy}{dx} = \frac{v_{0}}{v_{1}}\int_{0}^{x}\sqrt{1 + y^{'2}}dx - y$
- $xy^{''} + \frac{v_{0}}{v_{1}}\sqrt{1 + \left( y' \right)^{2}} = 0$
- $\lim_{x \rightarrow 0^{-}}y(x) = \lim_{x \rightarrow 0^{-}} - \frac{x_{0}}{2}\left\lbrack \frac{1}{k - 1}\left( \frac{x_{0}}{x} \right)^{k - 1} + \frac{1}{k + 1}\left( \frac{x}{x_{0}} \right)^{k + 1} - \frac{2k}{k^{2} - 1} \right\rbrack = \frac{x_{0}k}{k^{2} - 1}$
- $\frac{dx}{dt} = v_{2} - \frac{v_{1}x}{\sqrt{x^{2} + (a - y)^{2}}},\frac{dy}{dt} = \frac{v_{1}(a - y)}{\sqrt{x^{2} + (a - y)^{2}}}.$

## 二级结论与解题套路
- 13. 微分学中的一个错误结论是: $(fg)' = f'g'$ . 如果 $f(x) = e^{x^{2}}$ , 是否存在一个开区间 $(a,b)$ 和定义在 $(a,b)$ 上的非零函数 $g$ 使得这个错误的乘积对于 $(a,b)$ 中的 $x$ 是对的.
- ## (2) 列方程常用的方法
- 自然界中许多现象所满足的规律可通过变量的微元之间的关系来描述. 对这类问题我们不能直接找到变量之间或变量与导数的关系式，但我们可以通过对变量的局部线性近似(均匀化)，并利用已知的规律建立这些微元之间的关系，然后通过取极限或在任意区间上作积分的方法来建立微分方程.
- 评注 曲线 $y = f(x)$ 的曲率公式为 $\kappa = \frac{|y''|}{\sqrt{(1 + y'^{2})^{3}}}$ .

## 典型例题一句话思路索引 (书名 | 章节)
- 例 35 设 $f(x)$ 二阶可导且 $f'(x) = f(1 - x)$ ，求 $f(x)$ — 在题设方程的两端求导可得 $f''(x) = - f'(1 - x) = - f(x)$ ，得到微分方程 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 36 设二阶常系数线性非齐次方程为 $y'' + py' + qy = f(x)$ ，其中 p, q 为常数 — 明：该方程的通解为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 1 在 13 时到 14 时的什么时间，一个时钟的分针恰好与时针重合 — 将圆周角 60 等分，设每份为一个单位，又设 t (min) 时刻分针与时针分别位于 x(t) 和 y(t) 处，由于初始时间为 13 时，分针与时针的速度分别为 1（单位/min）与 5/60（单位/min），故有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 2 设 $f(x)$ 是区间 $\lbrack 0, + \infty)$ 上具有连续导数的单调增加函数，且 $f(0) = 1$ ，对任意的 $t \in \lbrack 0, + \infty)$ ，直线 x=0, x=t，曲线 $y = f(x)$ 以及 x 轴所围成的曲边梯形绕 x 轴旋转一周生成一旋转体，若该旋转体的侧面积在数值上等于其体积的 2 倍，求 $f(x)$ 的表达式 — 旋转体的体积 $V = \pi\int_{0}^{t}f^{2}(x)\, dx$ ，侧面积 $S = 2\pi\int_{0}^{t}f(x)\sqrt{1 + \lbrack f'(x)\rbrack^{2}}\, dx$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例3 求一曲线,使其上每一点的向径与切线的夹角等于切线斜角的 $\frac{1}{3}$ — 设曲线的极坐标方程为 $\rho = \rho(\theta)$ ， $\varphi$ 表示曲线上点 $(\rho,\theta)$ 处极径与曲线切线的夹角，切线的斜角为 $\alpha$ （如图 7.1 所示），则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 4 在上半平面求一条向上凹的曲线，其上任一点 $P(x,y)$ 处的曲率等于此曲线在该点的法线段 PQ 长度的倒数（Q 是法线与 x 轴的交点），且曲线在点 $(1,1)$ 处的切线与 x 轴平行 — 设曲线方程为 $y = f(x)$ ，则它在点 P 处的法线方程为 $Y - y = - \frac{1}{y'}(X - x)$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 5 一小船 A 从原点出发，以匀速 $v_{0}$ 沿 y 轴正向行驶 — （1）设小船 B 的轨迹线为 $y = y(x)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 6 如图 7 — 如图建立坐标系，则 B 点的坐标为 $(0,a)$ ，设在时刻 t 船的位置为 $P(x,y)$ ，船实际速度 v 是 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 7 有一个直径 3 寸水平放置的圆盘，正在按每分钟四周旋转 — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]

---
*字符数: 11791 | 切片: puheping_vol2_ch001_p10*
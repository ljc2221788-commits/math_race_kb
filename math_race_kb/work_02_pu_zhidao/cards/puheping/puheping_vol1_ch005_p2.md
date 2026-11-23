# 卡片: puheping_vol1_ch005_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第4章 多元函数微分学
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId106.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId110.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $l + m = 0$
- $\mathbf{s} \cdot \mathbf{n} = 3l - 2m + n = 0$
- $\frac{x - 2}{- 1} = \frac{y + 1}{1} = \frac{z - 3}{5}.$
- $\overrightarrow{MN} \cdot \mathbf{n} = 0,\text{即}3(t - 1) - 2(1 - t) + (t - 5) = 0.$
- $\cos\alpha = \frac{2}{\sqrt{14}},\quad\cos\beta = \frac{3}{\sqrt{14}},\quad\cos\gamma = \frac{1}{\sqrt{14}}$
- $\left. \ \frac{\partial u}{\partial\mathbf{n}} \right|_{P} = \left( \frac{\partial u}{\partial x}\cos\alpha + \frac{\partial u}{\partial y}\cos\beta + \frac{\partial u}{\partial z}\cos\gamma \right)|_{(1,1,1)} = \frac{1}{14}(6 \times 2 + 8 \times 3 - 14 \times 1) = \frac{11}{7}.$
- $\left. \parallel gradu \right.\parallel_{(1,1,1)} = \sqrt{\left( \frac{6}{\sqrt{14}} \right)^{2} + \left( \frac{8}{\sqrt{14}} \right)^{2} + ( - \sqrt{14})^{2}} = 2\sqrt{\frac{37}{7}}.$
- $\left. \ \frac{\partial f}{\partial l} \right|_{P} = \left( \frac{\partial f}{\partial x}\cos\alpha + \frac{\partial f}{\partial y}\cos\beta + \frac{\partial f}{\partial z}\cos\gamma \right)|_{P}$
- $$
f(x,y) = \left\{ \begin{matrix}
xy\sin\frac{1}{\sqrt{x^{2} + y^{2}}}, & x^{2} + y^{2} \neq 0 \\
0, & x^{2} + y^{2} = 0
\end{matrix}. \right.\
$$
- $\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{\rho \rightarrow 0}\rho^{2}\sin\theta\cos\theta \cdot \sin\frac{1}{\rho} = 0 = f(0,0)$
- $f_{x}(x,y) = y\sin\frac{1}{\sqrt{x^{2} + y^{2}}} - \frac{x^{2}y}{\sqrt{\left( x^{2} + y^{2} \right)^{3}}}\cos\frac{1}{\sqrt{x^{2} + y^{2}}},$
- $\lim_{(x,x) \rightarrow (0,0)}f_{x}(x,y) = \lim_{x \rightarrow 0}\left( x\sin\frac{1}{\sqrt{2}|x|} - \frac{x^{3}}{2\sqrt{2}|x|^{3}}\cos\frac{1}{\sqrt{2}|x|} \right),$
- $$
\begin{aligned}
\Delta f - (f_{x}(0,0) \cdot \Delta x + f_{y}(0,0) \cdot \Delta y) & = \Delta f = f(\Delta x,\Delta y) - f(0,0) \\
 & = \Delta x \cdot \Delta y \cdot \sin\frac{1}{\sqrt{(\Delta x)^{2} + (\Delta y)^{2}}} \\
 & \left| \Delta x \cdot \Delta y \cdot \sin\frac{1}{\sqrt{(\Delta x)^{2} + (\Delta y)^{2}}} \right| \leq \frac{1}{2}\lbrack(\Delta x)^{2} + (\Delta y)^{2}\rbrack = \frac{1}{2}\rho^{2} \\
 & \frac{\left| \Delta f - (f_{x}(0,0) \cdot \Delta x + f_{y}(0,0) \cdot \Delta y) \right|}{\rho} \leq \frac{1}{2}\rho \rightarrow 0(\rho \rightarrow 0).
\end{aligned}
$$
- $$
\begin{matrix}
 \Leftrightarrow \Delta z = f_{x}(x_{0},y_{0}) \cdot \Delta x + f_{y}(x_{0},y_{0}) \cdot \Delta y + o(\rho)\quad\left( \rho = \sqrt{(x - x_{0})^{2} + (y - y_{0})^{2}} \right) \\
 \Leftrightarrow \lim_{\rho \rightarrow 0}\frac{\Delta f - \left( f_{x}(x_{0},y_{0}) \cdot \Delta x + f_{y}(x_{0},y_{0}) \cdot \Delta y \right)}{\rho} = 0.
\end{matrix}
$$
- $f_{x}(0,0) = \lim_{x \rightarrow 0}\frac{f(x,0) - f(0,0)}{x - 0} = 0,\quad f_{y}(0,0) = \lim_{y \rightarrow 0}\frac{f(0,y) - f(0,0)}{y - 0} = 0.$
- $f_{x}(0,y) = \frac{\partial}{\partial x}\left( xy\frac{x^{2} - y^{2}}{x^{2} + y^{2}} \right)|_{x = 0} = \frac{y\left( x^{4} + 4x^{2}y^{2} - y^{4} \right)}{\left( x^{2} + y^{2} \right)^{2}}|_{x = 0} = - y,$
- $f_{y}(x,0) = \frac{\partial}{\partial y}\left( xy\frac{x^{2} - y^{2}}{x^{2} + y^{2}} \right)|_{y = 0} = \frac{x\left( x^{4} - 4x^{2}y^{2} - y^{4} \right)}{\left( x^{2} + y^{2} \right)^{2}}|_{y = 0} = x.$
- $$
\begin{matrix}
f_{xy}(0,0) = \lim_{y \rightarrow \infty}\frac{f_{x}(0,y) - f_{x}(0,0)}{y} = \lim_{y \rightarrow 0}\frac{- y}{y} = - 1, \\
f_{yx}(0,0) = \lim_{x \rightarrow 0}\frac{f_{y}(x,0) - f_{y}(0,0)}{x} = \lim_{x \rightarrow 0}\frac{x}{x} = 1.
\end{matrix}
$$
- $\frac{\partial u}{\partial x} = f'(x)g(y),\quad\frac{\partial u}{\partial y} = f(x)g'(y),\quad\frac{\partial^{2}u}{\partial x\partial y} = f'(x)g'(y)$
- $u\frac{\partial^{2}u}{\partial x\partial y} = f(x)g(y)f'(x)g'(y) = \frac{\partial u}{\partial x} \cdot \frac{\partial u}{\partial y}$

## 二级结论与解题套路
- 方法2 只需求得直线L与已知直线 $L_{1}$ 的交点.
- 方法3 直线 $L_{1}$ 的参数形式为 $\left\{ \begin{matrix}
- 评注 几何问题通常有多种解法；求直（曲）线与某平（曲）面的交点，用直（曲）线的参数式方程便于计算.
- 评注 （1）方向导数公式
- 评注 （1）全微分的概念：
- 评注 混合偏导数 $f_{xy}(x,y)$ 与 $f_{yx}(x,y)$ 不一定相等，但在它们的连续点处是相等的. 对高阶混合偏导数也有相应的结论.
- 分析 在单位圆周上 $f(x,y) = f(\cos\theta,\sin\theta)$ 为 $\theta \in \lbrack 0,2\pi\rbrack$ 的一元函数，只需在对应区间上应用罗尔中值定理.
- 证明 在单位圆周上 $f(x,y) = f(\cos\theta,\sin\theta),\theta \in \lbrack 0,2\pi\rbrack$ . 令 $F(\theta) = f(\cos\theta,\sin\theta)$ ，则 $F(\theta)$ 可导.且 $F(0) = F\left( \frac{\pi}{2} \right) = F(2\pi)$ ，由罗尔定理知 $\exists\xi \in \left
- 评注 关于二元函数的n阶泰勒公式有以下定理：
- 定理 设 $f(x,y) \in C^{(n + 1)}(U(x_{0},y_{0})),(x_{0} + h,y_{0} + k) \ggg \not{}U(x_{0},y_{0})$ 中任一点，则∃ $\theta \in (0,1)$ 使得
- 多元复合函数的偏导计算关键是要弄清楚函数的复合结构，按链式法则从外层到内层逐层计算；隐函数的偏导数可由公式计算，也可利用复合函数求导法则在方程两边对某一变量求偏导数（或求微分）再求解；对求由方程组所确定的隐函数的偏导数，最好采用方程两边求微分的方法求解

## 典型例题一句话思路索引 (书名 | 章节)
- 例3 设 n是曲面 $2x^{2} + 3y^{2} + z^{2} = 6$ 在点P(1, 1, 1)处指向外侧的法向量，求函数 $u = \frac{\sqrt{6x^{2} + 8y^{2}}}{z}$ 在点P 处沿方向n的方向导数 — $\mathbf{n} = (4x,6y,2z)|_{P} = 2(2,3,1)$ ，方向余弦为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 2 （1）中的方向导数用该公式计算就不正确 — 函数 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例4 试证函数 — 函数 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例5 设二元函数 $f(x,y) = \left\{ \begin{matrix} — 由偏导数的定义得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 6 设 $u(x,y)$ 有二阶连续偏导数， — 明 $u(x,y) = f(x)g(y)$ 的充分必要条件是 $u\frac{\partial^{2}u}{\partial x\partial y} = \frac{\partial u}{\partial x}$ $\frac{\partial u}{\partial y}\ (u \neq 0 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例7 设二元函数 $f(x,y)$ 有一阶连续偏导数，且 $f(0,1) = f(1,0)$ — 明：在单位圆周 $x^{2} + y^{2} = 1$ 上至少存在两个不同的点满足方程 $y \cdot \frac{\partial f}{\partial x} = x \cdot \frac{\partial f}{\partial y}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 8 设函数 $f(x,y,z)$ 有连续偏导数，且 $f(0,0,0) = 1$ ，当 $x^{2} + y^{2} + z^{2} \leq 9$ 时， $\left — 明在球体 $x^{2} + y^{2} + z^{2} \leq 9$ 上， $\left| f(x,y,z) \right| \leq 4$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 9 设 $f(x,y)$ 在点(1,1)处可微，且 $f(1,1) = 1,f_{x}(1,1) = 2,f_{\nu}(1,1) = 3,\varphi(x) = f(x,f(x,x))$ , 求$\left — $$\frac{d\lbrack\varphi^{3}(x)\rbrack}{dx} = 3\varphi^{2}(x)\varphi'(x).$$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 10 设 $f(u,\nu)$ 有一阶连续偏导数， $z = f(x^{2} - y^{2},\cos xy),x = r\cos\theta,y = r\sin\theta — 明. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]

---
*字符数: 11778 | 切片: puheping_vol1_ch005_p2*
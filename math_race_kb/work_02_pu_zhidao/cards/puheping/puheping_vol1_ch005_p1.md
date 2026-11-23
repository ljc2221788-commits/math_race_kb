# 卡片: puheping_vol1_ch005_p1
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第4章 多元函数微分学
卷/分册: vol1 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId101.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\left| g(u) - g(v) \right| \leq \frac{(u - v)^{2}}{4}.$
- $0 \leq \left| \frac{x^{2}y^{2}}{x^{2} + y^{2}} \right| \leq \frac{x^{2} + y^{2}}{4} \rightarrow 0(x \rightarrow 0,y \rightarrow 0)$
- $\lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}(x^{2} + y^{2})^{x^{2}y^{2}} = \lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\lbrack(x^{2} + y^{2})^{x^{2} + y^{2}}\rbrack^{\frac{x^{2}y^{2}}{x^{2} + y^{2}}} = 1$
- $\lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}f(x,y) = \lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\frac{\sin(x^{2}y)}{x^{2} + y^{2}} = \lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\frac{\sin(x^{2}y)}{x^{2}y} \cdot \frac{x^{2}y}{x^{2} + y^{2}},$
- $\lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\frac{\sin(x^{2}y)}{x^{2}y}\overset{u = x^{2}y}{= = =}\lim_{u \rightarrow 0}\frac{\sin u}{u} = 1,\quad\left| \frac{x^{2}y}{x^{2} + y^{2}} \right| \leq \frac{1}{2}|x|\overset{x \rightarrow 0}{\rightarrow}0,$
- $\lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\frac{\sin(x^{2}y)}{x^{2} + y^{2}} = \lim_{\rho \rightarrow 0}\frac{\sin(\rho^{3}\cos^{2}\theta\sin\theta)}{\rho^{2}} = \lim_{\rho \rightarrow 0}\frac{\rho^{3}\cos^{2}\theta\sin\theta}{\rho^{2}} = 0$
- $\lim_{t \rightarrow 0}f(t\cos\alpha,t\sin\alpha) = \lim_{t \rightarrow 0}\frac{t\cos^{2}\alpha\sin\alpha}{t^{2}\cos^{4}\alpha + \sin^{2}\alpha} = 0 = f(0,0)$
- $\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{\rho \rightarrow 0}\frac{\rho\cos^{2}\theta\sin\theta}{\rho^{2}\cos^{4}\theta + \sin^{2}\theta}$
- $\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{\rho \rightarrow 0}\frac{k\sin^{2}\theta}{k^{2}\sin^{2}\theta + \sin^{2}\theta} = \frac{k}{k^{2} + 1}$
- $\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{(x,y) \rightarrow (0,0)}\frac{x + y}{x^{2} + y^{2}} = \lim_{x \rightarrow 0}\frac{2x}{2x^{2}} = \lim_{x \rightarrow 0}\frac{1}{x}$
- $\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{x \rightarrow 0}\frac{x^{2}(1 + k)^{2}}{x^{2}\left( 1 + k^{2} \right)} = \frac{(1 + k)^{2}}{1 + k^{2}}$
- $\mid f(x,y) \mid = \frac{\mid x + y \mid^{n}}{x^{2} + y^{2}} = \mid x + y \mid^{n - 2}\frac{(x + y)^{2}}{x^{2} + y^{2}} \leq 2 \mid x + y \mid^{n - 2} \rightarrow 0((x,y) \rightarrow (0,0))$
- $z = - x\sin y - \frac{1}{y}\ln|1 - xy| + \varphi(y),$
- $- \sin y - \frac{1}{y}\ln|1 - y| + \varphi(y) = \sin y$
- $\varphi(y) = 2\sin y + \frac{1}{y}\ln|1 - y|,$
- $f(x,y) = (2 - x)\sin y + \frac{1}{y}\ln\left| \frac{1 - y}{1 - xy} \right|.$
- $\lim_{\substack{x \rightarrow 1 \\ y \rightarrow 1}}\ln\left| \frac{1 - y}{1 - xy} \right| = \lim_{y \rightarrow 1}\ln\left| \frac{1 - y}{1 - y^{k + 1}} \right| = \lim_{y \rightarrow 1}\ln\left| \frac{1}{y^{k} + y^{k - 1} + \cdots + y + 1} \right| = \ln\frac{1}{k + 1}$
- $\lim_{n \rightarrow \infty}\left\lbrack \frac{f(0,y + \frac{1}{n})}{f(0,y)} \right\rbrack^{n} = \lim_{n \rightarrow \infty}\left\lbrack 1 + \frac{f(0,y + \frac{1}{n}) - f(0,y)}{f(0,y)} \right\rbrack^{n} = e^{\lim_{n \rightarrow \infty}\frac{f(0,y + \frac{1}{n}) - f(0,y)}{\frac{1}{n}f(0,y)}} = e^{\frac{f_{y}(0,y)}{f(0,y)}}$
- $e^{\frac{f_{y}(0,y)}{f(0,y)}} = e^{\cot y},\text{即}\frac{f_{y}(0,y)}{f(0,y)} = \cot y$
- $\ln f(0,y) = \ln\sin y + \ln C,\text{即}f(0,y) = C\sin y.$

## 二级结论与解题套路
- 多元函数的极限是多元函数微分学的基础. 高等数学讨论了二元函数的极限（二重极限）. 二重极限保持了一元函数极限的很多良好性质，如唯一性、局部有界性、局部保号性、夹逼性质、四则运算性质与复合运算性质等. 但由于平面上点趋于某定点的方式的多样性，又使得二重极限较一元函数的极限更为复杂. 学习中要掌握求二重极限的一些常用方法，以及判定极限不存在的方法
- 解 方法 $\text{ 1 }\overset{\because}{=}\lbrack(x,y) \neq (0,0)$ 时， $f(x,y) = \frac{\sin(x^{2}y)}{x^{2} + y^{2}}$ 是初等函数，在其定义区域内处处连续.
- 方法2 取极坐标 $x = \rho\cos\theta,\ y = \rho\sin\theta$ ，则 $(x,y) \rightarrow (0,0)\mathbb{H},$ ，有 $\rho \rightarrow 0$ . 则
- 评注 当极限式中有 $x^{2} + y^{2}$ 的因子时，用极坐标代换求极限是比较方便的，读者可考虑对例2中的极限用极坐标代换.
- 计算二重极限的常用方法有：
- （3）利用极限的四则运算性质、无穷小的性质；
- 评注 极限 $\lim_{t \rightarrow 0}f(t\cos\alpha,t\sin\alpha)$ 与 $\lim_{(x,y) \rightarrow (0,0)}f(x,y)$ 的极坐标代换 $\lim_{\rho \rightarrow 0}f(\rho\cos\theta,\rho\sin\theta)$ 是两个不同的极限，计算中不要产生混淆. 前者中的α是与变量t 无关的常数，极限是一元函数的极限；极坐标中的 $
- 评注 （1）否定一个极限存在的常用方法是：
- 本节主要讨论多元函数偏导数、方向导数及全微分的概念与计算. 由于这些概念是一元函数相关概念的推广，所以在处理方式与计算方法上都有很多相似之处，学习中要善于类比、归纳，要善于将多元问题转化为一元问题去解决. 另一方面，由于变量个数的增加使得多元函数的变化规律较一元函数更为复杂，在研究上也更为困难，一元函数中的某些性质在多元函数中也不再保持（如与单调性相关的命题；函数的连续、偏导数存在、可微之间的关系等），学习中要注意这些相异性. 要掌握定
- （2）求直线L方程的方法有多种，关键是要求得L的方向向量或与已知直线 $L_{1}$ 的交点.
- （2）方法 1 设L 的方向向量为 $\mathbf{s} = (l,m,n)$ ，则由L 过点M(2, 1,3)- 及与直线 $L_{1}$ 相交知向量$\overrightarrow{M_{0}M},s_{1},s$ 共面（其中 $M_{0}(1,0, - 2) \in L_{1},s_{1} = (1, - 1,1)$ 是 $L_{1}$ 的方向向量），于是有

## 典型例题一句话思路索引 (书名 | 章节)
- 例1 求对任意 $x,y \in \mathbf{R}$ ，满足条件 $\left| f(x + y) - f(x - y) - y \right| \leq y^{2}$ 的函数 f — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例2 求极限 \$\\operatorname\* { l i m } \_ { x \\to 0 \\atop y \\to 0 } ( x \^ { 2 } + y \^ { 2 } ) \^ { x \^ { 2 } y \^ { 2 } }\$ — 由于 $0 \leq \mid xy \mid \leq \frac{x^{2} + y^{2}}{2}$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例3 讨论函数的连续性 $f(x,y) = \left\{ \begin{matrix} — 方法 $\text{ 1 }\overset{\because}{=}\lbrack(x,y) \neq (0,0)$ 时， $f(x,y) = \frac{\sin(x^{2}y)}{x^{2} + y^{2}}$ 是初等函数，在其定义区域内处处连续. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例2 中的极限用极坐标代换 — 明当 ( , )x y 沿过点 (0,0) 的每一条射线$\left\{ \begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 4 设函数 $f(x,y) = \left\{ \begin{matrix} — 明当 ( , )x y 沿过点 (0,0) 的每一条射线$\left\{ \begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例5 设二元函数 $f(x,y) = \left\{ \begin{matrix} — 当n=1时，沿直线 $y = x \rightarrow 0$ ，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 6 设 $z = f(x,y)$ 满足 $\frac{\partial z}{\partial x} = - \sin y + \frac{1}{1 - xy}$ ，且有 $f(1,y) = \sin y$ ，讨论 f( , )x y 在点(1,1)的连续性 — $f(1,1) = \sin 1$ ，当 $(x,y) \neq (1,1)$ 时，由 $\frac{\partial z}{\partial x} = - \sin y + \frac{1}{1 - xy}$ 对 求积分得x [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例1 设函数 $f(x,y)$ 可微， $\frac{\partial f}{\partial x} = - f(x,y) — 微分方程即可求得函数f( , )x y . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 2 设 $f(x,y) = \left\{ \begin{matrix} — （1）设过原点方向向量为l的射线为Γ，( cos , sin )r rα α 是Γ上的任一点，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]

---
*字符数: 11616 | 切片: puheping_vol1_ch005_p1*
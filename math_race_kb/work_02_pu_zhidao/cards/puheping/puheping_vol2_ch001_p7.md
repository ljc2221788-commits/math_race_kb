# 卡片: puheping_vol2_ch001_p7
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第6章 多元向量值函数积分学
卷/分册: vol2 | 片段: _p7
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $u' = \frac{u}{x} + e^{\frac{u}{x}}\quad(\text{齐次方程})$
- $- e^{- v} = \ln|x| + C,\text{即} - e^{\frac{x^{2} + y^{2}}{x}} = \ln|x| + C$
- $\frac{dz}{dx} = \frac{x - 2z + 3}{2x - 4z - 3}$
- $\frac{1}{2} - \frac{1}{2} \cdot \frac{du}{dx} = \frac{u + 3}{2u - 3},\text{即}(3 - 2u)du = 9dx$
- $3(x - 2\sin y) - (x - 2\sin y)^{2} = 9x + C.$
- $$
\begin{matrix}
\int_{(0,0)}^{(x,y)}(x - 2\sin y + 3)dx - (2x - 4\sin y - 3)\cos ydy \\
 = \int_{0}^{x}(x + 3)dx - \int_{0}^{y}(2x - 4\sin y - 3)\cos ydy \\
 = \frac{1}{2}x^{2} + 3x - 2x\sin y + 2\sin^{2}y + 3\sin y \\
\frac{1}{2}x^{2} + 3x - 2x\sin y + 2\sin^{2}y + 3\sin y = C
\end{matrix}
$$
- $f'(0) = \lim_{\Delta x \rightarrow 0}\frac{f(0 + \Delta x) - f(0)}{\Delta x} = \lim_{\Delta x \rightarrow 0}\frac{f(\Delta x)}{\Delta x} = 1$
- $$
\begin{aligned}
f'(x) & = \lim_{y \rightarrow 0}\frac{f(x + y) - f(x)}{y} = \lim_{y \rightarrow 0}\frac{e^{y}f(x) + e^{x}f(y) - f(x)}{y} \\
 & = \lim_{y \rightarrow 0}\left\lbrack e^{x} \cdot \frac{f(y)}{y} + f(x) \cdot \frac{e^{y} - 1}{y} \right\rbrack = e^{x} + f(x)
\end{aligned}
$$
- $f'(x) - f(x) = e^{x}$
- $f(x) = e^{\int dx}\left\lbrack \int e^{x}e^{- \int dx}dx + C \right\rbrack = e^{x}\lbrack x + C\rbrack$
- $x = e^{\ln\cos y}\left\lbrack \int\sin 2y \cdot e^{- \ln\cos y}dy + C \right\rbrack = \cos y\lbrack C - 2\cos y\rbrack$
- $f'(x) = e^{x} + e^{x}\int_{0}^{x}\lbrack f(t)\rbrack^{2}dt + e^{x}\lbrack f(x)\rbrack^{2}$
- $\frac{f'(x)}{f^{2}(x)} - \frac{1}{f(x)} = e^{x}$
- $$
\begin{aligned}
F'(x) & = f'(x)g(x) + f(x)g'(x) = g^{2}(x) + f^{2}(x) \\
 & = \lbrack f(x) + g(x)\rbrack^{2} - 2f(x)g(x) = (2e^{x})^{2} - 2F(x)
\end{aligned}
$$
- $F'(x) + 2F(x) = 4e^{2x}$
- $F(x) = e^{- \int 2dx}\left\lbrack \int 4e^{2x} \cdot e^{\int 2dx}dx + C \right\rbrack = e^{2x} + Ce^{- 2x}$
- $e^{x}y = \int_{- \infty}^{x}e^{t}f(t)dt,\text{即}y = e^{- x}\int_{- \infty}^{x}e^{t}f(t)dt$
- $y = e^{- x}\left\lbrack \int_{0}^{x}e^{t}f(t)dt + C \right\rbrack$
- $|y(x)| \leq e^{- x}\left\lbrack \int_{0}^{x}e^{t}Mdt + |C| \right\rbrack = e^{- x}\left( M\left( e^{x} - 1 \right) + |C| \right) \leq M + |C|(\text{有界})$
- $\lim_{x \rightarrow - \infty}y(x) = \lim_{x \rightarrow - \infty}e^{- x}\left\lbrack \int_{0}^{x}e^{t}f(t)dt + C \right\rbrack = \infty$

## 二级结论与解题套路
- 评注 作变量代换将方程转化为已知类型的方程是解微分方程常用的手段. 如何做变换没有固定的方法, 只能多观察, 根据方程的特点做出判断. 当然不是所有一阶方程都能做到有效的转化.
- 解 方法1 凑微分，方程为 $(x - 2\sin y + 3)dx - (2x - 4\sin y - 3)d(\sin y) = 0$
- 方法2 记 $P = x - 2\sin y + 3,Q = - (2x - 4\sin y - 3)\cos y$ ，有 $\frac{\partial P}{\partial y} = - 2\cos y = \frac{\partial Q}{\partial x}$ ，所以原方程是全微分方程。作曲线积分
- 评注（1）对应于方程①的一般形式方程为 $\frac{dy}{dx} = f\left( \frac{a_{1}x + b_{1}y + c_{1}}{a_{2}x + b_{2}y + c_{2}} \right)$ （ $c_{1}$ ， $c_{2}$ 不全为0），其求解方法为：
- 评注 一阶线性微分方程 $y' + p(x)y = q(x)$ 的求解有以下三种常见的方法:
- 评注 一阶微分方程中 $x,y$ 的地位是对等的，有时将 $x$ 视为 $y$ 的函数，则方程可变成已知的类型.
- 分析 积分方程，两边求导化为微分方程. 同时要注意利用方程确定定解条件.
- 评注（1）伯努利（Bernoulli）方程 $\frac{dy}{dx} + p(x)y = q(x)y^{n}(n \neq 0,1)$ 的求解方法是：方程两边除以 $y^{n}$ ，凑微分得 $\frac{1}{1 - n} \cdot \frac{dy^{1 - n}}{dx} + p(x)y^{1 - n} = q(x)$ ，这是关于 $y^{1 - n}$ 的一阶线性微分方程.
- 证明 （1）方法 1 设 $y(x)$ 是所给方程的有界解. 方程两边乘以积分因子 $e^{\int dx} = e^{x}$ ，得 $(e^{x}y)' = e^{x}f(x)$ .
- 由于 $\int_{- \infty}^{0}e^{x}f(x)dx$ 收敛，将上式两边从 $- \infty$ 到 $x$ 积分，并注意到 $\lim_{x \rightarrow - \infty}(e^{x}y(x)) = 0$ ，得
- 方法 2 先求所给方程的通解，只能定出一个常数，使之成为 $( - \infty, + \infty)$ 上的有界解.
- 评注 这是求微分方程满足某种性质（如有界性、周期性等）的特解，不是初值问题. 解决这类问题常用的两种方法是:
- $1^{0}$ 先设出解具有这种性质，然后由方程导出这种解的表达式，再加以验证.
- 全微分方程求解有以下几种常见的方法:

## 典型例题一句话思路索引 (书名 | 章节)
- 例 5 求 — 微分方程 $(x - 2\sin y + 3)dx - (2x - 4\sin y - 3)\cos ydy = 0$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 11.  — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例6 设 $f(x)$ 在 $( - \infty, + \infty)$ 上有定义， $f'(0) = 1$ ，且对任何 $x,y \in ( - \infty, + \infty)$ 恒有 $f(x + y) = e^{y}f(x) + e^{x}f(y)$ ，求 $f(x)$ — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 7 求微分方程 $y' = \frac{\cos y}{\cos y\sin 2y - x\sin y}$ 的通 — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例8 设 $f(x)$ 为连续函数， — 方程 $f(x) = e^{x} + e^{x}\int_{0}^{x}\left\lbrack f(t) \right\rbrack^{2}dt.$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例9 设 $F(x) = f(x)g(x)$ ，其中函数 $f(x)$ ， $g(x)$ 在 $( - \infty, + \infty)$ 内满足条件： $f'(x) = g(x)$ ， $g'(x) = f(x)$ 且 $f(0) = 0$ ， $f(x) + g(x) = 2e^{x}$ ，求 $F(x)$ 的表达式 — 由已知，在 $F(x) = f(x)g(x)$ 两边求导数，得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例10 设 $f(x)$ 在 $( - \infty, + \infty)$ 连续且有界，又设 $\int_{- \infty}^{0}e^{x}f(x)dx$ 收敛 — （1）方程 $y' + y = f(x)$ 只有一个解在 $( - \infty, + \infty)$ 有界. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例11 已知方程 $(6y + x^{2}y^{2})dx + (8x + x^{3}y)dy = 0$ 的两边乘以 $y^{3}f(x)$ 后便成为全微分方程，试求出可导函数 $f(x)$ ，并 — 此微分方程. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 12 设 S 是以 L 为边界的光滑曲面，试求可微函数 $\varphi(x)$ 使曲面积分 — 以 L 为边界任作两个光滑曲面 $S_{1}$ ， $S_{2}$ ，它们的法向量指向同一侧，由题意有 $\iint_{S_{1}}^{} = \iint_{S_{2}}^{}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 13 设级数 $\frac{x^{4}}{2 \cdot 4} + \frac{x^{6}}{2 \cdot 4 \cdot 6} + \frac{x^{8}}{2 \cdot 4 \cdot 6 \cdot 8} + \cdots( - \infty < x < + \infty)$ 的和函数为 $S(x)$ — 方程可得 $S(x)$ 的表达式. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例14 考虑 $x$ 的两个可微的且不恒为零的函数，使得它们之商的导数等于它们的导数之商 — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]

---
*字符数: 11706 | 切片: puheping_vol2_ch001_p7*
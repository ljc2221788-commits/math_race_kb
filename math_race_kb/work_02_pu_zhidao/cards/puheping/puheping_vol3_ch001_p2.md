# 卡片: puheping_vol3_ch001_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId30.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\lim_{x \rightarrow 0}\frac{bx - \sin x}{\int_{a}^{x}\frac{\ln\left( 1 + t^{3} \right)}{t}dt} = \lim_{x \rightarrow + \infty}\lbrack f(x + 1) - f(x)\rbrack,$
- $$
\begin{aligned}
\lim_{t \rightarrow x}\frac{x}{\sin t - \sin x}\ln\frac{\sin t}{\sin x} & = \lim_{t \rightarrow x}\frac{x\left( \ln\frac{\sin t}{\sin x} \right)_{t}'}{(\sin t - \sin x)_{t}'} \\
 & = \lim_{t \rightarrow x}\frac{x\cos t}{\sin t \cdot \cos t} = \frac{x}{\sin x},
\end{aligned}
$$
- $f(x) = e^{\frac{x}{\sin x}}.f'(x) = e^{\frac{x}{\sin x}} \cdot \frac{\sin x - x\cos x}{\sin^{2}x},f'\left( \frac{\pi}{2} \right) = e^{\frac{\pi}{2}}.$
- $$
\begin{aligned}
\int_{- \frac{\pi}{2}}^{\frac{\pi}{2}}\frac{\cos x}{1 + f(x)}dx & = \int_{0}^{\frac{\pi}{2}}\left( \frac{1}{1 + f(x)} + \frac{1}{1 + f( - x)} \right)\cos xdx \\
 & = \int_{0}^{\frac{\pi}{2}}\left( \frac{1}{1 + f(x)} + \frac{1}{1 + \frac{1}{f(x)}} \right)\cos xdx = \int_{0}^{\frac{\pi}{2}}\cos xdx = 1
\end{aligned}
$$
- $$
\begin{matrix}
I = \iint_{D_{1}}^{}(x^{2} + y^{2})dxdy - \iint_{D_{2}}^{}(x^{2} + y^{2})dxdy \\
 = \int_{0}^{2}dy\int_{\frac{1}{2}y^{2}}^{2}(x^{2} + y^{2})dx - \int_{0}^{\pi/2}d\varphi\int_{0}^{2\cos\varphi}\rho^{3}d\rho = \frac{704}{105} - \frac{3}{4}\pi
\end{matrix}
$$
- $x_{1} + x_{2} - x_{3} = 0$
- $$
\mathbf{A} = \mathbf{P\Lambda}\mathbf{P}^{- 1} = \begin{pmatrix}
1 & 1 & 1 \\
1 & - 1 & 0 \\
 - 1 & 0 & 1
\end{pmatrix}\begin{pmatrix}
2 & & \\
 & - 1 & \\
 & & - 1
\end{pmatrix}\frac{1}{3}\begin{pmatrix}
1 & 1 & - 1 \\
1 & - 2 & - 1 \\
1 & 1 & 2
\end{pmatrix} = \begin{pmatrix}
0 & 1 & - 1 \\
1 & 0 & - 1 \\
 - 1 & - 1 & 0
\end{pmatrix}
$$
- $\mathbf{X}^{T}\mathbf{AX} = 2x_{1}x_{2} - 2x_{1}x_{3} - 2x_{2}x_{3}$
- $n(1 + x)^{n - 1} + n(n - 1)x(1 + x)^{n - 2} = \sum_{k = 1}^{n}C_{n}^{k}k^{2}x^{k - 1}$
- $\sum_{k = 1}^{n}C_{n}^{k}k^{2} = n(n + 1)2^{n - 2}$
- $\lim_{n \rightarrow \infty}\frac{2^{- n}}{n(n + 1)}\sum_{k = 1}^{n}C_{n}^{k} \cdot k^{2} = \lim_{n \rightarrow \infty}\frac{2^{- n}}{n(n + 1)}n(n + 1)2^{n - 2} = \frac{1}{4}$
- $c = \max_{- 1 \leq x \leq 1}f(x),\quad d = \max_{- 1 \leq x \leq 1}f(x).$
- $c = \min\left\{ f(0),f\left( e^{- \frac{3}{2}} \right),f( - 1),f(1) \right\} = \min\left\{ 0, - \frac{1}{2}e^{- 3},1,1 \right\} = - \frac{1}{2}e^{- 3}$
- $d = \max\left\{ f(0),f\left( e^{- \frac{3}{2}} \right),f( - 1),f(1) \right\} = \max\left\{ 0, - \frac{1}{2}e^{- 3},1,1 \right\} = 1$
- $$
|f(x)| = \left\{ \begin{matrix}
x^{2}, & - \frac{1}{2}e^{- 3} \leq x \leq 0 \\
 - x^{2}(1 + \ln x), & 0 < x \leq \frac{1}{e} \\
x^{2}(1 + \ln x), & \frac{1}{e} < x \leq 1
\end{matrix}. \right.\
$$
- $\int_{- \frac{1}{2}e^{- 3}}^{0}|f(x)|dx = \int_{- \frac{1}{2}e^{- 3}}^{0}x^{2}dx = \frac{1}{24e^{9}}$
- $$
\begin{aligned}
\int_{0}^{\frac{1}{e}}|f(x)|dx & = \int_{0}^{\frac{1}{e}} - x^{2}(1 + \ln x)dx = - \frac{1}{3}x^{3}\left( \frac{2}{3} + \ln x \right)|_{0}^{\frac{1}{e}} \\
 & = \frac{1}{9e^{3}} - \lim_{x \rightarrow 0^{+}}\left\lbrack - \frac{1}{3}x^{3}\left( \frac{2}{3} + \ln x \right) \right\rbrack = \frac{1}{9e^{3}}
\end{aligned}
$$

## 二级结论与解题套路
(待提炼: 本切片未检测到显式二级结论/解题套路)

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11792 | 切片: puheping_vol3_ch001_p2*
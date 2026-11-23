# 卡片: puheping_vol3_ch001_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\mathbf{A} + \mathbf{B} = \mathbf{P}\left\lbrack \begin{pmatrix}
\mathbf{I}_{r} & \mathbf{O} \\
\mathbf{O} & \mathbf{O}
\end{pmatrix} + \begin{pmatrix}
\mathbf{O} & \mathbf{O} \\
\mathbf{O} & \mathbf{I}_{k - r}
\end{pmatrix} \right\rbrack\mathbf{Q}
$$
- $k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + \ldots + k_{n - r}\mathbf{\alpha}_{n - r} + l_{1}\mathbf{\beta}_{1} + l_{2}\mathbf{\beta}_{2} + \ldots + l_{n - s}\mathbf{\beta}_{n - s} = 0.$
- $\gamma = k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + \ldots + k_{n - r}\mathbf{\alpha}_{n - r} = - (l_{1}\mathbf{\beta}_{1} + l_{2}\mathbf{\beta}_{2} + \ldots + l_{n - s}\mathbf{\beta}_{n - s}) \neq 0$
- $$
\begin{pmatrix}
\mathbf{A} & \mathbf{O} \\
\mathbf{O} & \mathbf{B}
\end{pmatrix}\binom{\mathbf{I}}{\mathbf{I}} = \binom{\mathbf{A}}{\mathbf{B}},\text{所以}r\binom{\mathbf{A}}{\mathbf{B}} \leq r\begin{pmatrix}
\mathbf{A} & \mathbf{O} \\
\mathbf{O} & \mathbf{B}
\end{pmatrix} = r(\mathbf{A}) + r(\mathbf{B}) < n
$$
- $\lim_{x \rightarrow 0}\frac{f^{''}(x)}{x} = \lim_{x \rightarrow 0}\left\lbrack - \frac{1}{\cos x} \cdot \frac{\sin x}{x} + \frac{g(x)}{x} \right\rbrack = - 1 - 2 = - 3$
- $f^{''}(0) = 0,f^{'''}(0) = \lim_{x \rightarrow 0}\frac{f^{''}(x) - f^{''}(0)}{x} = - 3$
- $2.y' = - 2e^{- 2x}f(x,x) + e^{- 2x}f_{u}(x,x) + e^{- 2x}f_{v}(x,x) = - 2y + x^{2}e^{- 2x}$
- $y' + 2y = x^{2}e^{- 2x}$
- $y = e^{- \int 2dx}\left( \int x^{2}e^{- 2x}e^{\int 2dx}dx + C \right) = \left( \frac{x^{3}}{3} + C \right)e^{- 2x}$
- $\text{原式} = \iint_{\Sigma}^{}\left( \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z} \right)dydz + \left( \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x} \right)dzdx + \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy$
- $$
\begin{matrix}
 = - \iint_{\Sigma}^{}dydz + dzdx + dxdy = - \iint_{\Sigma}^{}\left( \frac{1}{\sqrt{2}} + 0 + \frac{1}{\sqrt{2}} \right)dS \\
 = - \sqrt{2}\iint_{\Sigma}^{}dS = - \sqrt{2}\pi\left( \frac{\sqrt{2}}{2}R \right)^{2} = - \frac{\sqrt{2}}{2}\pi R^{2}
\end{matrix}
$$
- $$
\begin{pmatrix}
1 & 5 & 1 \vdots - 2 \\
1 & 3 & 3 \vdots 2 \\
0 & 2 & - 1 \vdots - 3
\end{pmatrix} \rightarrow \begin{pmatrix}
1 & 5 & 1 \vdots - 2 \\
0 & - 2 & 2 \vdots 4 \\
0 & 2 & - 1 \vdots - 3
\end{pmatrix} \rightarrow \begin{pmatrix}
1 & 5 & 1 \vdots - 2 \\
0 & 1 & - 1 \vdots - 2 \\
0 & 0 & 1 \vdots 1
\end{pmatrix} \rightarrow \begin{pmatrix}
1 & 0 & 0 \vdots 2 \\
0 & 1 & 0 \vdots - 1 \\
0 & 0 & 1 \vdots 1
\end{pmatrix},
$$
- $$
\mathbf{A}\mathbf{\alpha}_{4} = \mathbf{A}(2\mathbf{\alpha}_{1} - \mathbf{\alpha}_{2} + \mathbf{\alpha}_{3}) = 2\mathbf{A}\mathbf{\alpha}_{1} - \mathbf{A}\mathbf{\alpha}_{2} + \mathbf{A}\mathbf{\alpha}_{3} = 2\begin{pmatrix}
5 \\
3 \\
2
\end{pmatrix} - \begin{pmatrix}
1 \\
3 \\
 - 1
\end{pmatrix} + \begin{pmatrix}
 - 2 \\
2 \\
 - 3
\end{pmatrix} = \begin{pmatrix}
7 \\
5 \\
2
\end{pmatrix}
$$
- $$
\begin{matrix}
f(x) = \lim_{y \rightarrow \infty}y\left\lbrack \left( 1 + \frac{x}{y} \right)^{y} - e^{x} \right\rbrack\underset{t \rightarrow 0}{\overset{y = 1/t}{=}}\lim_{t \rightarrow 0}\frac{(1 + tx)^{\frac{1}{t}} - e^{x}}{t} \\
 = e^{x}\lim_{t \rightarrow 0}\frac{e^{\frac{1}{t}\ln(1 + tx) - x} - 1}{t} = e^{x}\lim_{t \rightarrow 0}\frac{\ln(1 + tx) - tx}{t^{2}} = e^{x}\lim_{t \rightarrow 0}\frac{- (tx)^{2}/2 + o(t^{2})}{t^{2}} = - \frac{x^{2}}{2}e^{x}
\end{matrix}
$$
- $$
\begin{aligned}
f^{(n)}(x) & = - \frac{1}{2}(x^{2}e^{x})^{(n)} = - \frac{1}{2}\left\lbrack x^{2}(e^{x})^{(n)} + C_{n}^{1}(x^{2})'(e^{x})^{(n - 1)} + C_{n}^{2}(x^{2})^{''}(e^{x})^{(n - 2)} \right\rbrack \\
 & = - \frac{1}{2}\left\lbrack x^{2}e^{x} + 2nxe^{x} + n(n - 1)e^{x} \right\rbrack
\end{aligned}
$$
- $2x - 3z - 6 + \lambda(y - 2z + 4) = 0$
- $2x + \lambda y + ( - 2\lambda - 3)z + 4\lambda - 6 = 0$
- $(2,\lambda, - 2\lambda - 3) \cdot (1,1, - 1) = 0$
- $6x - 5y + z - 38 = 0$
- $$
L':\left\{ \begin{matrix}
6x - 5y + z - 38 = 0 \\
x + y - z = 5
\end{matrix} \right.\
$$

## 二级结论与解题套路
- ## (2) 方法 1（直接构造出其公共解）
- ## 方法 2（用矩阵的秩证明）

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11639 | 切片: puheping_vol3_ch001_p4*
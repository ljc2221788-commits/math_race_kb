# 卡片: puheping_vol3_ch001_p10
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p10
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\mathbf{P} = \begin{pmatrix}
 - 2 & 2 & 1 \\
1 & 0 & 2 \\
0 & 1 & - 2
\end{pmatrix},\quad\mathbf{P}^{- 1} = \frac{1}{9}\begin{pmatrix}
2 & 5 & 4 \\
2 & 4 & 5 \\
1 & 2 & - 2
\end{pmatrix},\quad\mathbf{\Lambda} = \begin{pmatrix}
0 & & \\
 & 0 & \\
 & & 9
\end{pmatrix}
$$
- $$
\mathbf{A} = \mathbf{P\Lambda}\mathbf{P}^{- 1} = \begin{pmatrix}
1 & 2 & - 2 \\
2 & 4 & - 4 \\
 - 2 & - 4 & 4
\end{pmatrix},\quad\mathbf{A}^{10} = \mathbf{P}\mathbf{\Lambda}^{10}\mathbf{P}^{- 1} = \mathbf{9}^{9}\mathbf{A} = \mathbf{9}^{9}\begin{pmatrix}
1 & 2 & - 2 \\
2 & 4 & - 4 \\
 - 2 & - 4 & 4
\end{pmatrix}.
$$
- $g(x) = \sum_{n = 1}^{\infty}\frac{x^{n - 1}}{n!} = \sum_{n = 0}^{\infty}\frac{x^{n}}{(n + 1)!},\quad(|x| < + \infty)$
- $f(x) = \frac{dg(x)}{dx} = \sum_{n = 1}^{\infty}\frac{nx^{n - 1}}{(n + 1)!} = \sum_{n = 0}^{\infty}\frac{(n + 1)x^{n}}{(n + 2)!}$
- $\frac{f^{(n)}(0)}{n!} = \frac{(n + 1)}{(n + 2)!} \Rightarrow f^{(n)}(0) = \frac{1}{n + 2}(n = 1,2,\ldots)$
- $I = \int\frac{1 + \sqrt{x} - \sqrt{x + 1}}{2\sqrt{x}}dx = \sqrt{x} + \frac{x}{2} - \int\sqrt{x + 1}d\sqrt{x}$
- $$
\begin{aligned}
\int\sqrt{x + 1}d\sqrt{x} & \frac{\sqrt{x} = t}{\sqrt{t^{2} + 1}}\int\sqrt{t^{2} + 1}dt = t\sqrt{t^{2} + 1} - \int\frac{t^{2}}{\sqrt{t^{2} + 1}}dt \\
 & = t\sqrt{t^{2} + 1} - \int\sqrt{t^{2} + 1}dt + \int\frac{1}{\sqrt{t^{2} + 1}}dt \\
 & = t\sqrt{t^{2} + 1} - \int\sqrt{t^{2} + 1}dt + \ln(t + \sqrt{t^{2} + 1})
\end{aligned}
$$
- $\int\sqrt{t^{2} + 1}dt = \frac{1}{2}\left\lbrack t\sqrt{t^{2} + 1} + \ln(t + \sqrt{t^{2} + 1}) \right\rbrack + C$
- $\int\sqrt{x + 1}d\sqrt{x} = \frac{1}{2}\left\lbrack \sqrt{x(x + 1)} + \ln(\sqrt{x} + \sqrt{x + 1}) \right\rbrack + C$
- $I = \sqrt{x} + \frac{x}{2} - \frac{1}{2}\left\lbrack \sqrt{x(x + 1)} + \ln(\sqrt{x} + \sqrt{x + 1}) \right\rbrack + C$
- $f(x + h) - f(x) = f'(x)h + \frac{1}{2}f^{''}(x) + \frac{1}{6}f^{'''}(\xi)h^{3}$
- $f'(x + \theta h) = f'(x) + f^{''}(x)\theta h + \frac{1}{2}f^{'''}(\eta)(\theta h)^{2}$
- $\left( \frac{1}{2} - \theta \right)f^{''}(x) = h\left\lbrack \frac{\theta^{2}}{2}f^{'''}(\eta) - \frac{1}{6}f^{'''}(\xi) \right\rbrack$
- $1 = \left| \int_{0}^{1}\left( x - \frac{1}{2} \right)f(x)dx \right| \leq \int_{0}^{1}\left| x - \frac{1}{2} \right||f(x)|dx \leq 4\int_{0}^{1}\left| x - \frac{1}{2} \right|dx \leq 1$
- $\sum_{n = 1}^{\infty}\frac{(2n - 2)!}{n!(n - 1)!}\left( \frac{1}{2} \right)^{2n - 1} = \sum_{n = 1}^{\infty}\frac{(2n - 3)!!}{(2n)!!}$
- $\frac{(2n - 3)!!}{(2n)!!} = \frac{1}{2n - 1} \cdot \frac{(2n - 1)!!}{(2n)!!} < \frac{1}{2n - 1} \cdot \frac{1}{\sqrt{2n + 1}}$
- $(2n - 1)a_{2n - 1} = 4(2n - 3)a_{2n - 3} - a_{2n - 1}\quad(n \geq 2,a_{1} = 1)$
- $$
\begin{aligned}
S'(x) & = \sum_{n = 1}^{\infty}(2n - 1)a_{2n - 1}x^{2n - 2} = 2 + 4x^{2}\sum_{n = 2}^{\infty}(2n - 3)a_{2n - 3}x^{2n - 4} - \frac{1}{x}\sum_{n = 1}^{\infty}a_{2n - 1}x^{2n - 1} \\
 & = 2 + 4x^{2}S'(x) - \frac{1}{x}S(x) \\
 & S'(x) = \frac{S(x)}{x(4x^{2} - 1)} - \frac{2}{4x^{2} - 1}
\end{aligned}
$$
- $S(x) = \frac{2x}{1 + \sqrt{1 - 4x^{2}}},\left( |x| \leq \frac{1}{2} \right)$
- $\mathbf{\eta} = c_{1}\mathbf{\varepsilon}_{1} + c_{2}\mathbf{\varepsilon}_{2} + \ldots + c_{k}\mathbf{\varepsilon}_{k}$

## 二级结论与解题套路
- 只需证 $\exists x_{2} \in \lbrack 0,1\rbrack$ ，使得 $|f(x_{2})| < 4$ 即可。这是显然的，因为若不然，则由 $f(x)$ 在\[0,1\]上的连续性知，必有 $f(x) \geq 4$ 或 $f(x) \leq - 4$ 成立，这与 $\int_{0}^{1}f(x)\, dx = 0$ 矛盾。再由 $f(x)$ 的连续性及（1）的结果，利用介值定理即可证得 $\exists x_
- (见 1.2 例 42 方法 2)
- 解微分方程，并注意到 $S(0) = 0$ ，可得

## 典型例题一句话思路索引 (书名 | 章节)
- 例 42 方法 2) — 微分方程，并注意到 $S(0) = 0$ ，可得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 C 模拟试题（十套）]

---
*字符数: 11636 | 切片: puheping_vol3_ch001_p10*
# 卡片: puheping_vol3_ch001_p11
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p11
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $e^{Cx^{2}} - \frac{1}{2}\left( e^{x} + e^{- x} \right) = \sum_{n = 0}^{\infty}\frac{x^{2n}}{2^{n} \cdot n!} - \sum_{n = 0}^{\infty}\frac{x^{2n}}{(2n)!} = \sum_{n = 0}^{\infty}\left( \frac{1}{2^{n} \cdot n!} - \frac{1}{(2n)!} \right)x^{2n} \geq 0$
- $u(x) = (1 - x)\int_{0}^{x}yu(y)dy + x\int_{x}^{1}(1 - y)u(y)dy + 1$
- $$
\begin{aligned}
u'(x) & = - \int_{0}^{x}yu(y)dy + (1 - x)xu(x) + \int_{x}^{1}(1 - y)u(y)dy - x(1 - x)u(x) \\
 & = - \int_{0}^{x}yu(y)dy + \int_{x}^{1}(1 - y)u(y)dy \\
u'(x) & = - \int_{0}^{x}yu(y)dy + \int_{x}^{1}(1 - y)u(y)dy
\end{aligned}
$$
- $u^{''}(x) + u(x) = 0$
- $u(x) = \cos x + \tan\frac{1}{2} \cdot \sin x = \frac{1}{\cos\frac{1}{2}}\cos\left( x - \frac{1}{2} \right)$
- $u(x) = x\int_{0}^{1}(1 - y)u(y)dy + 1 = \frac{x}{\cos\frac{1}{2}}\int_{0}^{1}(1 - y)\cos\left( y - \frac{1}{2} \right)dy + 1 = x\tan\frac{1}{2} + 1$
- $u(x) = (1 - x)\int_{0}^{1}yu(y)dy + 1 = \frac{1 - x}{\cos\frac{1}{2}}\int_{0}^{1}y\cos\left( y - \frac{1}{2} \right)dy + 1 = (1 - x)\tan\frac{1}{2} + 1$
- $F(x,y) = \int_{0}^{\frac{y}{x}}(x - yz)u(xz)dz\overset{xz = t}{=}\int_{0}^{y}u(t)dt - \frac{y}{x^{2}}\int_{0}^{y}tu(t)dt$
- $F_{x}(x,y) = \frac{2y}{x^{3}}\int_{0}^{y}tu(t)dt,F_{xy}(x,y) = \frac{2}{x^{3}}\left\lbrack \int_{0}^{y}tu(t)dt + y^{2}u(y) \right\rbrack$
- $$
\begin{aligned}
F_{xy}(x,y) & = \frac{2}{\cos\frac{1}{2} \cdot x^{3}}\left\lbrack \int_{0}^{y}t\cos\left( t - \frac{1}{2} \right)dt + y^{2}\cos\left( y - \frac{1}{2} \right) \right\rbrack \\
 & = \frac{2}{\cos\frac{1}{2} \cdot x^{3}}\left\lbrack y^{2}\cos\left( y - \frac{1}{2} \right) + y\sin\left( y - \frac{1}{2} \right) + \cos\left( y - \frac{1}{2} \right) - \cos\frac{1}{2} \right\rbrack
\end{aligned}
$$
- $$
\begin{matrix}
W = \iiint_{\Omega}^{}gr\cos\varphi e^{r^{2}/R^{2}}dV = \int_{0}^{2\pi}d\varphi\int_{0}^{\pi/2}d\theta\int_{0}^{R}gr\cos\theta e^{r^{2}/R^{2}}r^{2}\sin\theta dr \\
 = \pi g\int_{0}^{R}r^{3}e^{r^{2}/R^{2}}dr = \pi g\frac{R^{2}}{2}r^{2}e^{r^{2}/R^{2}}|_{0}^{R} - \frac{\pi gR^{2}}{2}\int_{0}^{R}e^{r^{2}/R^{2}}dr^{2} = \frac{\pi gR^{4}}{2}.
\end{matrix}
$$
- $\sum_{n = 1}^{\infty}(2n - 1)a_{2n - 1}x^{2n - 2} = \sum_{n = 1}^{\infty}2a_{2n - 1}x^{2n} + 1$
- $a_{1} = 1,a_{2n + 1} = \frac{2^{n}}{(2n + 1)!!}$
- $f(x) = x + \sum_{n = 1}^{\infty}\frac{2^{n}}{(2n + 1)!!}x^{2n + 1},( - \infty, + \infty)$
- $$
\begin{pmatrix}
I & - A \\
O & I
\end{pmatrix}\begin{pmatrix}
AB & O \\
B & O
\end{pmatrix}\begin{pmatrix}
I & - A \\
O & I
\end{pmatrix}^{- 1} = \begin{pmatrix}
I & - A \\
O & I
\end{pmatrix}\begin{pmatrix}
AB & O \\
B & O
\end{pmatrix}\begin{pmatrix}
I & A \\
O & I
\end{pmatrix} = \begin{pmatrix}
O & O \\
B & BA
\end{pmatrix}
$$
- $$
\left| \begin{matrix}
\lambda\mathbf{I} - \mathbf{A}\mathbf{B} & \mathbf{O} \\
 - \mathbf{B} & \lambda\mathbf{I}
\end{matrix} \right| = \left| \begin{matrix}
\lambda\mathbf{I} & \mathbf{O} \\
 - \mathbf{B} & \lambda\mathbf{I} - \mathbf{B}\mathbf{A}
\end{matrix} \right|
$$
- $|\lambda I - AB|\lambda^{n} = |\lambda I - BA|\lambda^{m} \Rightarrow |\lambda I - AB| = \lambda^{m - n} \cdot |\lambda I - BA|$

## 二级结论与解题套路
- 事实上，因为 $\lim_{t \rightarrow + \infty}x(t) = 0 < 1$ ，又 $x(t) \neq 0$ ，则 $C_{1},C_{2}$ 不全为0.不妨设 $C_{1} > 0$ ，取 $t_{k} = - 2\sqrt{5}k\pi(k \in \mathbf{N})$ ，则 $x(t_{k}) = e^{2\sqrt{5}k\pi}C_{1} \rightarrow + \infty(k \right
- 由行列式的拉普拉斯展开定理，得

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 5091 | 切片: puheping_vol3_ch001_p11*
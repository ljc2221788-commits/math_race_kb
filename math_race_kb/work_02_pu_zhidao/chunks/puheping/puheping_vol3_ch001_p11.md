chars=4997 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 C 模拟试题（十套） | part=11/11
事实上，因为 $\lim_{t \rightarrow + \infty}x(t) = 0 < 1$ ，又 $x(t) \neq 0$ ，则 $C_{1},C_{2}$ 不全为0.不妨设 $C_{1} > 0$ ，取 $t_{k} = - 2\sqrt{5}k\pi(k \in \mathbf{N})$ ，则 $x(t_{k}) = e^{2\sqrt{5}k\pi}C_{1} \rightarrow + \infty(k \rightarrow \infty)$ ，由介值定理知，必存在 $t_{0}$ ，使 $x(t_{0}) = 1$ .这样， $f(t_{0}) = \frac{1}{2}$ .所以，当 $x(t) \neq 0$ 时， $\max f(t) = \frac{1}{2}$

四、解 若 $\frac{1}{2}(e^{x} + e^{- x}) \leq e^{Cx^{2}}$ ，则 $e^{Cx^{2}} - \frac{1}{2}(e^{x} + e^{- x}) \geq 0 \Rightarrow \lim_{x \rightarrow 0}\frac{e^{Cx^{2}} - \frac{1}{2}(e^{x} + e^{- x})}{x^{2}} \geq 0.$

而 $\lim_{x \rightarrow 0}\frac{e^{Cx^{2}} - \frac{1}{2}(e^{x} + e^{- x})}{x^{2}} = \lim_{x \rightarrow 0}\frac{2Cxe^{Cx^{2}} - \frac{1}{2}(e^{x} - e^{- x})}{2x} = C - \frac{1}{2}$ ，所以 $C \geq \frac{1}{2}$

当 $C = \frac{1}{2}$ 时，

$$e^{Cx^{2}} - \frac{1}{2}\left( e^{x} + e^{- x} \right) = \sum_{n = 0}^{\infty}\frac{x^{2n}}{2^{n} \cdot n!} - \sum_{n = 0}^{\infty}\frac{x^{2n}}{(2n)!} = \sum_{n = 0}^{\infty}\left( \frac{1}{2^{n} \cdot n!} - \frac{1}{(2n)!} \right)x^{2n} \geq 0$$

所以使不等式成立的最小实数为 $C = \frac{1}{2}$ .

五、解（1）将 $K(x,y)$ 的表达式代入 $u(x) = \int_{0}^{1}K(x,y)u(y)dy + 1$

当 $0 < x \leq 1$ 时，有

$$u(x) = (1 - x)\int_{0}^{x}yu(y)dy + x\int_{x}^{1}(1 - y)u(y)dy + 1$$

所以

即

$$\begin{aligned}
u'(x) & = - \int_{0}^{x}yu(y)dy + (1 - x)xu(x) + \int_{x}^{1}(1 - y)u(y)dy - x(1 - x)u(x) \\
 & = - \int_{0}^{x}yu(y)dy + \int_{x}^{1}(1 - y)u(y)dy \\
u'(x) & = - \int_{0}^{x}yu(y)dy + \int_{x}^{1}(1 - y)u(y)dy
\end{aligned}$$

两边对 $x$ 求导得

$$u^{''}(x) + u(x) = 0$$

其通解为

\$\$ u (x) = C \_ {1} \\cos x + C \_ {2} \\sin x\\tag{②} \$\$

由①式知 $u(0) = u(1) = 1$ ，代入②式得 $C_{1} = 1,C_{2} = \tan\frac{1}{2}$ ，所以

$$u(x) = \cos x + \tan\frac{1}{2} \cdot \sin x = \frac{1}{\cos\frac{1}{2}}\cos\left( x - \frac{1}{2} \right)$$

当 $x \leq 0$ 时，因为积分式 $0 \leq y \leq 1$ ，故有 $x \leq y$

$$u(x) = x\int_{0}^{1}(1 - y)u(y)dy + 1 = \frac{x}{\cos\frac{1}{2}}\int_{0}^{1}(1 - y)\cos\left( y - \frac{1}{2} \right)dy + 1 = x\tan\frac{1}{2} + 1$$

当x\>1时，必有x\>y，

$$u(x) = (1 - x)\int_{0}^{1}yu(y)dy + 1 = \frac{1 - x}{\cos\frac{1}{2}}\int_{0}^{1}y\cos\left( y - \frac{1}{2} \right)dy + 1 = (1 - x)\tan\frac{1}{2} + 1$$

$$F(x,y) = \int_{0}^{\frac{y}{x}}(x - yz)u(xz)dz\overset{xz = t}{=}\int_{0}^{y}u(t)dt - \frac{y}{x^{2}}\int_{0}^{y}tu(t)dt$$

$$F_{x}(x,y) = \frac{2y}{x^{3}}\int_{0}^{y}tu(t)dt,F_{xy}(x,y) = \frac{2}{x^{3}}\left\lbrack \int_{0}^{y}tu(t)dt + y^{2}u(y) \right\rbrack$$

当 $0 < x,y < 1$ 时，有

$$\begin{aligned}
F_{xy}(x,y) & = \frac{2}{\cos\frac{1}{2} \cdot x^{3}}\left\lbrack \int_{0}^{y}t\cos\left( t - \frac{1}{2} \right)dt + y^{2}\cos\left( y - \frac{1}{2} \right) \right\rbrack \\
 & = \frac{2}{\cos\frac{1}{2} \cdot x^{3}}\left\lbrack y^{2}\cos\left( y - \frac{1}{2} \right) + y\sin\left( y - \frac{1}{2} \right) + \cos\left( y - \frac{1}{2} \right) - \cos\frac{1}{2} \right\rbrack
\end{aligned}$$

六、解 在点 $(r,\varphi,\theta)$ 处体积为dV的泥土质量为 $e^{r^{2}/R^{2}}dV$ ，与水平面距离为 $r\cos\theta$ ，将其挖出地面需做的功为 $gr\cos\theta e^{r^{2}/R^{2}}dV$ ，所以挖池塘所需做功为

$$\begin{matrix}
W = \iiint_{\Omega}^{}gr\cos\varphi e^{r^{2}/R^{2}}dV = \int_{0}^{2\pi}d\varphi\int_{0}^{\pi/2}d\theta\int_{0}^{R}gr\cos\theta e^{r^{2}/R^{2}}r^{2}\sin\theta dr \\
 = \pi g\int_{0}^{R}r^{3}e^{r^{2}/R^{2}}dr = \pi g\frac{R^{2}}{2}r^{2}e^{r^{2}/R^{2}}|_{0}^{R} - \frac{\pi gR^{2}}{2}\int_{0}^{R}e^{r^{2}/R^{2}}dr^{2} = \frac{\pi gR^{4}}{2}.
\end{matrix}$$

七、解 因为 $f(x) = e^{x^{2}}\int_{0}^{x}e^{- t^{2}}dt$ ，函数 $e^{x^{2}}$ 与 $\int_{0}^{x}e^{- t^{2}}dt$ 在 $( - \infty, + \infty)$ 内都能展开为 $x$ 的幂级数，所以 $f(x)$ 在 $( - \infty, + \infty)$ 内也能展开为 $x$ 的幂级数.

又 $f(x)$ 是奇函数，故可设 $f(x) = \sum_{n = 1}^{\infty}a_{2n - 1}x^{2n - 1}$ .

对 $f(x) = \int_{0}^{x}e^{x^{2} - t^{2}}dt$ 求导，得 $f'(x) = 2xf(x) + 1$ ，即有

$$\sum_{n = 1}^{\infty}(2n - 1)a_{2n - 1}x^{2n - 2} = \sum_{n = 1}^{\infty}2a_{2n - 1}x^{2n} + 1$$

比较上式两端 $x$ 同次项的系数，可得

$$a_{1} = 1,a_{2n + 1} = \frac{2^{n}}{(2n + 1)!!}$$

所以

$$f(x) = x + \sum_{n = 1}^{\infty}\frac{2^{n}}{(2n + 1)!!}x^{2n + 1},( - \infty, + \infty)$$

八、证明 构造矩阵 $m + n$ 阶矩阵 $\begin{pmatrix}
AB & O \\
B & O
\end{pmatrix}$ 与 $\begin{pmatrix}
O & O \\
B & BA
\end{pmatrix}$ ，下面证明它们是相似的。由于

$$\begin{pmatrix}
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
\end{pmatrix}$$

所以 $\begin{pmatrix}
AB & O \\
B & O
\end{pmatrix}$ 与 $\begin{pmatrix}
O & O \\
B & BA
\end{pmatrix}$ 相似，它们有相同的特征多项式

$$\left| \begin{matrix}
\lambda\mathbf{I} - \mathbf{A}\mathbf{B} & \mathbf{O} \\
 - \mathbf{B} & \lambda\mathbf{I}
\end{matrix} \right| = \left| \begin{matrix}
\lambda\mathbf{I} & \mathbf{O} \\
 - \mathbf{B} & \lambda\mathbf{I} - \mathbf{B}\mathbf{A}
\end{matrix} \right|$$

由行列式的拉普拉斯展开定理，得

$$|\lambda I - AB|\lambda^{n} = |\lambda I - BA|\lambda^{m} \Rightarrow |\lambda I - AB| = \lambda^{m - n} \cdot |\lambda I - BA|$$
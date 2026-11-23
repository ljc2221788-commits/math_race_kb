chars=11672 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 非数学类模拟试题 1 参考解答 | part=1/3
<!-- src_book=《大学数学竞赛指导》 | volume=vol2 | chapter=# 非数学类模拟试题 1 参考解答 -->
# 非数学类模拟试题 1 参考解答

## 一、解答下列各题(每小题8分,共24分)

## 1. 证 方法1

$$\begin{aligned}
 & I = \lim_{h \rightarrow 0}\frac{1}{h^{3}}\sum_{i = 0}^{3}( - 1)^{i + 1}C_{3}^{i}f(x + ih) \\
 & = \lim_{h \rightarrow 0}\frac{f(x + 3h) - 3f(x + 2h) + 3f(x + h) - f(x)}{h^{3}} \\
 & \overset{\frac{0}{0}}{=}\lim_{h \rightarrow 0}\frac{3f'(x + 3h) - 6f'(x + 2h) + 3f'(x + h)}{3h^{2}} \\
 & = \lim_{h \rightarrow 0}\frac{f'(x + 3h) - 2f'(x + 2h) + f'(x + h)}{h^{2}} \\
 & \overset{\frac{0}{0}}{=}\lim_{h \rightarrow 0}\frac{3f^{''}(x + 3h) - 4f^{''}(x + 2h) + f^{''}(x + h)}{2h} \\
 & = \frac{1}{2}\lim_{h \rightarrow 0}\left\{ \frac{9\lbrack f^{''}(x + 3h) - f^{''}(x)\rbrack}{3h} - \frac{8\lbrack f^{''}(x + 2h) - f^{''}(x)\rbrack}{2h} + \frac{\lbrack f^{''}(x + h) - f^{''}(x)\rbrack}{h} \right\} \\
 & = \frac{1}{2}\lbrack 9f^{'''}(x) - 8f^{'''}(x) + f^{'''}(x)\rbrack = f^{'''}(x).
\end{aligned}$$

注意,使用罗必达法则时应验证使用条件.

方法2 因为 $f(x)$ 在点 $x$ 处具有三阶导数，故可将 $f(x)$ 展开成三阶带佩亚诺余项的泰勒公式

$$\begin{aligned}
f(X) & = f(x) + f'(x)(X - x) + \frac{1}{2!}f^{''}(x)(X - x)^{2} \\
 & \quad + \frac{1}{3!}f^{'''}(x)(X - x)^{3} + o((X - x)^{3}),
\end{aligned}$$

所以

$$\begin{aligned}
 & f(x + h) = f(x) + f'(x)h + \frac{1}{2!}f^{''}(x)h^{2} + \frac{1}{3!}f^{'''}(x)h^{3} + o(h^{3}), \\
 & f(x + 2h) = f(x) + f'(x) \cdot 2h + \frac{1}{2!}f^{''}(x) \cdot 4h^{2} + \frac{1}{3!}f^{'''}(x) \cdot 8h^{3} + o(h^{3}),
\end{aligned}$$

$$f(x + 3h) = f(x) + f'(x) \cdot 3h + \frac{1}{2!}f^{''}(x) \cdot 9h^{2} + \frac{1}{3!}f^{'''}(x) \cdot 27h^{3} + o(h^{3}),$$

则

$$\begin{aligned}
I & = \lim_{h \rightarrow 0}\frac{1}{h^{3}}\sum_{i = 0}^{3}( - 1)^{i + 1}C_{3}^{i}f(x + ih) \\
 & = \lim_{h \rightarrow 0}\frac{f(x + 3h) - 3f(x + 2h) + 3f(x + h) - f(x)}{h^{3}} \\
 & = \lim_{h \rightarrow 0}\left\lbrack f^{'''}(x) + \frac{o(h^{3})}{h^{3}} \right\rbrack = f^{'''}(x).
\end{aligned}$$

2.  证 由斯托克斯公式, 有

$$\begin{aligned}
 & \frac{1}{2}\oint_{c}^{}(bz - cy)dx + (cx - az)dy + (ay - bx)dz \\
 & = \iint_{\Sigma}^{}adydz + bdzdx + cdxdy \\
 & = \iint_{\Sigma}^{}\frac{a^{2} + b^{2} + c^{2}}{\sqrt{a^{2} + b^{2} + c^{2}}}dS \\
 & = \iint_{\Sigma}^{}dS \\
 & = \text{曲线}C\text{所包围的平面面积}.
\end{aligned}$$

3.  证 欲证 $X > \frac{a}{2}$ , 即 $X = \frac{\int_{0}^{a}xf(x)dx}{\int_{0}^{a}f(x)dx} > \frac{a}{2}$ .

作辅助函数 $F(x) = \int_{0}^{x}tf(t)dt - \frac{x}{2}\int_{0}^{x}f(t)dt$ ，则 $F(0) = 0,F'(x) =$ $\frac{1}{2}xf(x) - \frac{1}{2}\int_{0}^{x}f(t)dt$ ，且 $F'(0) = 0;F^{''}(x) = \frac{1}{2}xf'(x) > 0,$ 且 $F'(0) = 0.$ 由 $F^{''}(x) > 0$ 知， $F'(x)$ 在区间\[0,a\]上严格单调增加，于是当 $0 < x \leq a$ 时， $F'(x) > F'(0) = 0$ ，则 $F(x)$ 在区间\[0,a\]严格单调增加，于是， $F(a) > F(0) =$ 0.因为 $\int_{0}^{a}f(x)dx > 0$ ，所以 $X > \frac{a}{2}$

二、(10分)解 曲面 $\Sigma$ 的参数方程为 $x = \sqrt{t^{2} + 4t^{2}}\cos\theta,y = \sqrt{t^{2} + 4t^{2}}\sin\theta,z = t^{2}$ ，消去参数得直角坐标方程 $x^{2} + y^{2} = 5z,0 \leq z \leq 1$ .

$$a = \iint_{\Sigma}^{}f(x,y,z)dydz + x^{2}dxdy,$$

则

$$f(x,y,z) = (x + y + z)^{2} + a.$$

于是，添加平面 $\Sigma_{1}:z = 1,x^{2} + y^{2} \leq 5$ 上侧与 $\Sigma$ 构成封闭曲面外侧，由高斯公式知

$$\begin{matrix}
\iint_{\Sigma + \Sigma_{1}}^{}((x + y + z)^{2} + a)dydz + x^{2}dxdy \\
 = \iiint_{\Omega}^{}2(x + y + z)dV = 0 + 0 + 2\iiint_{\Omega}^{}zdV \\
 = 2\int_{0}^{1}zdz\iint_{D_{z}}^{}d\sigma = 10\pi\int_{0}^{1}z^{2}dz = \frac{10}{3}\pi, \\
\iint_{\Sigma_{1}}^{}f(x,y,z)dydz + x^{2}dxdy = \iint_{\Sigma_{1}}^{}x^{2}dxdy = \frac{1}{2}\iint_{D}^{}(x^{2} + y^{2})d\sigma \\
 = \frac{1}{2}\int_{0}^{2\pi}d\theta\int_{0}^{\sqrt{5}}\rho^{2}\rho d\rho = \frac{25}{4}\pi,
\end{matrix}$$

所以，

$$a = \iint_{\Sigma}^{}f(x,y,z)dydz + x^{2}dxdy = \frac{10}{3}\pi - \frac{25}{4}\pi = - \frac{35}{12}\pi.$$

于是， $f(x,y,z) = (x + y + z)^{2} - \frac{35}{12}\pi$ ，因此， $f(1,1,1) = 9 - \frac{35}{12}\pi.$

三、(10 分) 解 令 $x = n\pi - t$ ，则

$$\begin{aligned}
a_{n} & = \frac{1}{\pi}\int_{0}^{n\pi}x|\sin x|dx = \frac{1}{\pi}\int_{0}^{n\pi}(n\pi - t)|\sin t|dt \\
 & = n\int_{0}^{n\pi}|\sin t|dt - \frac{1}{\pi}\int_{0}^{n\pi}t|\sin t|dt,
\end{aligned}$$

所以， $a_{n} = \frac{n}{2}\int_{0}^{n\pi}\left| \sin t \right|dt = n^{2}(n = 1,2,\cdots)$

(1) 级数 $\sum_{n = 1}^{\infty}\frac{1}{4a_{n} - 1} = \sum_{n = 1}^{\infty}\frac{1}{4n^{2} - 1}$ 的部分和数列为

$$\begin{aligned}
S_{n} & = \sum_{k = 1}^{n}\frac{1}{4k^{2} - 1} = \frac{1}{2}\sum_{k = 1}^{n}\left( \frac{1}{2k - 1} - \frac{1}{2k + 1} \right) \\
 & = \frac{1}{2}\left\lbrack \left( 1 - \frac{1}{3} \right) + \left( \frac{1}{3} - \frac{1}{5} \right) + \ldots + \left( \frac{1}{2n - 1} - \frac{1}{2n + 1} \right) \right\rbrack \\
 & = \frac{1}{2}\left( 1 - \frac{1}{2n + 1} \right),
\end{aligned}$$

所以， $\lim_{n \rightarrow \infty}S_{n} = \frac{1}{2}$ ，即 $\sum_{n = 1}^{\infty}\frac{1}{4a_{n} - 1} = \sum_{n = 1}^{\infty}\frac{1}{4n^{2} - 1} = \frac{1}{2}.$

$$\begin{aligned}
(2)\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{4a_{n} - 1} & = \sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{4n^{2} - 1} = \frac{1}{2}\sum_{n = 1}^{\infty}\left( \frac{( - 1)^{n}}{2n - 1} - \frac{( - 1)^{n}}{2n + 1} \right) \\
 & = \sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{2n - 1} + \frac{1}{2}.
\end{aligned}$$

考虑幂级数 $\varphi(x) = \sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{2n - 1}x^{2n - 1}, - 1 \leq x \leq 1$ ，则逐项求导，得

$$\varphi'(x) = \sum_{n = 1}^{\infty}( - 1)^{n}x^{2n - 2} = \frac{- 1}{1 + x^{2}}, - 1 < x < 1,$$

于是，

$$\varphi(x) = \varphi(0) + \int_{0}^{x}\varphi'(x)dx = \int_{0}^{x}\frac{- 1}{1 + t^{2}}dt = - \arctan x,\quad - 1 \leq x \leq 1,$$

所以， $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{2n - 1} = - \frac{\pi}{4}.$ 因此， $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{4a_{n} - 1} = \sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{4n^{2} - 1} = \frac{1}{2} - \frac{\pi}{4}.$

四、(10分)证 齐次方程的特征方程为 $r^{2} + 3r + 2 = 0$ ，其特征根为 $r_{1} = - 1,r_{2} = - 2$ . 对应的齐次方程的通解为 $Y = C_{1}e^{- x} + C_{2}e^{- 2x}$ .

用常数变易法求特解. 设方程的一个特解为 $y^{*} = C_{1}(x)e^{- x} + C_{2}(x)e^{- 2x}$ ，令

$$\left\{ \begin{matrix}
y_{1}C_{1}'(x) + y_{2}C_{2}'(x) = 0, \\
y_{1}'C_{1}'(x) + y_{2}'C_{2}'(x) = f(x),
\end{matrix} \right.\ $$

即得

$$\left\{ \begin{matrix}
e^{- x}C_{1}'(x) + e^{- 2x}C_{2}'(x) = 0, \\
e^{- x}C_{1}'(x) + 2e^{- 2x}C_{2}'(x) = - f(x),
\end{matrix} \right.\ $$

解得 $C_{1}(x) = \int_{0}^{x}e^{t}f(t)dt,C_{2}(x) = - \int_{0}^{x}e^{2t}f(t)dt.$ 于是，原方程的通解为

$$y = C_{1}e^{- x} + C_{2}e^{- 2x} + e^{- x}\int_{0}^{x}e^{t}f(t)dt - e^{- 2x}\int_{0}^{x}e^{2t}f(t)dt.$$

(1) 若 $f(x)$ 在 $\lbrack 0, + \infty)$ 上有界，则存在 $M > 0$ ，使得 $|f(x)| \leq M,x \geq 0$ ，于是

$$\left| e^{- x}\int_{0}^{x}e^{t}f(t)dt \right| \leq e^{- x}\int_{0}^{x}e^{t}|f(t)|dt \leq Me^{- x}\int_{0}^{x}e^{t}dt \leq M,$$

$$\left| e^{- 2x}\int_{0}^{x}e^{2t}f(t)dt \right| \leq e^{- 2x}\int_{0}^{x}e^{2t}|f(t)|dt \leq Me^{- 2x}\int_{0}^{x}e^{2t}dt \leq \frac{M}{2}.$$

因此，当 $x \geq 0$ 时，恒有 $|y| \leq |C_{1}| + |C_{2}| + M + \frac{M}{2}$ ，即原方程的每一个解也在 $\lbrack 0, + \infty)$ 上有界.

(2) 如果 $\lim_{x \rightarrow + \infty}f(x) = 0$ ，即 $\forall\varepsilon > 0,\exists X_{1} > 0$ ，当 $0 < x \leq X_{1}$ 时， $\exists M > 0$ ，使得 $|f(x)| \leq M$ ，当 $x > X_{1}$ 时， $|f(x)| < \frac{1}{2}\varepsilon$ ，因此，当 $x > X_{1}$ 时，

$$\begin{aligned}
\left| e^{- x}\int_{0}^{x}e^{t}f(t)dt \right| & \leq e^{- x}\int_{0}^{X_{1}}e^{t}|f(t)|dt + e^{- x}\int_{X_{1}}^{x}e^{t}|f(t)|dt \\
 & < e^{- x}M\int_{0}^{X_{1}}e^{t}dt + \frac{1}{2}\epsilon e^{- x}\int_{X_{1}}^{x}e^{t}dt \\
 & = e^{- x}M(e^{X_{1}} - 1) + \frac{1}{2}\epsilon e^{- x}(e^{x} - e^{X_{1}}) \\
 & < e^{- x}M(e^{X_{1}} - 1) + \frac{1}{2}\epsilon,
\end{aligned}$$

对上述 $\varepsilon > 0,\exists X_{2} > 0$ ，当 $x > X_{2}$ 时，

$$e^{- x}M\left( e^{X_{1}} - 1 \right) < \frac{1}{2}\varepsilon,$$

取 $X = \max\{ X_{1},X_{2},1\}$ ，当 $x > X$ 时，有 $\left| e^{- x}\int_{0}^{x}e^{t}f(t)dt \right| < \varepsilon$ ，从而 $\lim_{x \rightarrow + \infty}e^{- x}\int_{0}^{x}e^{t}f(t)dt = 0.$

同理可证， $\lim_{x \rightarrow + \infty}e^{- 2x}\int_{0}^{x}e^{2t}f(t)dt = 0$ ，所以， $\lim_{x \rightarrow + \infty}y(x) = 0.$

五、(10 分) 解 首先求 $\Sigma$ 的切平面 $\pi$ , 使 $\pi_{1}//\pi$ . 设切点为 $M(x_{0},y_{0},z_{0})$ , 则

$$\pi_{1}:\frac{x_{0}}{a^{2}}(x - x_{0}) + \frac{y_{0}}{b^{2}}(y - y_{0}) + \frac{z_{0}}{c^{2}}(z - z_{0}) = 0,$$

即 $\pi_{1}:\frac{x_{0}}{a^{2}}x + \frac{y_{0}}{b^{2}}y + \frac{z_{0}}{c^{2}}z = 1$ . 由 $\pi_{1}//\pi$ , 有 $x_{0} = Aa^{2}t,y_{0} = Bb^{2}t,z_{0} = Cc^{2}t$ , 其中 $t$ 为正常数. 将其代入 $\Sigma$ 的方程得 $(A^{2}a^{2} + B^{2}b^{2} + C^{2}c^{2})t^{2} = 1$ , 即

$$t = \frac{1}{\sqrt{A^{2}a^{2} + B^{2}b^{2} + C^{2}c^{2}}}.$$

由于原点到 $\pi_{1}$ 的距离为

$$d_{1} = \frac{1}{\sqrt{\left( \frac{x_{0}}{a^{2}} \right)^{2} + \left( \frac{y_{0}}{b^{2}} \right)^{2} + \left( \frac{z_{0}}{c^{2}} \right)^{2}}} = \frac{1}{\sqrt{A^{2} + B^{2} + C^{2}} \cdot t},$$

另一方面，原点到 $\pi$ 的距离为 $d = \frac{1}{\sqrt{A^{2} + B^{2} + C^{2}}}$

因此， $\Sigma$ 与 $\pi$ 相交、相切和相离的条件分别是 $d_{1} < d,d_{1} = d$ 和 $d_{1} > d$ ，即

$$t > 1,\quad t = 1\quad\text{ 和 }\quad t < 1,$$

其中，

$$t = \frac{1}{\sqrt{A^{2}a^{2} + B^{2}b^{2} + C^{2}c^{2}}}.$$

六、(10 分) 解 (1) 所求向量为 $x = \lbrack 0,0,\cdots,0,1\rbrack^{T}$ ，则

$$\mathbf{Ax} = \lbrack 0,0,\ldots,1,0\rbrack^{T},$$

$$\mathbf{A}^{2}\mathbf{x} = \lbrack 0,0,\ldots,1,0,0\rbrack^{T},$$

$$\mathbf{A}^{n}\mathbf{x} = \lbrack 1,0,\ldots,0,0\rbrack^{T},$$

显然，向量组 $x,Ax,A^{2}x,\cdots,A^{n - 1}x$ 线性无关.

(2) 如果 n 阶矩阵 A 与对角线上元素为 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 的对角矩阵相似，则存在由矩阵 A 的特征向量组成的 n 个线性无关的特征向量 $p_{1},p_{2},\cdots,p_{n}$ ，所对应的特征值分别为 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ ，对上述找到的向量 x，有

$$\mathbf{x} = x_{1}\mathbf{p}_{1} + x_{2}\mathbf{p}_{2} + \ldots + x_{n}\mathbf{p}_{n},$$

则

$$\begin{aligned}
 & \mathbf{A}\mathbf{x} = x_{1}\lambda_{1}\mathbf{p}_{1} + x_{2}\lambda_{2}\mathbf{p}_{2} + \ldots + x_{n}\lambda_{n}\mathbf{p}_{n}, \\
 & \mathbf{A}^{2}x = x_{1}\lambda_{1}^{2}\mathbf{p}_{1} + x_{2}\lambda_{2}^{2}\mathbf{p}_{2} + \ldots + x_{n}\lambda_{n}^{2}\mathbf{p}_{n},\ldots, \\
 & \quad\quad \vdots \\
 & \mathbf{A}^{n - 1}\mathbf{x} = x_{1}\lambda_{1}^{n - 1}\mathbf{p}_{1} + x_{2}\lambda_{2}^{n - 1}\mathbf{p}_{2} + \ldots + x_{n}\lambda_{n}^{n - 1}\mathbf{p}_{n},
\end{aligned}$$

根据(1)，向量组 x, Ax, $A^{2}x,\cdots,A^{n - 1}x$ 线性无关，则矩阵

$$\begin{bmatrix}
1 & 1 & \ldots & 1 \\
\lambda_{1} & \lambda_{2} & \ldots & \lambda_{n} \\
 \vdots & \vdots & & \vdots \\
\lambda_{1}^{n - 1} & \lambda_{2}^{n - 1} & \ldots & \lambda_{n}^{n - 1}
\end{bmatrix}$$

是满秩的，故 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 两两不同.

七、(10 分) 证 (1) 因为若 $A\alpha = 0$ ，则 $A^{T}A\alpha = A0 = 0$ ；而当 $A^{T}A\alpha = 0$ 时，由

$$\mid \mathbf{A\alpha} \mid^{2} = (\mathbf{A\alpha})^{T}\mathbf{A\alpha} = \mathbf{\alpha}^{T}\mathbf{A}^{T}\mathbf{A\alpha} = \mathbf{\alpha}^{T}\mathbf{0} = \mathbf{0},$$

得 $A\alpha = 0$ ，因此，齐次线性方程组 $\mathbf{Ax} = \mathbf{0}$ 与 $\mathbf{A}^{T}\mathbf{Ax} = \mathbf{0}$ 同解，故 $\mathbf{r}(\mathbf{A}) = \mathbf{r}(\mathbf{A}^{T}\mathbf{A})$

(2) 因为，

$$r\left( \mathbf{A}^{T}\mathbf{A} \right) \leq r\left( \mathbf{A}^{T}\mathbf{A},\mathbf{A}^{T}\mathbf{\beta} \right) = r\left( \mathbf{A}^{T}(\mathbf{A},\mathbf{\beta}) \right) \leq r\left( \mathbf{A}^{T} \right) = r(\mathbf{A}) = r\left( \mathbf{A}^{T}\mathbf{A} \right),$$

因此， $\mathbf{r}(\mathbf{A}^{T}\mathbf{A},\mathbf{A}^{T}\mathbf{\beta}) = \mathbf{r}(\mathbf{A}^{T}\mathbf{A})$ ，故非齐次线性方程组 $A^{T}Ax = A^{T}\beta$ 有解.

八、(8分)解

$$\begin{aligned}
P(Y = k) & = \sum_{n = k}^{\infty}P(Y = k \mid X = n)P(X = n) \\
 & = \sum_{n = k}^{\infty}C_{n}^{k}p^{k}q^{n - k}\frac{\lambda^{n}}{n!}e^{- \lambda} \\
 & = \sum_{n = k}^{\infty}\frac{n!}{k!(n - k)!}\frac{1}{n!}(\lambda p)^{k}(\lambda q)^{n - k}e^{- \lambda} \\
 & = \frac{(\lambda p)^{k}}{k!}\sum_{n = k}^{\infty}\frac{(\lambda q)^{n - k}}{(n - k)!}e^{- \lambda} \\
 & = \frac{(\lambda p)^{k}}{k!}e^{(\lambda p)}e^{- \lambda} \\
 & = \frac{(\lambda p)^{k}}{k!}e^{- \lambda p},\quad k = 0,1,2,\ldots,
\end{aligned}$$
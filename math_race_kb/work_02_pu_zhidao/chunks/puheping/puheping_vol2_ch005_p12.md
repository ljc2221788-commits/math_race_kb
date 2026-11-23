chars=11660 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=12/14
$$b = \min_{0 \leq x \leq \pi}f(x) = \min\left\{ f\left( \frac{\pi}{4} \right),f\left( \frac{3\pi}{4} \right),f(0),f(\pi) \right\} = 2 - \sqrt{2}$$

$$I = \int_{L}^{}(3 + by + e^{x}\sin y)dx + (ax + e^{x}\cos y)dy = \oint_{L + \overline{OA}}^{} - \int_{\overline{OA}}^{}$$

其中，

$$\begin{aligned}
 & \oint_{L + \overline{OA}}^{}(3 + by + e^{x}\sin y)dx + (ax + e^{x}\cos y)dy\underline{\underline{\text{格林公式}}}(a - b)\iint_{D}^{}dxdy = 2\sqrt{2} - 2 \\
 & \quad\quad\oint_{\overline{OA}}^{}(3 + by + e^{x}\sin y)dx + (ax + e^{x}\cos y)dy = \int_{0}^{1}3dt = 3
\end{aligned}$$

所以

$$I = (2\sqrt{2} - 2) - 3 = 2\sqrt{2} - 5$$

6.  解 设 $l_{1} + l_{2}$ 为平面上任意一条不经过原点也不包含原点的正向闭曲线，取辅助路径 $l_{3}$ （如附图 2.10 所示），使 $- l_{2} + l_{3}$ 构成闭路且包围原点。由已知有

$$\oint_{l_{1} + l_{3}}^{}Pdx + Qdy = A(l_{1} + l_{3}\text{构成闭路包围原点})$$

$$\oint_{- l_{2} + l_{3}}^{}Pdx + Qdy = A\left( - l_{2}\text{是}l_{2}\text{的负向与}l_{3}\text{构成闭路包围原点} \right)$$

式①一式②

$$\oint_{l_{1} + l_{3}}^{} - \oint_{- l_{2} + l_{3}}^{} = \oint_{l_{1}}^{} + \oint_{l_{3}}^{} - \oint_{- l_{2}}^{} + \oint_{l_{3}}^{} = \oint_{l_{1}}^{} - \oint_{- l_{2}}^{} = \oint_{l_{1}}^{} + \oint_{l_{2}}^{} = \oint_{l_{1} + l_{3}}^{} = 0$$

即有 $\oint_{l_{1} + l_{2}}^{}Pdx + Qdy \equiv 0\quad(l_{1} + l_{2}$ 构成闭路，但不包围原点围成单连域），

所以积分与路径无关.

记 $P = \frac{- y}{\varphi(x) + y^{2}},Q = \frac{x}{\varphi(x) + y^{2}}$ ，则有 $\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y},(x,y) \neq (0,0)$ .

由 $\frac{\partial P}{\partial y} = \frac{- \varphi(x) + y^{2}}{(\varphi(x) + y^{2})^{2}},\quad\frac{\partial Q}{\partial x} = \frac{\varphi(x) + y^{2} - x\varphi'(x)}{(\varphi(x) + y^{2})^{2}}$ ，得

$- \varphi(x) + y^{2} = \quad\varphi(x) + y^{2} - x\varphi'(x)$ ，即 $x\varphi'(x) = 2\varphi(x)$ ，解出 $\varphi(x) = Cx^{2}$ .

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId186.jpg){width="4.527777777777778in" height="4.138888888888889in"}

由 $\varphi(1) = 1$ 得 $C = 1$ ，所以 $\varphi(x) = x^{2}$ .取 $L$ 为 $x^{2} + y^{2} = 1$ 正向，则

附图 2.10

$$A = \int_{x^{2} + y^{2} = 1}^{}\frac{xdy - ydx}{x^{2} + y^{2}} = \int_{0}^{2\pi}\frac{\cos\theta d\sin\theta - \sin\theta d\cos\theta}{1} = 2\pi$$

7.  解 直线 $AB$ 的方程为 $\frac{x - 1}{0} = \frac{y}{1} = \frac{z}{1}$ ，直线 $AB:\left\{ \begin{matrix}
    x = 1 \\
    y = z
    \end{matrix} \right.\$ 绕 $z$ 轴旋转而成的旋转曲面 $\Sigma$ 的方程为 $x^{2} + y^{2} = 1 + z^{2}$ ，即 $x^{2} + y^{2} - z^{2} = 1$ .

记 $P = xf(xy) - 2x,Q = y^{2} - yf(xy),R = (z + 1)^{2}$ ，则

$$\frac{\partial P}{\partial x} = f(xy) + xyf'(xy) - 2,\quad\frac{\partial Q}{\partial y} = 2y - f(xy) - xyf'(xy),\quad\frac{\partial R}{\partial z} = 2(z + 1)$$

于是 $\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} = 2y + 2z.$

补面 $\sum_{1}^{}$ ： $z = 0(x^{2} + y^{2} \leq 1)$ ，下侧； $\sum_{2}^{}$ ： $z = 1(x^{2} + y^{2} \leq 2)$ ，上侧.由高斯公式，有

$$I_{0} = ∯_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{}Pdydz + Qdzdx + Rdxdy = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV = \iiint_{\Omega}^{}(2y + 2z)dV$$

由对称性知， $\iiint_{\Omega}^{}ydV = 0$ ，利用截面法得

$$\iiint_{\Omega}^{}zdV = \int_{0}^{1}zdz\iint_{x^{2} + y^{2} \leq 1 + z^{2}}^{}d\sigma = \pi\int_{0}^{1}(z + z^{3})dz = \frac{3}{4}\pi$$

故

$$I_{0} = \iint_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{} = \frac{3}{2}\pi.$$

又

$$I_{1} = \iint_{\Sigma_{1}}^{}Pdydz + Qdzdx + Rdxdy = \iint_{\Sigma_{1}}^{}dxdy = - \iint_{x^{2} + y^{2} \leq 1}^{}dxdy = - \pi$$

$$I_{2} = \iint_{\Sigma_{2}}^{}Pdydz + Qdzdx + Rdxdy = \iint_{\Sigma_{2}}^{}4dxdy = \iint_{x^{2} + y^{2} \leq 2}^{}4dxdy = 8\pi$$

所以

$$I = I_{0} - I_{1} - I_{2} = \frac{3}{2}\pi - ( - \pi) - 8\pi = - \frac{11}{2}\pi$$

8.  解 因为 $\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} = y + z + 6$ ，由高斯公式，有

$$I = \iiint_{\Omega}^{}(y + z + 6)dxdydz$$

其中 $\Omega$ 为 S 所围成空间区域.

作变换 $u = x - y + z,v = y - z + x,w = z - x + y$ ，即 $x = \frac{1}{2}(u + v),y = \frac{1}{2}(v + w),z = \frac{1}{2}(u + w)$ ，则 $\Omega$ 变成 $\widetilde{\Omega}:|u| + |v| + |w| \leq 1$ 。且有 $J = \frac{\partial(x,y,z)}{\partial(u,v,w)} = \frac{1}{4}$ 。

所以

$$I = \iiint_{\Omega}^{}\left( \frac{1}{2}u + \frac{1}{2}v + w + 6 \right)\frac{1}{4}dudvdw$$

由于 $\widetilde{\Omega}$ 关于三个坐标面均对称，则

$$I = 0 + \frac{3}{2}\iiint_{\widetilde{\Omega}}^{}dudvdw = \frac{3}{2} \cdot 8 \cdot \frac{1}{3} \cdot \frac{1}{2} \cdot 1 = 2$$

9.  解 因为 $\cos(r,n) = \frac{r \cdot n}{\parallel r \parallel \cdot \parallel n \parallel} = \frac{r \cdot e_{n}}{r}$ ，则

$$I = \iint_{S}^{}\frac{\cos(\mathbf{r},\mathbf{n})}{r^{2}}dS = \iint_{S}^{}\frac{1}{r^{3}}\mathbf{r} \cdot \mathbf{e}_{n}d\mathbf{S} = \iint_{S}^{}\frac{1}{r^{3}}\mathbf{r} \cdot d\mathbf{S}$$

记 S 所围成的区域为 $\Omega$ ，

（1）当曲面 $S$ 不包围原点时， $\frac{1}{r^{3}}\mathbf{r} \in C^{(1)}(\Omega)$ ，由高斯公式，有

$$I = \iiint_{\Omega}^{}\nabla \cdot \frac{1}{r^{3}}rdV = \iiint_{\Omega}^{}\left\lbrack \frac{\partial}{\partial x}\left( \frac{x}{r^{3}} \right) + \frac{\partial}{\partial y}\left( \frac{y}{r^{3}} \right) + \frac{\partial}{\partial z}\left( \frac{z}{r^{3}} \right) \right\rbrack dV = \iiint_{\Omega}^{}0dV = 0$$

（2）当曲面 $S$ 包围原点时， $\frac{1}{r^{3}}r$ 在原点不可导，在 $S$ 内作一内侧球面，

$S_{1}:x^{2} + y^{2} + z^{2} = a^{2}$ ，记 S 与 $S_{1}$ 所围成的区域为 $\Omega_{1}$ ，由高斯公式，有

$$∯_{S + S_{1}}^{}\frac{\cos(\mathbf{r},\mathbf{n})}{r^{2}}dS = I = \iiint_{\Omega_{1}}^{}\left\lbrack \frac{\partial}{\partial x}\left( \frac{x}{r^{3}} \right) + \frac{\partial}{\partial y}\left( \frac{y}{r^{3}} \right) + \frac{\partial}{\partial z}\left( \frac{z}{r^{3}} \right) \right\rbrack dV = \iiint_{\Omega_{1}}^{}0dV = 0$$

则

$$I = - \iint_{S_{1}}^{}\frac{\cos(\mathbf{r},\mathbf{n})}{r^{2}}Cs$$

因为在 $S_{1}$ 上有 $\cos(\mathbf{r},\mathbf{n}) = \cos\pi = - 1$ ，所以

$$I = - \iint_{S_{1}}^{}\frac{- 1}{a^{2}}dS = \frac{1}{a^{2}}4\pi a^{2} = 4\pi$$

## 10. 解 先求曲面积分 A 的值.

由于 $S$ 关于平面 $y = x$ 对称，所以 $\iint_{S}^{}x^{2}zdydz = \iint_{S}^{}y^{2}zdzdx$ ，从而

$$\begin{aligned}
A & = \iint_{S}^{}x^{2}zdydz + y^{2}zdzdx + z^{2}xdxdy = 2\iint_{S}^{}x^{2}zdydz + \iint_{S}^{}z^{2}xdxdy \\
 & = - 2\iint_{D_{yz}}^{}z(az - y^{2})dydz + \iint_{D_{xy}}^{}x \cdot \left( \frac{x^{2} + y^{2}}{a} \right)^{2}dxdy
\end{aligned}$$

其中， $D_{yz} = \left\{ (y,z)|\frac{y^{2}}{a} \leq z \leq a,0 \leq y \leq a \right\},D_{xy} = \{(x,y) \mid x^{2} + y^{2} \leq a^{2},x \geq 0,y \geq 0\}$ 分别是 $S$ 在 $yOz$ 面与 $xOy$ 面上的投影区域.

由于

$$\iint_{D_{yz}}^{}z\left( az - y^{2} \right)dydz = \int_{0}^{a}dy\int_{\frac{y^{2}}{a}}^{a}\left( az^{2} - zy^{2} \right)dz = \frac{4}{21}a^{5}$$

$$\iint_{D_{xy}}^{}x \cdot \left( \frac{x^{2} + y^{2}}{a} \right)^{2}dxdy\overset{\text{极坐标}}{=}\int_{0}^{\frac{\pi}{2}}d\varphi\int_{0}^{a}\rho\cos\varphi \cdot \frac{\rho^{4}}{a^{2}} \cdot \rho d\rho = \frac{1}{7}a^{5}$$

所以

$$A = - 2 \cdot \frac{4}{21}a^{5} + \frac{1}{7}a^{5} = - \frac{5}{21}a^{5}$$

再求函数 $f(x)$

由于 $y\lbrack f(x) + 3e^{2x}\rbrack dx + f'(x)dy$ 是某个函数的全微分，所以有

$$\frac{df'(x)}{dx} = \frac{\partial\left\{ y\lbrack f(x) + 3e^{2x}\rbrack \right\}}{\partial y},\text{即}f^{''}(x) - f(x) = 3e^{2x}.$$

对应的齐次线性微分方程 $f''(x) - f(x) = 0$ 的通解为 $Y = C_{1}e^{x} + C_{2}e^{- x}$ ，易验证 $y^{*} = e^{2x}$ 是非齐次方程（*）的一个特解，所以方程（*）的通解为

$$f(x) = Y + y^{*} = C_{1}e^{x} + C_{2}e^{- x} + e^{2x}$$

利用初始条件 $f(0) = A = - \frac{5}{21}a^{5},f'(0) = - A = \frac{5}{21}a^{5}$ ，得 $\left\{ \begin{matrix}
C_{1} + C_{2} + 1 = - \frac{5}{21}a^{5} \\
C_{1} - C_{2} + 2 = \frac{5}{21}a^{5}
\end{matrix} \right.\$ ，解得 $C_{1} = - \frac{3}{2}$ , $C_{2} = \frac{1}{2} - \frac{5}{21}a^{5}$ 。所以 $f(x) = - \frac{3}{2}e^{x} + \left( \frac{1}{2} - \frac{5}{21}a^{5} \right)e^{- x} + e^{2x}$ 。

## 综合题7

1.  解 对于 $x \in (0,\infty)$ 定义 $g(x) = f(x)f\left( \frac{a}{x} \right)$ ，下面证 $g$ 是一个常值函数.

事实上，在给定的条件下对 $x$ 作代换 $\frac{a}{x}$ ，当 $x > 0$ 时， $f\left( \frac{a}{x} \right)f'(x) = \frac{a}{x}$ ，因而

$$g'(x) = f'(x)f\left( \frac{a}{x} \right) + f(x)f'\left( \frac{a}{x} \right)\left( - \frac{a}{x^{2}} \right) = \frac{a}{x} - \frac{a}{x} = 0$$

所以 $g$ 一个正常数. 记 $g(x) = b$ ，则有

$$b = g(x) = f(x)f\left( \frac{a}{x} \right) = f(x)\left( \frac{a}{x} \cdot \frac{1}{f'(x)} \right) \Rightarrow \frac{f'(x)}{f(x)} = \frac{a}{bx}$$

对两边积分，得

$$\ln f(x) = (a/b)\ln x + \ln c \Rightarrow f(x) = cx^{a/b}(c > 0).$$

由 $b = f(x)f\left( \frac{a}{x} \right)$ ，取x=a得 $c^{2}a^{a/b} = b$ ，消去c后有， $f(x) = \sqrt{b}\left( \frac{x}{\sqrt{a}} \right)^{a/b},(b > 0)$

2.  解 原方程可变为 $\frac{\partial}{\partial y}\left( \frac{\partial z}{\partial x} - \frac{1}{2x} \cdot z \right) = 0$ ，故 $\frac{\partial z}{\partial x} - \frac{1}{2x} \cdot z = f(x)$ ，其中 $f(x)$ 是任意的连续函数。将上述一阶偏微分方程看作关于 $x$ 的一阶线性方程，则

$$z = e^{\int\frac{dx}{2x}}\left( \int f(x)e^{- \int\frac{dx}{2x}}dx + \phi(y) \right) = \sqrt{x}\int f(x)\frac{1}{\sqrt{x}}dx + \sqrt{x}\phi(y)$$

其中 $\phi(y)$ 有连续的二阶导数. 由 $f(x)$ 的任意性, 可设 $\psi(x) = \sqrt{x}\int f(x)\frac{1}{\sqrt{x}}dx$ , 其中 $\psi(y)$ 有连续的二阶导数. 因此该偏微分方程的通解为 $\sqrt{x}\phi(y) + \psi(x)$ , 其中 $\phi(y)$ , $\psi(x)$ 有连续的二阶导数.

3.  证明 因为 $y_{1}(x),y_{2}(x)$ 是两个线性无关的解，则在任何区间上，由 $y_{1}(x),y_{2}(x)$ 构成的朗斯基行列式为

$$W(x) = \left| \begin{matrix}
y_{1}(x) & y_{2}(x) \\
y_{1}'(x) & y_{2}'(x)
\end{matrix} \right| = y_{1}(x)y_{2}'(x) - y_{1}'(x)y_{2}(x) \neq 0$$

不妨设 $\alpha < \beta$ ，此时 $y_{2}(\alpha) \neq 0,y_{2}(\beta) \neq 0$ ，否则与恒有 $W(x) \neq 0$ 相矛盾.

用反证法. 假若在区间 $(\alpha,\beta)$ 上没有 $y_{2}(x)$ 的零点. 令 $F(x) = \frac{y_{1}(x)}{y_{2}(x)}$ ，则 $F(x)$ 在区间 $\lbrack\alpha,\beta\rbrack$ 连续、可导，且 $F(\alpha) = F(\beta) = 0$ 。由罗尔定理可知存在 $\xi \in (\alpha,\beta)$ 使得 $F'(\xi) = 0$ ，即 $F'(\xi) = \frac{y_{1}'(\xi)y_{2}(\xi) - y_{1}(\xi)y_{2}'(\xi)}{y_{2}^{2}(\xi)} = 0$ ，则必有 $W(\xi) = y_{1}(\xi)y_{2}'(\xi) - y_{1}'(\xi)y_{2}(\xi) = 0$ 。这与朗斯基行列式恒不为零相矛盾。故在 $\alpha,\beta$ 之间必存在 $y_{2}(x)$ 的一个零点。

4.  证明 因为 $\mu_{1}(x,y),\mu_{2}(x,y)$ 是方程的积分因子，所以

$$\frac{\partial(\mu_{1}M)}{\partial y} = \frac{\partial(\mu_{1}N)}{\partial x},\frac{\partial(\mu_{2}M)}{\partial y} = \frac{\partial(\mu_{2}N)}{\partial x}$$

由此可以得到 $\frac{1}{\mu_{1}}\left\lbrack M\frac{\partial\mu_{1}}{\partial y} - N\frac{\partial\mu_{1}}{\partial x} \right\rbrack = \frac{\partial N}{\partial x} - \frac{\partial M}{\partial y}$ ，即

$$M\frac{\partial\ln|\mu_{1}|}{\partial y} - N\frac{\partial\ln|\mu_{1}|}{\partial x} = \frac{\partial N}{\partial y} - \frac{\partial M}{\partial y}$$

同理，可得

$$M\frac{\partial\ln|\mu_{2}|}{\partial y} - N\frac{\partial\ln|\mu_{2}|}{\partial x} = \frac{\partial N}{\partial y} - \frac{\partial M}{\partial y}$$

两式相减得到

$$\frac{N}{M} = \frac{\frac{\partial\ln|\mu_{1}/\mu_{2}|}{\partial y}}{\frac{\partial\ln|\mu_{1}/\mu_{2}|}{\partial x}}$$

而 $dx + \frac{N}{M}dy = 0$ ，所以 $dx + \frac{\frac{\partial\ln|\mu_{1}/\mu_{2}|}{\partial y}}{\frac{\partial\ln|\mu_{1}/\mu_{2}|}{\partial x}}dy = 0$ ，即 $\frac{\partial\ln|\mu_{1}/\mu_{2}|}{\partial x}dx + \frac{\partial\ln|\mu_{1}/\mu_{2}|}{\partial y}dy = 0$ ，即 $d(\ln|\mu_{1}/\mu_{2}) = 0$ ，积分得 $\ln|\mu_{1}/\mu_{2}| = C_{1}$ ，从而有 $\mu_{1}/\mu_{2} = C$ ，此即为方程 $M(x,y)dx + N(x,y)dy = 0$ 的通解.

5.  解 （1）设 $r = \sqrt{x^{2} + y^{2}}$ ，则

$$\frac{\partial u}{\partial x} = f'(r)\frac{x}{r},\frac{\partial^{2}u}{\partial x^{2}} = f^{''}(r)\frac{x^{2}}{r^{2}} + f'(r)\frac{r^{2} - x^{2}}{r^{3}}$$

同理

$$\frac{\partial u}{\partial y} = f'(r)\frac{y}{r},\frac{\partial^{2}u}{\partial y^{2}} = f^{''}(r)\frac{y^{2}}{r^{2}} + f'(r)\frac{r^{2} - y^{2}}{r^{3}}$$

而

$$\iint_{s^{2} + t^{2} \leq x^{2} + y^{2}}^{}\frac{1}{1 + s^{2} + t^{2}}dsdt = \int_{0}^{2\pi}d\varphi\int_{0}^{r}\frac{1}{1 + \rho^{2}}\rho d\rho = \pi\ln(1 + r^{2})$$

于是由 $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = \iint_{s^{2} + t^{2} \leq x^{2} + y^{2}}^{}\frac{1}{1 + s^{2} + t^{2}}dsdt$ ，得

$$f^{''}(r) + \frac{1}{r}f'(r) = \pi\ln(1 + r^{2})$$
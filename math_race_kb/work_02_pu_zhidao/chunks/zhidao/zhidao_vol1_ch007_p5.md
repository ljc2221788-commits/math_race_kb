chars=11700 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 数学分析 | part=5/6
$$\begin{matrix}
\int_{0}^{\pi}d\varphi\int_{0}^{2\pi}r^{2}\sin\varphi\left( \frac{\partial u}{\partial x}\cos\theta\sin\varphi + \frac{\partial u}{\partial y}\sin\theta\sin\varphi + \frac{\partial u}{\partial z}\cos\varphi \right)d\theta \\
 = \int_{0}^{\pi}d\varphi\int_{0}^{2\pi}\left( \frac{\partial u}{\partial x}\frac{\partial(y,z)}{\partial(\varphi,\theta)} + \frac{\partial u}{\partial y}\frac{\partial(z,x)}{\partial(\varphi,\theta)} + \frac{\partial u}{\partial z}\frac{\partial(x,y)}{\partial(\varphi,\theta)} \right)d\theta \\
 = \iint_{\Gamma_{r}}^{}\frac{\partial u}{\partial x}dydz + \frac{\partial u}{\partial y}dzdx + \frac{\partial u}{\partial z}dxdy \\
 = \iiint_{x^{2} + y^{2} + z^{2} \leq r^{2}}^{}\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} + \frac{\partial^{2}u}{\partial z^{2}} \right)dxdydz = 0,
\end{matrix}$$

其中，第二个等式中的 $\Gamma_{r}$ 的正方向为球面的外法线方向，第三个等式成立是由于高斯公式的缘故。于是， $f'(r) = \frac{2}{r}f(r)$ ，解之得 $f(r) = cr^{2}$ 。因而，

$$c = \frac{f(r)}{r^{2}} = \frac{1}{r^{2}}\iint_{\Gamma_{r}}^{}u(x,y,z)dS = \frac{1}{r^{2}}\int_{0}^{2\pi}d\theta\int_{0}^{\pi}ur^{2}\sin\varphi d\varphi = \int_{0}^{2\pi}d\theta\int_{0}^{\pi}u\sin\varphi d\varphi,$$

令 $r \rightarrow 0^{+}$ 立即可得 $c = 4\pi u(x_{0},y_{0},z_{0})$ .

注 许多文献中将满足拉普拉斯方程的函数称为调和函数, 将此题的结论称为平均值定理. 利用平均值定理可以证明: 闭区域上非常值的调和函数不可能在区域的内部达到最大值. 此题的结论是下面结果的特例. 若函数 $u(x,y,z)$ 是在由光滑曲面 $S$ 所包围着的有界闭区域 $V$ 内的调和函数, $(x_{0},y_{0},z_{0})$ 是区域的内点, 则

$$u(x_{0},y_{0},z_{0}) = \frac{1}{4\pi}\iint_{S}^{}\left( u\frac{\mathbf{r} \cdot \mathbf{n}}{r^{3}} + \frac{1}{r}\frac{\partial u}{\partial n} \right)du,$$

其中， $r = \left\lbrack x - x_{0},y - y_{0},z - z_{0} \right\rbrack,r = \sqrt{(x - x_{0})^{2} + (y - y_{0})^{2} + (z - z_{0})^{2}}$ ，n 是曲面 S 上点 $(x,y,z)$ 处的外法线向量.

例8.10 求积分 $\int_{0}^{\infty}\frac{\sin x}{x}dx$ 的值.

解记

$$I(t) = \int_{0}^{\infty}e^{- tx}\frac{\sin x}{x}dx,t > 0,f(x,t) = \left\{ \begin{matrix}
e^{- tx}\frac{\sin x}{x}, & x \neq 0 \\
e^{- t}, & x = 0
\end{matrix}, \right.\ $$

则 $I(t) = \int_{0}^{\infty}f(x,t)dx$ 是含参变量的广义积分，此广义积分在 $\lbrack 0,\infty)$ 上一致收敛，从而 $I(t)$ 为 $\lbrack 0,\infty)$ 上的连续函数，

$$I(0) = \lim_{t \rightarrow 0}\int_{0}^{\infty}f(x,t)dx,$$

又由一致收敛的性质有

$$I'(t) = - \int_{0}^{\infty}e^{- tx}\sin xdx = a(t),$$

由于

$$\begin{aligned}
a(t) & = e^{- tx}\cos x\left|_{0}^{\infty} - \int_{0}^{\infty}\cos x( - t)e^{- tx}dx \right.\  = - 1 + t\int_{0}^{\infty}\cos xe^{- tx}dx \\
 & = - 1 + t\sin xe^{- tx}\left|_{0}^{\infty} + t^{2}\int_{0}^{\infty}\sin xe^{- tx}dx \right.\  = - 1 - t^{2}a(t),
\end{aligned}$$

$$a(t) = I'(t) = - \frac{1}{1 + t^{2}},\quad I(t) = - \arctan t + c,$$

得

$$I(t) = - \arctan t + c.$$

又由

$$\mid I(t) \mid \leq \int_{0}^{\infty}e^{- tx}dx = \frac{1}{t} \rightarrow 0,\quad t \rightarrow \infty,$$

可得 $c = \frac{\pi}{2}$ ，于是有

$$I(0) = \frac{\pi}{2} = \int_{0}^{\infty}\frac{\sin x}{x}dx.$$

例8.11 求积分 $\int_{0}^{\infty}\frac{\sin^{2n + 1}x}{x}dx$ ，其中 $n$ 为自然数（已知 $\int_{0}^{\infty}\frac{\sin x}{x}dx = \frac{\pi}{2}$

解 不难用归纳法证明,对于任意的自然数 n,有如下表达式

$$\sin^{2n + 1}x = \sum_{k = 1}^{n + 1}d_{k}\sin(2k - 1)x,$$

又，对任意的 $\alpha > 0$ 有

$$\int_{0}^{\infty}\frac{\sin\alpha x}{x}dx = \frac{\pi}{2},$$

于是有

$$\int_{0}^{\infty}\frac{\sin^{2n + 1}x}{x}dx = \frac{\pi}{2}\sum_{k = 1}^{n + 1}d_{k}.$$

又设

$$\sin^{2n - 1}x = \sum_{k = 1}^{n}c_{k}\sin(2k - 1)x,$$

则有

$$\begin{aligned}
\sin^{2n + 1}x & = \sum_{k = 1}^{n}c_{k}\sin(2k - 1)x \cdot \frac{1 - \cos 2x}{2} \\
 & = \frac{1}{2}\sum_{k = 1}^{n}c_{k}\sin(2k - 1)x - \frac{1}{2}\sum_{k = 1}^{n}c_{k}\sin(2k - 1)x \cdot \cos x \\
 & = \frac{1}{2}\sum_{k = 1}^{n}c_{k}\sin(2k - 1)x - \frac{1}{4}\sum_{k = 1}^{n}c_{k}\sin(2k + 1)x - \frac{1}{4}\sum_{k = 1}^{n}c_{k}\sin(2k - 3)x \\
 & = \frac{1}{2}\sum_{k = 1}^{n}c_{k}\sin(2k - 1)x - \frac{1}{4}\sum_{k = 2}^{n + 1}c_{k - 1}\sin(2k - 1)x \\
 & - \frac{1}{4}\sum_{k = 0}^{n - 1}c_{k + 1}\sin(2k - 1)x \\
 & = \left( \frac{3}{4}c_{1} - \frac{1}{4}c_{2} \right)\sin x + \sum_{k = 2}^{n - 1}\left( \frac{1}{2}c_{k} - \frac{1}{4}c_{k - 1} - \frac{1}{4}c_{k + 1} \right)\sin(2k - 1)x \\
 & + \left( \frac{1}{2}c_{n} - \frac{1}{4}c_{n - 1} \right)\sin(2n - 1)x - \frac{1}{4}c_{n}\sin(2n + 1)x,
\end{aligned}$$

于是有

$$d_{1} = \frac{1}{2}c_{1} - \frac{1}{4}c_{1} - \frac{1}{4}c_{2} + \frac{1}{2}c_{1},$$

$$d_{k} = \frac{1}{2}c_{k} - \frac{1}{4}c_{k - 1} - \frac{1}{4}c_{k + 1},\quad k = 2,3,\ldots,n - 1,$$

$$d_{n} = \frac{1}{2}c_{n} - \frac{1}{4}c_{n - 1},$$

$$d_{n + 1} = - \frac{1}{4}c_{n}.$$

故有

$$\sum_{k = 1}^{n + 1}d_{k} = \frac{1}{2}c_{1},$$

$$c_{1} = \frac{1}{\pi}\int_{- \pi}^{\pi}\sin^{2n - 1}x\sin xdx = \frac{4}{\pi}\int_{0}^{\frac{\pi}{2}}\sin^{2n}xdx = \frac{1 \cdot 3 \cdot 5 \cdot \cdots \cdot (2n - 1)}{2^{n - 1}n!},$$

从而

$$\int_{0}^{\infty}\frac{\sin^{2n + 1}x}{x}dx = \frac{1 \cdot 3 \cdot 5 \cdot \cdots \cdot (2n - 1)}{2^{n + 1}n!}\pi.$$

例8.12 求积分 $\int_{0}^{\infty}\sin x^{2}dx$ 的值.

解 方法1 令 $P(x,y) = e^{\frac{- x^{2} + y^{2}}{2}}\cos(xy),Q(x,y) = - e^{\frac{- x^{2} + y^{2}}{2}}\sin(xy)$ ，

$$P(x,y),Q(x,y)$$

$$e^{- \frac{z^{2}}{2}}$$

虚部，从而有 $\frac{\partial P}{\partial y} = - \frac{\partial Q}{\partial x},\frac{\partial P}{\partial x} = \frac{\partial Q}{\partial y}$ ，考虑如下积分 $\oint_{l}^{}Pdx - Qdy$ 及 $\oint_{l}^{}Qdx + Pdy$ ，其中 $l$ 为如下封闭曲线：从原点沿 $x$ 轴到点 $(n,0)$ ，再沿直线到点 $(n,n)$ ，再沿直线到原点，如图8.1所示。

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId90.jpg){width="6.0in" height="5.019354768153981in"}

由格林公式有 $\oint_{l}^{}Pdx - Qdy = \oint_{l}^{}Qdx + Pdy = 0.$

图8.1

注意到

$$\oint_{l}^{}Pdx - Qdy = \int_{0}^{n}e^{- \frac{x^{2}}{2}}dx - \int_{0}^{n}e^{\frac{y^{2} - n^{2}}{2}}\sin nydy + \int_{n}^{0}(\cos x^{2} + \sin x^{2})dx = 0,$$

故有

$$\begin{aligned}
\int_{0}^{\infty}(\cos x^{2} + \sin x^{2})dx & = \lim_{n \rightarrow \infty}\int_{0}^{n}(\cos x^{2} + \sin x^{2})dx = \int_{0}^{\infty}e^{- \frac{x^{2}}{2}}dx \\
 & - \lim_{n \rightarrow \infty}\int_{0}^{n}e^{\frac{y^{2} - n^{2}}{2}}\sin nydy.
\end{aligned}$$

考虑积分

$$\begin{aligned}
\int_{0}^{n}e^{\frac{y^{2} - n^{2}}{2}}\sin nydy & = - \left. \ \frac{\cos ny}{n}e^{\frac{y^{2} - n^{2}}{2}} \right|_{0}^{n} + \frac{2e^{- \frac{n^{2}}{2}}}{n}\int_{0}^{n}ye^{\frac{y^{2}}{2}}\cos nydy \\
 & = - \frac{1}{n}e^{- \frac{n^{2}}{2}} + \frac{\cos n^{2}}{n} + \frac{2e^{- \frac{n^{2}}{2}}}{n}\int_{0}^{n}ye^{\frac{y^{2}}{2}}\cos nydy,
\end{aligned}$$

于是有

$$\left| \int_{0}^{n}e^{\frac{y^{2} - n^{2}}{2}}\sin nydy \right| \leq \frac{1}{n} + \frac{1}{n}e^{- \frac{n^{2}}{2}} + \frac{2}{n}(1 - e^{- \frac{n^{2}}{2}}) \rightarrow 0,\quad n \rightarrow \infty,$$

而

$$\int_{0}^{\infty}e^{- \frac{x^{2}}{2}}dx = \frac{\sqrt{2\pi}}{2}$$

$$\int_{0}^{\infty}(\cos x^{2} + \sin x^{2})dx = \frac{\sqrt{2\pi}}{2}.$$

考虑另一积分

$$\oint_{l}^{}Qdx + Pdy = \int_{0}^{n}e^{\frac{y^{2} - n^{2}}{2}}\cos nydy + \int_{n}^{0}(\cos x^{2} - \sin x^{2})dx = 0,$$

同上可证

$$\lim_{n \rightarrow \infty}\int_{0}^{n}e^{\frac{y^{2} - n^{2}}{2}}\cos nydy = 0,\quad\int_{0}^{\infty}\sin x^{2}dx = \int_{0}^{\infty}\cos x^{2}dx = \frac{\sqrt{2\pi}}{4}.$$

方法2 $\int_{0}^{\infty}\sin x^{2}dx = \frac{1}{2}\int_{0}^{\infty}\frac{\sin u}{\sqrt{u}}du$ ，由狄利克雷判别法知此广义积分存在.由

$$\frac{1}{\sqrt{u}} = \frac{2}{\sqrt{\pi}}\int_{0}^{\infty}e^{- uy^{2}}dy,$$

$t > 0$ 时，考虑

$$\begin{aligned}
I(t) & = \int_{0}^{\infty}\frac{\sin u}{\sqrt{u}}e^{- tu}du = 2\int_{0}^{\infty}\frac{\sin u}{\sqrt{\pi}}e^{- tu}\left( \int_{0}^{\infty}e^{- uy^{2}}dy \right)du \\
 & = \frac{2}{\sqrt{\pi}}\int_{0}^{\infty}{\int_{0}^{\infty}(}\sin ue^{- u(t + y^{2})}du)dy,
\end{aligned}$$

因

$$\begin{aligned}
 & \int_{0}^{\infty}\sin ue^{- au}du = - \cos ue^{- au}|_{0}^{\infty} + \int_{0}^{\infty}( - a\cos u)e^{- au}du \\
 & \quad\quad = 1 - \int_{0}^{\infty}a^{2}\sin ue^{- au}du,
\end{aligned}$$

故有

$$\int_{0}^{\infty}\sin ue^{- au}du = \frac{1}{1 + a^{2}},$$

于是

$$\int_{0}^{\infty}\frac{\sin u}{\sqrt{u}}e^{- tu}du = \frac{2}{\sqrt{\pi}}\int_{0}^{\infty}\frac{1}{1 + (t + y^{2})^{2}}dy,$$

由于 $I(t)$ 关于 t 连续, 故有

$$\begin{aligned}
\int_{0}^{\infty}\sin x^{2}dx & = \frac{1}{2}\lim_{t \rightarrow 0}\int_{0}^{\infty}\frac{\sin u}{\sqrt{u}}e^{- tu}du = \frac{1}{\sqrt{\pi}}\int_{0}^{\infty}\frac{1}{1 + y^{4}}dy \\
 & = \frac{1}{2\sqrt{\pi}}\int_{0}^{\infty}\frac{1 + y^{2}}{1 + y^{4}}dy = \frac{1}{4\sqrt{\pi}}\int_{0}^{\infty}\frac{2(1 + y^{2})}{(y^{2} + \sqrt{2}y + 1)(y^{2} - \sqrt{2}y + 1)}dy \\
 & = \frac{1}{4\sqrt{\pi}}\left( \int_{0}^{\infty}\frac{1}{y^{2} + \sqrt{2}y + 1}dy + \int_{0}^{\infty}\frac{1}{y^{2} - \sqrt{2}y + 1}dy \right) \\
 & = \frac{1}{4\sqrt{\pi}}\left\lbrack \int_{0}^{\infty}\frac{1}{\left( y + \frac{\sqrt{2}}{2} \right)^{2} + \frac{1}{2}}dy + \int_{0}^{\infty}\frac{1}{\left( y - \frac{\sqrt{2}}{2} \right)^{2} + \frac{1}{2}}dy \right\rbrack = \frac{\sqrt{2\pi}}{4}.
\end{aligned}$$

注 关于某些特殊积分值的求法,利用含参变量广义积分或结合复变函数的有关知识和格林公式常常是比较有效的方法.

例8.13 讨论积分 $\int_{0}^{\infty}x^{\alpha}\sin x^{\beta}dx$ 的收敛性.

解 设 $I = \int_{0}^{\infty}x^{\alpha}\sin x^{\beta}dx,\beta = 0$ 时， $I = \int_{0}^{\infty}x^{\alpha}\sin 1\ dx = \int_{0}^{1}x^{\alpha}\sin 1\ dx + \int_{1}^{\infty}x^{\alpha}\sin 1\ dx = I_{1} + I_{2},\alpha < - 1$ 时， $I_{1}$ 发散， $\alpha \geq - 1$ 时， $I_{2}$ 发散，故 $\beta = 0$ 时，积分发散； $\beta \neq 0$ 时，若 $\beta > 0$ ，则 $I = \frac{1}{\beta}\int_{0}^{\infty}t^{\frac{\alpha + 1 - \beta}{\beta}}\sin t\ dt$ ；若 $\beta < 0$ ，则 $I = - \frac{1}{\beta}\int_{0}^{\infty}t^{\frac{\alpha + 1 - \beta}{\beta}}\sin t\ dt$ ，于是有， $I = \frac{1}{|\beta|}\int_{0}^{\infty}t^{\frac{\alpha + 1 - \beta}{\beta}}\sin t\ dt = \frac{1}{|\beta|}\int_{0}^{1}t^{\frac{\alpha + 1 - \beta}{\beta}}\sin t\ dt + \frac{1}{|\beta|}\int_{1}^{\infty}t^{\frac{\alpha + 1 - \beta}{\beta}}\sin t\ dt = I_{1} + I_{2}$ ，令 $k = \frac{\alpha + 1 - \beta}{\beta}$ ，则 $I_{1}$ 与 $\int_{0}^{1}t^{k + 1}\ dt$ 同敛散，即有 $k + 1 > - 1$ 时， $I_{1}$ 收敛， $k \leq - 2$ 时， $I_{1}$ 发散。又 $k < 0$ 时， $\lim_{t \rightarrow \infty}t^{k} = 0$ ，且单调，由狄利克雷判别法知 $I_{2}$ 收敛； $k \geq 0$ ，显然有 $I_{2}$ 发散。综上所述 $- 2 < k < 0$ 时积分收敛，反之发散，即 $\left| \frac{\alpha + 1}{\beta} \right| < 1$ 时收敛，反之发散。

例 8.14 计算积分 $\iiint_{V}^{}|x + y + 2z| \cdot |4x + 4y - z|dxdydz$ ，其中 $V:x^{2} + y^{2} + \frac{z^{2}}{4^{2}} \leq 1.$

解 作变换：

$$x = u,\quad y = v,\quad z = 2w,$$

得原式 $= 2\iiint_{u^{2} + v^{2} + w^{2} \leq 1}^{}|u + v + 4w| \cdot |4u + 4v - 2w|dudvdw.$

设 $X = \frac{1}{3\sqrt{2}}\lbrack 1,1,4\rbrack^{T},Y = \frac{1}{6}\lbrack 4,4, - 2\rbrack^{T}$ ，则 $X,Y$ 为两正交的单位向量，取单位向量 $Z = (\alpha,\beta,\gamma)^{T}$ ，使得 $X,Y,Z$ 两两正交，作变换

$$x = \frac{1}{3\sqrt{2}}(u + v + 4w),\quad y = \frac{1}{6}(4u + 4v - 2w),\quad z = \alpha u + \beta v + \gamma w,$$

则此变换为正交变换，故

$$\begin{aligned}
\text{原式} & = 36\sqrt{2}\iiint_{x^{2} + y^{2} + z^{2} \leq 1}^{}|xy|dxdydz = 288\sqrt{2}\int_{0}^{\frac{\pi}{2}}\sin\theta\cos\theta d\theta\int_{0}^{1}\rho^{3}\sqrt{1 - \rho^{2}}d\rho \\
 & = \frac{142}{5}\sqrt{2}.
\end{aligned}$$

例8.15 研究如下广义积分

$$\Gamma(\alpha)\overset{def}{=}\int_{0}^{\infty}x^{\alpha - 1}e^{- x}dx,$$

此积分在 $\alpha > 0$ 收敛.

$$B(a,b)\overset{def}{=}\int_{0}^{\infty}x^{a - 1}(1 - x)^{b - 1}dx,$$

此积分在 $a > 0,b > 0$ 收敛，证明：(1) $\Gamma(\alpha + 1) = \Gamma(\alpha),\Gamma(n) = n!$ ;

(2) $B(p + 1,q + 1) = \frac{q}{p + 1 + q}B(p + 1,q)$ ;

(3) $B(p,q) = \frac{\Gamma(p)\Gamma(q)}{\Gamma(p + q)}.$

证

(1) $\Gamma(\alpha + 1) = \int_{0}^{\infty}x^{\alpha + 1}e^{- x}dx = - e^{- x}x^{\alpha + 1}|_{0}^{\infty} + (\alpha + 1)\int_{0}^{\infty}x^{\alpha}e^{- x}dx$ $= (\alpha + 1)\Gamma(\alpha)$ , 故有 $\Gamma(n) = (n - 1)!$ .

$$\begin{aligned}
B(p + 1,q + 1) & = \int_{0}^{1}x^{p}(1 - x)^{q}dx = \frac{1}{p + 1}x^{p + 1}(1 - x)^{q}|_{0}^{1} \\
 & \quad + \frac{q}{p + 1}\int_{0}^{1}x^{p + 1}(1 - x)^{q - 1}dx \\
 & = \frac{q}{p + 1}\int_{0}^{1}x^{p + 1}(1 - x)^{q - 1}dx = \frac{q}{p + 1}(B(p + 1,q) \\
 & \quad - B(p + 1,q + 1)),
\end{aligned}$$

故有
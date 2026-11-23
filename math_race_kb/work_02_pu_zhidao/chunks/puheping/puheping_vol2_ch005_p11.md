chars=11580 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=11/14
若存在 $(x_{0},y_{0}) \in D$ ，有 $f(x_{0},y_{0}) \neq 0$ ，不妨设 $f(x_{0},y_{0}) > 0$ ，由 $f(x,y)$ 连续，故存在包含 $(x_{0},y_{0})$ 且全部位于 $D$ 内的正方形 $D'$ : $c \leq x \leq d,h \leq y \leq k$ ，使在 $D'$ 上 $f(x,y) > 0$ 。故

$$\iint_{D'}^{}f(x,y)dxdy > 0$$

另一方面， $\iint_{D'}^{}f(x,y)dxdy = I(d,k) - I(d,h) - I(c,k) + I(c,h) = 0$ ，矛盾.故在 $D$ 上 $f(x,y) \equiv 0$

12. 解 记旋转曲面为 $S$ ，过 $S$ 上任一点 $P(x,y,z)$ 作 $z$ 轴的垂平面交 $\Gamma$ 于点 $P_{0}(x_{0},y_{0},z_{0})$ ，则有

$$\left\{ \begin{matrix}
x^{2} + y^{2} = x_{0}^{2} + y_{0}^{2} \\
z = z_{0}
\end{matrix} \right.\ $$

并且

$$\left\{ \begin{matrix}
x_{0}^{2} + z_{0}^{2} = x_{0} \\
y_{0} = \sqrt{x_{0}^{2} + z_{0}^{2}}
\end{matrix} \right.\ $$

由②式可得

$$x_{0}^{2} + y_{0}^{2} = 1 \pm \sqrt{1 - 4z_{0}^{2}} - z_{0}^{2}$$

将①式代入②式整理可得曲面 S 的方程为

$$(x^{2} + y^{2} + z^{2} - 1)^{2} = 1 - 4z^{2}$$

在球坐标系中，曲面的方程为 S: $r^{2} = 2 - 4\cos^{2}\theta$ ，S 所围成的区域为

则

$$\begin{matrix}
\Omega:0 \leq r \leq \sqrt{2 - 4\cos^{2}\theta},\frac{\pi}{4} \leq \theta \leq \frac{3\pi}{4},0 \leq \varphi \leq 2\pi \\
I = \iiint_{\Omega}^{}\sqrt{x^{2} + y^{2} + z^{2}}dxdydz = \int_{0}^{2\pi}d\varphi\int_{\frac{\pi}{4}}^{\frac{3\pi}{4}}d\theta\int_{0}^{\sqrt{2 - 4\cos^{2}\theta}}r^{3}\sin\theta dr \\
 = \frac{\pi}{2}\int_{\frac{\pi}{4}}^{\frac{3\pi}{4}}\sin\theta \cdot (2 - 4\cos^{2}\theta)^{2}d\theta = \frac{16}{15}\sqrt{2}\pi
\end{matrix}$$

13. 解 由球坐标和极坐标变换，分别可得

$$\begin{aligned}
F(t) & = \int_{0}^{2\pi}d\varphi\int_{0}^{\pi}d\theta\int_{0}^{t}f(r)r^{2}\sin\theta dr = 4\pi\int_{0}^{t}f(r)r^{2}dr \\
G(T) & = \int_{0}^{2\pi}d\varphi\int_{0}^{t}f(r)rdr = 2\pi\int_{0}^{t}f(r)rdr
\end{aligned}$$

由于 $\lim_{x \rightarrow + \infty}\frac{xf'(x)}{f(x)} = c > 0$ ，存在 $X_{0} > 0$ 使得当 $x > X_{0}$ ， $f(x)$ 与 $f'(x)$ 同号。而由 $f(x) \neq 0$ 及函数的连续性可知 $f(x)$ 定号。当 $f(x) > 0$ ， $f(x)$ 单调递增，故 $\lim_{t \rightarrow + \infty}F(t) = + \infty$ 且 $\lim_{t \rightarrow + \infty}G(t) = + \infty$ 。而当 $f(x) < 0$ ， $f(x)$ 单调递减，故 $\lim_{t \rightarrow + \infty}F(t) = - \infty$ 且 $\lim_{t \rightarrow + \infty}G(t) = - \infty$ 。

这样，由洛必达法则得

$$\lim_{t \rightarrow + \infty}\frac{F(t)}{tG(t)} = \lim_{t \rightarrow + \infty}\frac{2\int_{0}^{t}f(r)r^{2}dr}{t\int_{0}^{t}f(r)rdr} = \lim_{t \rightarrow + \infty}\frac{2t^{2}f(t)}{t^{2}f(t) + \int_{0}^{t}f(r)rdr}$$

由前所述可知，后一个分式是 $\frac{\infty}{\infty}$ 不定型. 再由洛必达法则得

$$\lim_{t \rightarrow + \infty}\frac{F(t)}{tG(t)} = \lim_{t \rightarrow + \infty}\frac{4tf(t) + 2t^{2}f'(t)}{3tf(t) + t^{2}f'(t)} = \lim_{t \rightarrow + \infty}\frac{4 + \frac{2tf'(t)}{f(t)}}{3 + \frac{tf'(t)}{f(t)}} = \frac{4 + 2c}{3 + c}$$

从而得到 $h(t) = \frac{(4 + 2c)t}{3 + c}$ 为所求函数.

14. 解 设 $(x,y,z)$ 是椭球上的任一点，该点到直线L的距离为

$$d = \sqrt{x^{2} + y^{2} + z^{2} - \lbrack(x,y,z) \cdot (l,m,n)\rbrack^{2}} = \sqrt{x^{2} + y^{2} + z^{2} - (lx + my + nz)^{2}}$$

椭球对直线 L 的转动惯量为

$$\begin{matrix}
I = \iiint_{\Omega}^{}d^{2}dV = \iiint_{\Omega}^{}\lbrack x^{2} + y^{2} + z^{2} - (lx + my + nz)^{2}\rbrack dV \\
 = \iiint_{\Omega}^{}\lbrack(1 - l^{2})x^{2} + (1 - m^{2})y^{2} + (1 - n^{2})z^{2} - 2lmxy - 2mnyz - 2nlzx\rbrack dV
\end{matrix}$$

由于椭球区域 $\Omega$ 关于三个坐标面均对称，所以

$$\iiint_{\Omega}^{}xydV = \iiint_{\Omega}^{}yzdV = \iiint_{\Omega}^{}zxdV = 0$$

所以

$$I = \iiint_{\Omega}^{}\lbrack(1 - l^{2})x^{2} + (1 - m^{2})y^{2} + (1 - n^{2})z^{2}\rbrack dxdydz$$

由平行截面法，可得

$$\iiint_{\Omega}^{}x^{2}dxdydz = \int_{- a}^{a}x^{2}dx\iint_{D_{x}}^{}dydz = \int_{- a}^{a}x^{2}\pi bc\left( 1 - \frac{x^{2}}{a^{2}} \right)dx = \frac{4}{15}\pi a^{3}bc$$

利用对称性，有 $\iiint_{\Omega}^{}y^{2}\, dx\, dy\, dz = \frac{4}{15}\pi a^{3}bc,\iiint_{\Omega}^{}z^{2}\, dx\, dy\, dz = \frac{4}{15}\pi a^{3}bc$

从而 $I = \frac{4}{15}\pi abc\lbrack(1 - l^{2})a^{2} + (1 - m^{2})b^{2} + (1 - n^{2})c^{2}\rbrack$

故当 n=1 时 $(l = m = 0)$ ，绕 z 轴（短轴）的转动惯量 I 最大， $I_{\max} = \frac{4}{15}\pi abc(a^{2} + b^{2})$ ;

当 l=1 时 $(m = n = 0)$ ，绕 x 轴（长轴）的转动惯量 I 最小， $I_{\min} = \frac{4}{15}\pi abc(b^{2} + c^{2})$ .

15. 解 用微元法. 在 $L_{1}$ 上任一点 $(x,y)$ 取弧长微元 $ds$ , $ds$ 绕 $L_{2}$ 旋转所得曲面可近似看成锥面,

其面积为 $dA = 2\pi rds$ ，其中 $r = \frac{\left| y - \frac{4}{3}x \right|}{\sqrt{1 + \left( \frac{4}{3} \right)^{2}}} = \frac{|3y - 4x|}{5}$ 为点 $(x,y)$ 到 $L_{2}$ 的距离.

所以，所求旋转曲面的面积为

$$\begin{matrix}
A = \int_{L_{1}}^{}2\pi rds = 2\pi\int_{L_{1}}^{}\frac{|3y - 4x|}{5}ds \\
 = 2\pi\int_{L_{1}}^{1}\frac{\left| x^{3} + 6x - 4x \right|}{5}\sqrt{1 + \left( \frac{1}{3}x^{3} + 2x \right)^{'2}}dx \\
 = \frac{2\pi}{5}\int_{0}^{1}(x^{3} + 2x)\sqrt{x^{4} + 4x^{2} + 5}dx = \frac{\pi}{15}(x^{4} + 4x^{2} + 5)^{3/2}|_{0}^{1} = \frac{\sqrt{5}(2\sqrt{2} - 1)}{3}\pi
\end{matrix}$$

16. 证明 先将对弧长的曲线积分化为定积分:

$$I = \int_{C}^{}xds = \int_{0}^{\pi}x\sqrt{1 + \cos^{2}x}dx = \frac{\pi}{2}\int_{0}^{\pi}\sqrt{1 + \cos^{2}x}dx$$

方法1 因为 $\sqrt{1 + \cos^{2}x} \leq \sqrt{2}$ ， $1 + \cos^{2}x \leq \sqrt{2}\sqrt{1 + \cos^{2}x}$ ，则

$$\frac{\sqrt{2}}{2}\left( 1 + \cos^{2}x \right) \leq \sqrt{1 + \cos^{2}x} \leq \sqrt{2}$$

有

$$\frac{3\sqrt{2}}{4}\pi = \int_{0}^{\pi}\frac{\sqrt{2}}{2}(1 + \cos^{2}x)dx \leq \int_{0}^{\pi}\sqrt{1 + \cos^{2}x}dx \leq \int_{0}^{\pi}\sqrt{2}dx = \sqrt{2}\pi$$

因此

$$\frac{3\sqrt{2}}{8}\pi^{2} \leq \int_{C}^{}xds \leq \frac{\sqrt{2}}{2}\pi^{2}$$

方法 2 由泰勒公式，易得

$$\sqrt{1 + \cos^{2}x} \geq 1 + \frac{1}{2}\cos^{2}x + \frac{\frac{1}{2}\left( \frac{1}{2} - 1 \right)}{2!}\cos^{4}x = 1 + \frac{1}{2}\cos^{2}x - \frac{1}{8}\cos^{4}x$$

则

$$\begin{matrix}
I = \frac{\pi}{2}\int_{0}^{\pi}\sqrt{1 + \cos^{2}x}dx \geq \frac{\pi}{2}\int_{0}^{\pi}\left( 1 + \frac{1}{2}\cos^{2}x - \frac{1}{8}\cos^{4}x \right)dx \\
 = \pi\int_{0}^{\frac{\pi}{2}}\left( 1 + \frac{1}{2}\cos^{2}x - \frac{1}{8}\cos^{4}x \right)dx \\
 = \pi\left( 1 + \frac{1}{2} \cdot \frac{1}{2} - \frac{1}{8} \cdot \frac{3 \cdot 1}{4 \cdot 2} \right)\frac{\pi}{2} = \frac{77}{8 \cdot 16}\pi^{2} > \frac{3\sqrt{2}}{8}\pi^{2}
\end{matrix}$$

17. 解 $\Sigma$ 是球面，球心坐标为 $(1,1,1)$ ，半径为 $\sqrt{3}$ 。由对称性得

$$\begin{matrix}
I = ∯_{\Sigma}^{}(x^{2} + y^{2})dS + 2∯_{\Sigma}^{}(x + y)dS + 2∯_{\Sigma}^{}xydS + ∯_{\Sigma}^{}dS \\
 = \frac{2}{3}∯_{\Sigma}^{}(x^{2} + y^{2} + z^{2})dS + 2 \cdot \frac{2}{3}∯_{\Sigma}^{}(x + y + z)dS + 2∯_{\Sigma}^{}(x - 1)ydS + 2∯_{\Sigma}^{}ydS + ∯_{\Sigma}^{}dS \\
 = \frac{8}{3}∯_{\Sigma}^{}(x + y + z)dS + 2∯_{\Sigma}^{}(x - 1)ydS + 2∯_{\Sigma}^{}ydS + ∯_{\Sigma}^{}dS \\
 = 2∯_{\Sigma}^{}(x - 1)ydS + 10∯_{\Sigma}^{}ydS + ∯_{\Sigma}^{}dS
\end{matrix}$$

由于球面关于平面 $x - 1 = 0$ 对称，所以 $∯_{\Sigma}^{}(x - 1)ydS = 0$ 。

由球面的形心公式可得 $∯_{\Sigma}^{}y\, dS = \overline{y}\iint_{\Sigma}^{}dS = 1 \cdot 4\pi(\sqrt{3})^{2} = 12\pi$

所以

$$I = 0 + 10 \cdot 12\pi + 4\pi(\sqrt{3})^{2} = 132\pi$$

18. 解 当 $M_{0} = (0,0,0)$ 时， $\rho = a$ ， $I = \frac{1}{a}\iint_{\Sigma}^{}dS = 4\pi a$

当 $M_{0} \neq (0,0,0)$ 时，令 $r_{0} = \sqrt{x_{0}^{2} + y_{0}^{2} + z_{0}^{2}}$ ，由球面的对称性，不妨设 $M_{0} = (0,0,r_{0})$ ，设 $P(x,y,z)$ 为球面上的一点，利用球面坐标，有

$$\rho = \sqrt{a^{2} - 2ar_{0}\cos\theta + r_{0}^{2}}\text{, 且}dS = a^{2}\sin\theta d\varphi d\theta,0 \leq \varphi \leq 2\pi,0 \leq \theta \leq \pi.$$

于是

$$\begin{matrix}
I = \iint_{\Sigma}^{}\frac{dS}{\rho} = \iint_{D}^{}\frac{a^{2}\sin\theta d\varphi d\theta}{\sqrt{a^{2} - 2ar_{0}\cos\theta + r_{0}^{2}}} = a^{2}\int_{0}^{2\pi}d\varphi\int_{0}^{\pi}\frac{\sin\theta}{\sqrt{a^{2} - 2ar_{0}\cos\theta + r_{0}^{2}}}d\theta \\
 = 2\pi a^{2}\int_{0}^{\pi}\frac{\sin\theta}{\sqrt{a^{2} - 2ar_{0}\cos\theta + r_{0}^{2}}}d\theta = \frac{2\pi a}{r_{0}}\sqrt{a^{2} - 2ar_{0}\cos\theta + r_{0}^{2}}|_{0}^{\pi} = \left\{ \begin{matrix}
4\pi a, & r_{0} \leq a \\
\frac{4\pi a^{2}}{r_{0}}, & r_{0} > a.
\end{matrix} \right.\ 
\end{matrix}$$

## 综合题6

1.  解 这里 $P = \frac{x}{x^{2} + 4y^{2}},Q = \frac{- ky}{x^{2} + 4y^{2}}$ . 有

$$\frac{\partial P}{\partial y} = \frac{- 8xy}{\left( x^{2} + 4y^{2} \right)^{2}},\frac{\partial Q}{\partial x} = \frac{2kxy}{\left( x^{2} + 4y^{2} \right)^{2}}$$

讨论:

（1）当 $k \neq - 4$ 时， $\frac{\partial P}{\partial y} \neq \frac{\partial Q}{\partial x}$ ，故有 $\oint_{L}^{}\frac{x\, dx - ky\, dy}{x^{2} + 4y^{2}} = 0$ 不成立.

（2）当 $k = - 4$ 时， $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ ，可分为两种情形：

$1^{0}$ L 所围平面区域 D 不包含原点，此时 D 为单连通区域，则

$$\oint_{C}^{}\frac{xdx4ydy}{x^{2} + 4y^{2}} = 0;$$

$2^{0}$ L 所围平面区域 D 包含原点时，在 D 内任作椭圆 $L_{1}:x^{2} + 4y^{2} = \varepsilon^{2}$ ，此时 D 为复连通区域，D 的边界曲线的正向为 L 取逆时针方向， $L_{1}$ 取顺时针方向；由于此时 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ 在复连通区域 D 上处处成立，根据格林公式有

$$\begin{aligned}
 & \oint_{L}^{}\frac{xdx + 4ydy}{x^{2} + 4y^{2}} = \oint_{L_{1}^{-}}^{}\frac{xdx + 4ydy}{x^{2} + 4y^{2}}(L_{1}^{-}\text{为逆时针方向}) \\
 & = \frac{1}{\varepsilon^{2}}\oint_{L_{1}^{-}}^{}xdx + 4ydy = \frac{1}{\varepsilon^{2}}\iint_{D_{1}}^{}\left( \frac{\partial(4y)}{\partial x} - \frac{\partial x}{\partial y} \right)d\sigma = 0(D_{1}\text{是}L_{1}\text{围成的区域})
\end{aligned}$$

综上所述，只有当 $k = - 4$ 时，才有 $\oint_{L}^{}\frac{x\, dx - ky\, dy}{x^{2} + 4y^{2}} = 0$ .

2.  解 取直角坐标，原点在大圆的中心，点 $P$ 生成的曲线与大圆接触于点 $A = (3a,0)$ 。从附图2.9上可看到，当小圆滚动，两圆中心联线与 $OA$ 成角 $\theta$ 时，点 $P$ 的坐标是

$$x = 2a\cos\theta + a\cos 2\theta,y = 2a\sin\theta - a\sin 2\theta$$

这就是 P 的轨迹的参数方程，利用曲线积分可得曲线 L 所围成的面积为

$$\begin{aligned}
A & = \frac{1}{2}\oint_{L}^{}xdy - ydx \\
 & = \frac{a^{2}}{2}\int_{0}^{2\pi}\lbrack(2\cos\theta + \cos 2\theta)(2\cos\theta - 2\cos\theta) \\
 & - (2\sin\theta - 2\sin 2\theta)( - 2\sin\theta - 2\sin 2\theta)\rbrack d\theta \\
 & = \frac{a^{2}}{2}\int_{0}^{2\pi}(2 - 2\cos 3\theta)d\theta = 2\pi a^{2}
\end{aligned}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId183.jpg){width="4.208333333333333in" height="4.027777777777778in"}

3.  解 由格林公式

$$I = \iint_{D}^{}f'(xy)dxdy$$

附图 2.9

令 $u = \frac{y}{x},v = xy$ ，有

$$J = \frac{\partial(x,y)}{\partial(u,v)} = 1/\frac{\partial(u,v)}{\partial(x,y)} = \frac{1}{4}\frac{1}{\left| \begin{matrix}
 - \frac{y}{x^{2}} & \frac{1}{x} \\
y & x
\end{matrix} \right|} = - \frac{x}{2y} = - \frac{1}{2u},$$

$$I = \iint_{D}^{}f'(xy)dxdy = \int_{1}^{4}du\int_{1}^{4}f'(v)\frac{1}{2u}dv = \frac{1}{2}(\ln 4 - \ln 1)(f(4) - f(1)) = 0$$

4.  解 （1）由于 $w = du$ ，且 $f,g$ 连续可微，故 $\frac{\partial}{\partial y}\lbrack yf(xy)\rbrack = \frac{\partial}{\partial x}\lbrack xg(xy)\rbrack$ . 令 $s = xy$ ，得

$$f(s) + s\frac{df(s)}{ds} = g(s) + s\frac{dg(s)}{ds},\quad\text{即}\quad s\frac{d(f - g)}{ds} = - (f - g)$$

由此解得 $f(s) - g(s) = \frac{C}{s}$ ，或 $f(xy) - g(xy) = \frac{C}{xy}$ （C 为常数）

(2) 当 $f(x) = \varphi'(x)$ 时，由 (1)，有

$$du = yf(xy)dx + xg(xy)dy = y\varphi'(xy)dx + x\left\lbrack \varphi'(xy) - \frac{C}{xy} \right\rbrack dy$$

由于与积分路径无关，故

$$\begin{aligned}
 & u = \int_{(x_{0},y_{0})}^{(x,y)}y\varphi'(xy)dx + x\left\lbrack \varphi'(xy) - \frac{C}{xy} \right\rbrack dy + C_{1} = \int_{(x_{0},y_{0})}^{(x,y)}\lbrack y\varphi'(xy)dx + x\varphi'(xy)dy\rbrack - \frac{C}{y}dy + C_{1} \\
 & = \varphi(xy) - C\ln y + C_{0}\quad(C,C_{0}\text{为任意常数})
\end{aligned}$$

5.  解 (1) $f(x)$ 在 $\lbrack 0,\pi\rbrack$ 上连续，且在 $(0,\pi)$ 内有

$$f'(x) = \frac{d}{dx}\int_{x}^{x + \frac{\pi}{2}}|\cos t|dt = \left| \cos\left( x + \frac{\pi}{2} \right) \right| - |\cos x| = \left\{ \begin{matrix}
\sin x - \cos x, & 0 \leq x \leq \frac{\pi}{2} \\
\sin x + \cos x, & \frac{\pi}{2} < x \leq \pi
\end{matrix} \right.\ $$

方程 $f'(x) = 0$ 在 $(0,\pi)$ 内仅有根 $x = \frac{\pi}{4},\frac{3\pi}{4}$ ，且

$$f\left( \frac{\pi}{4} \right) = \int_{\frac{\pi}{4}}^{\frac{3\pi}{4}}|\cos t|dt = 2 - \sqrt{2},f\left( \frac{3\pi}{4} \right) = \int_{\frac{3\pi}{4}}^{\frac{5\pi}{4}}|\cos t|dt = \sqrt{2}$$

另外，

$$f(0) = \int_{0}^{\frac{\pi}{2}}|\cos t|dt = 1,f(\pi) = \int_{\pi}^{\pi + \frac{\pi}{2}}|\cos t|dt = 1.$$

所以

$$a = \max_{0 \leq x \leq \pi}f(x) = \max\left\{ f\left( \frac{\pi}{4} \right),f\left( \frac{3\pi}{4} \right),f(0),f(\pi) \right\} = \sqrt{2}$$
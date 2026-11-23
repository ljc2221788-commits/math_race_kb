chars=11689 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 D 全国大学生数学竞赛试题（非数学类） | part=6/8
其中， $\int_{0}^{\pi}d\varphi\int_{0}^{1}c^{2}abtdt = abc^{2}\frac{\pi}{2} = ab(a^{2} - b^{2})\frac{\pi}{2},$ $\int_{0}^{\pi}d\varphi\int_{0}^{1}2act\cos\varphi abtdt = 0$

$$\int_{0}^{\pi}d\varphi\int_{0}^{1}a^{2}t^{2}\cos^{2}\varphi abtdt = \frac{a^{3}b}{8}\int_{0}^{\pi}(1 + \cos 2\varphi)d\varphi = a^{3}b\frac{\pi}{8},$$

$$\int_{0}^{\pi}d\varphi\int_{0}^{1}b^{2}t^{2}\sin^{2}\varphi abtdt = \frac{ab^{3}}{8}\int_{0}^{\pi}(1 - \cos 2\varphi)d\varphi = ab^{3}\frac{\pi}{8}.$$

2.  设 J 固定， $b(a)$ 是 $J = \frac{ab\pi\rho}{4}(5a^{2} - 3b^{2})$ 确定的隐函数，则 $b'(a) = \frac{3b^{3} - 15a^{2}b}{5a^{3} - 9ab^{2}}$ . 对 $S = \pi ab(a)$ 求导，有

$$S'(a) = \pi\lbrack b(a) + ab'(a)\rbrack = \pi\left( b + \frac{3b^{3} - 15a^{2}b}{5a^{2} - 9b^{2}} \right) = - 2\pi b\left( \frac{5a^{2} + 3b^{2}}{5a^{2} - 9b^{2}} \right)$$

显然，当 $b = \frac{\sqrt{5}}{3}a$ 时， $S'(a)$ 不存在；当 $b < \frac{\sqrt{5}}{3}a$ 时， $S'(a) < 0$ ；当 $\frac{\sqrt{5}}{3}a < b \leq a$ 时， $S'(a) > 0$ 。

由 $J = \frac{ab\pi\rho}{4}(5a^{2} - 3b^{2})$ ，当 $b = a$ 时， $a = \left( \frac{2J}{\pi\rho} \right)^{\frac{1}{4}}$ ， $S = \left( \frac{2\pi J}{\rho} \right)^{\frac{1}{2}}$ ；当 $b = \frac{\sqrt{5}}{3}a$ 时， $a = \left( \frac{18J}{5\sqrt{5}\rho\pi} \right)^{\frac{1}{4}}$ $S = \left( \frac{2\pi J}{\sqrt{5}\rho} \right)^{\frac{1}{2}}$ ；由 $\frac{\pi\rho}{2}a^{3}b \leq J = \frac{ab\pi\rho}{4}(5a^{2} - 3b^{2})$ 可知，当 $a \rightarrow + \infty$ 时， $b = o(a^{- 3})$ ，所以 $\lim_{a \rightarrow + \infty}S = 0.$

由此可知，椭圆的面积不存在最大值和最小值；且 $0 < S < \left( \frac{2\pi J}{\rho} \right)^{\frac{1}{2}}$

五、证明 令 $P(x,y) = - 2xz - yz^{2}$ ， $Q(x,y) = xz^{2} + 2yz$ 。则

$$\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 2(xz + y)\frac{\partial z}{\partial x} + 2(x + yz)\frac{\partial z}{\partial y} + 2z^{2}$$

利用格林公式，有

$$I = 2\iint_{x^{2} + y^{2} \leq 1}^{}\left( (xz + y)\frac{\partial z}{\partial x} + (x + yz)\frac{\partial z}{\partial y} + z^{2} \right)dxdy$$

方程 F=0 对 x 求导，得到 $\left( z + x\frac{\partial z}{\partial x} \right)F_{u} + \left( 1 - y\frac{\partial z}{\partial x} \right)F_{v} = 0$ ，解得 $\frac{\partial z}{\partial x} = - \frac{zF_{u} + F_{v}}{xF_{u} - yF_{v}}$ ;

同样，可求得 $\frac{\partial z}{\partial y} = \frac{F_{u} + zF_{v}}{xF_{u} - yF_{v}}$

于是

$$x\frac{\partial z}{\partial x} + y\frac{\partial z}{\partial y} = \frac{z\left( - xF_{u} + yF_{v} \right) + \left( yF_{u} - xF_{v} \right)}{xF_{u} - yF_{v}} = \frac{yF_{u} - xF_{v}}{xF_{u} - yF_{v}} - z$$

$$y\frac{\partial z}{\partial x} + x\frac{\partial z}{\partial y} = \frac{z\left( - yF_{u} + xF_{v} \right) + \left( xF_{u} - yF_{v} \right)}{xF_{u} - yF_{v}} = 1 - \frac{z\left( yF_{u} - xF_{v} \right)}{xF_{u} - yF_{v}}$$

由此可得到

$$(xz + y)\frac{\partial z}{\partial x} + (x + yz)\frac{\partial z}{\partial y} = 1 - z^{2}$$

从而

$$I = \oint_{L}^{}(xz^{2} + 2yz)dy - (2xz + yz^{2})dx = 2\iint_{x^{2} + y^{2} \leq 1}^{}dxdy = 2\pi$$

六、解 （1）微分方程的通解为

$$\begin{matrix}
y = e^{\int xdx}\left( \int xe^{x^{2}}e^{- \int xdx}dx + C \right) = e^{\frac{1}{2}x^{2}}\left( \int xe^{x^{2}}e^{- \frac{1}{2}x^{2}}dx + C \right) \\
 = e^{\frac{1}{2}x^{2}}\left( \int xe^{\frac{1}{2}x^{2}}dx + C \right) = e^{\frac{1}{2}x^{2}}\left( e^{\frac{1}{2}x^{2}} + C \right) = e^{x^{2}} + Ce^{\frac{1}{2}x^{2}}
\end{matrix}$$

而由 $y(0) = 1$ ，知 $C = 0$ ，从而 $y = e^{x^{2}}$

（2）注意到 $\lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}dx = \lim_{n \rightarrow \infty}\arctan n = \frac{\pi}{2}$ ，及

$$\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}f(x)dx = \int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}e^{x^{2}}dx = \int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx + \int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}dx.$$

由 $\lim_{x \rightarrow 0}\left( e^{x^{2}} - 1 \right) = 0$ 知，对 $\forall\varepsilon > 0$ ， $\exists\delta > 0,$ 当 $0 < x < \delta$ 时，有 $|e^{x^{2}} - 1| < \varepsilon\frac{1}{\pi}$ ，因此有

$$\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx = \int_{0}^{\delta}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx + \int_{\delta}^{1}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx$$

$$\leq \frac{\varepsilon}{\pi}\int_{0}^{\delta}\frac{n}{n^{2}x^{2} + 1}dx + (e - 1)\int_{\delta}^{1}\frac{n}{n^{2}x^{2} + 1}dx$$

$$\leq \frac{1}{2}\varepsilon + (e - 1)\frac{n}{n^{2}\delta^{2} + 1}(1 - \delta) \leq \frac{1}{2}\varepsilon(e - 1)\frac{n}{n^{2}\delta^{2} + 1}$$

对前面给定的 $\varepsilon$ ， $\exists N > 0$ ，当 $n > N$ 时， $\frac{n}{n^{2}\delta^{2} + 1} < \frac{\varepsilon}{2(e - 1)}$ ，由此

$$\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}(e^{x^{2}} - 1)dx < \frac{1}{2}\varepsilon + \frac{1}{2}\varepsilon = \varepsilon,\text{即}\lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}(e^{x^{2}} - 1)dx = 0$$

故

$$\lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}f(x)dx = \lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}\left( e^{x^{2}} - 1 \right)dx + \lim_{n \rightarrow \infty}\int_{0}^{1}\frac{n}{n^{2}x^{2} + 1}dx = \frac{\pi}{2}$$

## 第四届预赛试题解答（2012）

一、解（1）因为 $(n!)^{\frac{1}{n^{2}}} = e^{\frac{1}{n^{2}}\ln(n!)}$ ，而

$$\frac{1}{n^{2}}\ln(n!) \leq \frac{1}{n}\left( \frac{\ln 1}{1} + \frac{\ln 2}{2} + \ldots + \frac{\ln n}{n} \right),\text{且}\lim_{n \rightarrow \infty}\frac{\ln n}{n} = 0$$

所以 $\lim_{n \rightarrow \infty}\frac{1}{n}\left( \frac{\ln 1}{1} + \frac{\ln 2}{2} + \cdots + \frac{\ln n}{n} \right) = 0$ ，即 $\lim_{n \rightarrow \infty}\frac{1}{n^{2}}\ln(n!) = 0$ ，故 $\lim_{n \rightarrow \infty}(n!)^{\frac{1}{n^{2}}} = 1$

(2) 过直线 L 的平面束为

$$\lambda(2x + y - 3z + 2) + \mu(5x + 5y - 4z + 3) = 0$$

即

$$(2\lambda + 5\mu)x + (\lambda + 5\mu)y - (3\lambda + 4\mu)z + (2\lambda + 3\mu) = 0$$

若平面 $\pi_{1}$ 过点 $(4, - 3,1)$ ，代入得 $\lambda + \mu = 0$ ，即 $\mu = - \lambda$ ，从而 $\pi_{1}$ 的方程为

$$3x + 4y - z + 1 = 0$$

若平面束中的平面 $\pi_{2}$ 与 $\pi_{1}$ 垂直，则

$$3 \cdot (2\lambda + 5\mu) + 4 \cdot (\lambda + 5\mu) + 1 \cdot (3\lambda + 4\mu) = 0$$

解得 $\lambda = - 3\mu$ ，从而平面 $\pi_{2}$ 的方程为 $x - 2y - 5z + 3 = 0$ 。

$$\frac{\partial z}{\partial x} = e^{ax + by}\left\lbrack \frac{\partial u}{\partial x} + au(x + y) \right\rbrack,\quad\frac{\partial z}{\partial y} = e^{ax + by}\left\lbrack \frac{\partial u}{\partial y} + bu(x + y) \right\rbrack$$

$$\frac{\partial^{2}z}{\partial x\partial y} = e^{ax + by}\left\lbrack b\frac{\partial u}{\partial x} + a\frac{\partial u}{\partial y} + abu(x,y) \right\rbrack$$

$$\frac{\partial^{2}z}{\partial x\partial y} - \frac{\partial z}{\partial x} - \frac{\partial z}{\partial y} + z = e^{ax + by}\left\lbrack (b - 1)\frac{\partial u}{\partial x} + (a - 1)\frac{\partial u}{\partial y} + (ab - a - b + 1)u(x,y) \right\rbrack$$

若使 $\frac{\partial^{2}z}{\partial x\partial y} - \frac{\partial z}{\partial x} - \frac{\partial z}{\partial y} + z = 0$ ，只有

$$(b - 1)\frac{\partial u}{\partial x} + (a - 1)\frac{\partial u}{\partial y} + (ab - a - b + 1)u(x,y) = 0,\text{即}a = b = 1.$$

（4）由 $\frac{\partial}{\partial x}(u\lbrack x + u^{3}\rbrack) = \frac{\partial}{\partial y}((x + 2y)u)$ 得 $(x + 4u^{3})u' = u$ ，即 $\frac{dx}{du} - \frac{1}{u}x = 4u^{2}.$

方程的通解为

$$x = e^{\ln u}\left( \int 4u^{2}e^{- \ln u}du + C \right) = u(\int 4udu + C) = u(2u^{2} + C)$$

由 $u(2) = 1$ ，得 $C = 0$ ，故 $u = \left( \frac{x}{2} \right)^{1/3}$

(5) 因为当x\>1时，

$$\left| \sqrt[3]{x}\int_{x}^{x + 1}\frac{\sin t}{\sqrt{t + \cos t}}dt \right| \leq \sqrt[3]{x}\int_{x}^{x + 1}\frac{dt}{\sqrt{t - 1}} = 2\sqrt[3]{x}(\sqrt{x} - \sqrt{x - 1}) = 2\frac{\sqrt[3]{x}}{\sqrt{x} + \sqrt{x - 1}} \rightarrow 0(x \rightarrow \infty)$$

所以

$$\lim_{x \rightarrow \infty}\sqrt[3]{x}\int_{x}^{x + 1}\frac{\sin t}{\sqrt{t + \cos t}}dt = 0.$$

二、结论： $\int_{0}^{+ \infty}e^{- 2x}|\sin x|dx = \frac{1}{5} \cdot \frac{e^{2\pi} + 1}{e^{2\pi} - 1}$ （见3.2节例56）.

三、答案： $x = 501$ （见2.2节例31）

四、答案：2.（见第2章综合题13，注意 $\sin u \sim u$ ）

五、解 由于 $\int_{0}^{1}|f(\sqrt{x})|dx = \int_{0}^{1}|f(t)|2tdt \leq 2\int_{0}^{1}|f(t)|dt = 2,$

另一方面，取 $f_{n}(x) = (n + 1)x^{n}$ ，则 $\int_{0}^{1}|f_{n}(x)|dx = \int_{0}^{1}f_{n}(x)dx = 1.$

而

$$\int_{0}^{1}f_{n}(\sqrt{x})dx = 2\int_{0}^{1}tf_{n}(t)dt = 2\frac{n + 1}{n + 2} = 2\left( 1 - \frac{1}{n + 2} \right) \rightarrow 2(n \rightarrow \infty)$$

因此最小的实数 C = 2

六、解 方法1 记 $g = g(t) = \frac{\sqrt{1 + 4t^{2}} - 1}{2}$ ，则 $\Omega$ 在 $xOy$ 面上的投影为 $x^{2} + y^{2} \leq g$ .

在曲线 $S:\left\{ \begin{matrix}
x^{2} + y^{2} = z \\
x^{2} + y^{2} + z^{2} = t^{2}
\end{matrix} \right.\$ 上任取一点 $(x,y,z)$ ，则原点到此点的射线和 $z$ 轴的夹角为 $\theta_{t} = \arccos\frac{z}{t} = \arccos\frac{g}{t}$ . 取 $\Delta t > 0$ ，则 $\theta_{t} > \theta_{t + \Delta t}$ . 对于固定的 $t > 0$ ，考虑积分差 $F(t + \Delta t) - F(t)$ ，这是一个在厚度为 $\Delta t$ 的球壳上的积分. 原点到球壳边缘上的点的射线和 $z$ 轴夹角在 $\theta_{t + \Delta t}$ 和 $\theta_{t}$ 之间. 我们使用球坐标变换来做这个积分，由积分的连续性可知，存在 $\alpha = \alpha(\Delta t)$ ， $\theta_{t + \Delta t} \leq \alpha \leq \theta_{t}$ ，使得

$$F(t + \Delta t) - F(t) = \int_{0}^{2\pi}d\varphi\int_{0}^{a}d\theta\int_{t}^{t + \Delta t}f\left( r^{2} \right)r^{2}\sin\theta dr$$

这样就有

$$F(t + \Delta t) - F(t) = 2\pi(1 - \cos\alpha)\int_{t}^{t + \Delta t}f\left( r^{2} \right)r^{2}dr$$

而当 $\Delta t \rightarrow 0^{+}$ ， $\cos\alpha \rightarrow \cos\theta_{t} = \frac{g(t)}{t},\frac{1}{\Delta t}\int_{t}^{t + \Delta t}f(r^{2})r^{2}dr \rightarrow t^{2}f(t^{2})$ .故 $F(t)$ 的右导数为

$$2\pi\left( 1 - \frac{g(t)}{t} \right)t^{2}f\left( t^{2} \right) = \pi\left( 2t + 1 - \sqrt{1 + 4t^{2}} \right)tf\left( t^{2} \right)$$

当 $\Delta t < 0$ ，考虑 $F(t) - F(t + \Delta t)$ 可以得到同样的左导数.

因此

$$F'(t) = \pi(2t + 1 - \sqrt{1 + 4t^{2}})tf(t^{2})$$

方法2 令 $\left\{ \begin{matrix}
x = r\cos\theta \\
y = r\sin\theta \\
z = z
\end{matrix} \right.\$ ，则 $\Omega:\left\{ \begin{matrix}
0 \leq \theta \leq 2\pi \\
0 \leq r \leq a \\
r^{2} \leq z \leq \sqrt{t^{2} - r^{2}}
\end{matrix} \right.\$ ，其中 $a$ 满足 $a^{2} + a^{4} = t^{2}$ ， $a = \frac{\sqrt{1 + 4t^{2}} - 1}{2}$

故有

$$F(t) = \int_{0}^{2\pi}d\theta\int_{0}^{a}rdr\int_{r^{2}}^{\sqrt{t^{2} - r^{2}}}f\left( r^{2} + z^{2} \right)dz = 2\pi\int_{0}^{a}r\left( \int_{r^{2}}^{\sqrt{t^{2} - a^{2}}}f\left( r^{2} + z^{2} \right)dz \right)dr$$

从而有

$$F'(t) = 2\pi\left( a\int_{a^{2}}^{\sqrt{t^{2} - a^{2}}}f\left( a^{2} + z^{2} \right)dz\frac{da}{dt} + \int_{0}^{a}rf\left( r^{2} + t^{2} - r^{2} \right)\frac{t}{\sqrt{t^{2} - r^{2}}}dr \right)$$

注意到 $\sqrt{t^{2} - a^{2}} = a^{2}$ ，第一个积分为0，我们得到

所以

$$\begin{matrix}
F'(t) = 2\pi f(t^{2})t\int_{0}^{a}r\frac{1}{\sqrt{t^{2} - r^{2}}}dr = - \pi tf(t^{2})\int_{0}^{a}\frac{d(t^{2} - r^{2})}{\sqrt{t^{2} - r^{2}}} \\
F'(t) = 2\pi tf(t^{2})(t - a^{2}) = \pi tf(t^{2})(2t + 1 - \sqrt{1 + 4t^{2}})
\end{matrix}$$

七、证明（1）设 $\lim_{n \rightarrow \infty}\left( \frac{a_{n}}{a_{n + 1}b_{n}} - \frac{1}{b_{n + 1}} \right) = 2\delta > \delta > 0$ ，则存在 $N \in \mathbf{N}$ ，当 $n \geq N$ 时，有

$$\frac{a_{n}}{a_{n + 1}} \cdot \frac{1}{b_{n}} - \frac{1}{b_{n + 1}} > \delta \Rightarrow \frac{a_{n}}{b_{n}} - \frac{a_{n + 1}}{b_{n + 1}} > \delta a_{n + 1}$$

$$a_{n + 1} < \frac{1}{\delta}\left( \frac{a_{n}}{b_{n}} - \frac{a_{n + 1}}{b_{n + 1}} \right)$$

于是

$$\sum_{n = N}^{m}a_{n + 1} \leq \frac{1}{\delta}\sum_{n = N}^{m}\left( \frac{a_{n}}{b_{n}} - \frac{a_{n + 1}}{b_{n + 1}} \right) \leq \frac{1}{\delta}\left( \frac{a_{N}}{b_{N}} - \frac{a_{m + 1}}{b_{m + 1}} \right) \leq \frac{1}{\delta}\frac{a_{N}}{b_{N}}$$

因而 $\sum_{n = 1}^{\infty}a_{n}$ 的部分和有上界，从而 $\sum_{n = 1}^{\infty}a_{n}$ 收敛.

（2）若 $\lim_{n \rightarrow \infty}\left( \frac{a_{n}}{a_{n + 1}} \cdot \frac{1}{b_{n}} - \frac{1}{b_{n + 1}} \right) < \delta < 0$ ，则存在 $N \in \mathbf{N}$ ，当 $n \geq N$ 时，有 $\frac{a_{n}}{a_{n + 1}} < \frac{b_{n}}{b_{n + 1}}$ ，则

$$a_{n + 1} > \frac{b_{n + 1}}{b_{n}}a_{n} > \ldots > \frac{b_{n + 1}}{b_{n}} \cdot \frac{b_{n}}{b_{n - 1}}\ldots\frac{b_{N + 1}}{b_{N}}a_{N} = \frac{a_{N}}{b_{N}}b_{n + 1}$$

于是由 $\sum_{n = 1}^{\infty}b_{n}$ 发散，得到 $\sum_{n = 1}^{\infty}a_{n}$ 发散.

## 第四届决赛试题解答（2013）

一、解
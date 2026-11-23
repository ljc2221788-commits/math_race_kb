chars=11647 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 D 全国大学生数学竞赛试题（非数学类） | part=4/8
(2) $I_{\max} = \frac{4}{15}\pi abc(a^{2} + b^{2}),\quad I_{\min} = \frac{4}{15}\pi abc(b^{2} + c^{2}).$ （见第5章综合题14）

六、答案：（1）证明略．（2） $\varphi(x) = - x^{2}$ （见6.1节例9）.

（3）设 $D$ 为正向闭曲线 $C_{a}:x^{4} + y^{2} = 1$ 所围区域，由 $\varphi(x) = - x^{2}$ ，得

$$\oint_{C}^{}\frac{2xydx + \varphi(x)dy}{x^{4} + y^{2}} = \oint_{C_{a}}^{}\frac{2xydx - x^{2}dy}{x^{4} + y^{2}} = \oint_{C_{a}}^{}2xydx - x^{2}dy$$

利用 Green 公式和对称性，知 $\oint_{C}^{}\frac{2xydx + \varphi(x)dy}{x^{4} + y^{2}} = \oint_{C_{a}}^{}2xydx - x^{2}dy = \iint_{D}^{}( - 4x)dxdy = 0$

## 第二届决赛试题解答（2011）

## 一、计算题

解 （1） $\lim_{x \rightarrow 0}\ln\left( \frac{\sin x}{x} \right)^{\frac{1}{1 - \cos x}} = \lim_{x \rightarrow 0}\frac{1}{1 - \cos x}\ln\frac{\sin x}{x} = \lim_{x \rightarrow 0}\left( \ln\frac{\sin x}{x} \right)'/\left( \frac{x^{2}}{2} \right)'$ $= \lim_{x \rightarrow 0}\frac{x\cos x - \sin x}{x^{2}\sin x} = \lim_{x \rightarrow 0}\frac{(x\cos x - \sin x)'}{(x^{3})'} = \lim_{x \rightarrow 0}\frac{- x\sin x}{3x^{2}} = - \frac{1}{3}$

故，原式= $e^{- 1/3}$ .

（2）因为 $\frac{1}{n + 1} + \frac{1}{n + 2} + \ldots + \frac{1}{n + n} = \left( \frac{1}{1 + \frac{1}{n}} + \frac{1}{1 + \frac{1}{n + 1}} + \ldots + \frac{1}{1 + \frac{n}{n}} \right) \cdot \frac{1}{n} = \sum_{i = 1}^{n}\frac{1}{1 + \frac{i}{n}} \cdot \frac{1}{n}$

所以

$$\lim_{n \rightarrow \infty}\left( \frac{1}{n + 1} + \frac{1}{n + 2} + \ldots + \frac{1}{n + n} \right) = \int_{0}^{1}\frac{1}{1 + x}dx = \ln 2$$

(3) 因为

$$\frac{dx}{dt} = \frac{2e^{2t}}{1 + e^{2t}},\quad\frac{dy}{dt} = 1 - \frac{e^{t}}{1 + e^{2t}} = \frac{e^{2t} - e^{t} + 1}{1 + e^{2t}},$$

于是

$$\frac{dy}{dx} = \frac{e^{2t} - e^{t} + 1}{2e^{2t}},\quad\frac{d}{dt}\left( \frac{dy}{dx} \right) = \frac{e^{t} - 2}{2e^{2t}},$$

所以

$$\frac{d^{2}y}{dx^{2}} = \frac{d}{dt}\left( \frac{dy}{dx} \right)/\frac{dx}{dt} = \frac{e^{t} - 2}{2e^{2t}}/\frac{e^{2t} + 1}{2e^{2t}} = (e^{t} - 2)(e^{2t} + 1)$$

## 二、解 解方程组 $\left\{ \begin{aligned}
 & 2x + y - 4 = 0 \\
 & x + y - 1 = 0
\end{aligned} \right.\$ ，得 $x_{0} = 3,y_{0} = - 2$ .

作变换 $x = t + 3$ , y = u - 2. 将其代入方程得

$$(2t + u)dt + (t + u)du = 0,\text{即有}\frac{du}{dt} = - \frac{2 + \frac{u}{t}}{1 + \frac{u}{t}}.$$

令 $v = \frac{u}{t}$ ，则 $u = vt,\frac{du}{dt} = v + t\frac{dv}{dt}$ ．代入上面方程，整理并分离变量可得

$$\frac{v + 1}{v^{2} + 2v + 2}dv = - \frac{dt}{t}$$

积分并化简得 $v^{2} + 2v + 2 = \frac{C_{1}}{t^{2}}$ ，代回 $v = \frac{u}{t}$ 得 $u^{2} + 2ut + 2t^{2} = C_{1}$ .

再代回 $u = y + 2,t = x - 3$ 得到原方程通解 $2x^{2} + 2xy + y^{2} - 8x - 2y = C(C = C_{1} - 10)$ .

## 三、证明 如果结论成立，则

$$\lim_{h \rightarrow 0}(k_{1}f(h) + k_{2}f(2h) + k_{3}f(3h) - f(0)) = (k_{1} + k_{2} + k_{3} - 1)f(0) = 0$$

由于 $f(0) \neq 0$ ，所以

$$k_{1} + k_{2} + k_{3} - 1 = 0$$

由洛必达法则得

$$\begin{matrix}
0 = \lim_{h \rightarrow 0}\frac{k_{1}f(h) + k_{2}f(2h) + k_{3}f(3h) - f(0)}{h^{2}} \\
 = \lim_{h \rightarrow 0}\frac{k_{1}f'(h) + 2k_{2}f'(2h) + 3k_{3}f'(3h)}{2h}
\end{matrix}$$

由②式知

$$0 = \lim_{h \rightarrow 0}\left( k_{1}f'(h) + 2k_{2}f'(2h) + 3k_{3}f'(3h) \right) = \left( k_{1} + 2k_{2} + 3k_{3} \right)f'(0)$$

由于 $f'(0) \neq 0$ ，所以

③

对②式再用一次洛必达法则，有

由于 $f''(0) \neq 0$ ，所以

$$0 = \lim_{h \rightarrow 0}\frac{k_{1}f^{''}(h) + 4k_{2}f^{''}(2h) + 9k_{3}f^{''}(3h)}{2} = \left( k_{1} + 4k_{2} + 9k_{3} \right)f^{''}(0)$$

将表达式①，③，④联立得关于 $k_{1},k_{2},k_{3}$ 的非齐次线性方程组

$$\left\{ \begin{matrix}
k_{1} + k_{2} + k_{3} = 1 \\
k_{1} + 2k_{2} + 3k_{3} = 0 \\
k_{1} + 4k_{2} + 9k_{3} = 0
\end{matrix} \right.\ $$

它的系数行列式不为零，由克莱姆法则知，存在唯一的一组实数 $k_{1},k_{2},k_{3}$ ，满足上述方程组(事实上， $k_{1} = 3$ ， $k_{2} = - 3$ ， $k_{3} = 1$ ).

四、解 椭球面的法向量为： $\mathbf{n} = \left( \frac{x}{a^{2}},\frac{y}{b^{2}},\frac{z}{c^{2}} \right)$ ，则椭球面在点 $(x,y,z)$ 的切平面

$$\Pi:\frac{x}{a^{2}}(\xi - x) + \frac{y}{b^{2}}(\eta - y) + \frac{z}{c^{2}}(\zeta - z) = \frac{x}{a^{2}}\xi + \frac{y}{b^{2}}\eta + \frac{z}{c^{2}}\zeta - 1 = 0$$

切平面到原点的距离为 $d(x,y,z) = \left( \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} \right)^{- \frac{1}{2}}$

求 $d(x,y,z)$ 在 $\Gamma$ 上的极大（小）值，等同于求 $u = \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}}$ 在 $\Gamma$ 上的极小（大）值.

设

$$L = \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} + \lambda\left( z^{2} - x^{2} - y^{2} \right) - \mu\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} - 1 \right)$$

令

$$L_{x} = \frac{2x}{a^{4}} - 2\lambda x - \frac{2\mu x}{a^{2}} = 2x\left( \frac{1}{a^{4}} - \lambda - \frac{\mu}{a^{2}} \right) = 0$$

$$L_{y} = \frac{2y}{b^{4}} - 2\lambda y - \frac{2\mu y}{b^{2}} = 2y\left( \frac{1}{b^{4}} - \lambda - \frac{\mu}{b^{2}} \right) = 0$$

$$L_{z} = \frac{2z}{c^{4}} + 2\lambda z - \frac{2\mu z}{c^{2}} = 2z\left( \frac{1}{c^{4}} + \lambda - \frac{\mu}{c^{2}} \right) = 0$$

$$L_{\lambda} = z^{2} - x^{2} - y^{2} = 0,L_{\mu} = 1 - \left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} \right) = 0$$

（1）若 $x,y,z$ 都不为0，则

$$\frac{1}{a^{4}} - \lambda - \frac{\mu}{a^{2}} = 0,\frac{1}{b^{4}} - \lambda - \frac{\mu}{b^{2}} = 0,\frac{1}{c^{4}} + \lambda - \frac{\mu}{c^{2}} = 0$$

此时必有

$$\lambda = - \frac{1}{a^{2}b^{2}},\mu = \frac{1}{a^{2}} + \frac{1}{b^{2}},\text{且}a^{2}b^{2} = c^{2}(a^{2} + b^{2} + c^{2})$$

由 $xL_{x} + yL_{y} + zL_{z} = 2\left( \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} \right) - 2\mu = 0$ ，得

$$\mu = \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} = u = \frac{1}{a^{2}} + \frac{1}{b^{2}}$$

这时，所有的切平面到原点的距离为常值.

(2) 若 x, y, z 至少有一个为 0.

取 $x = 0$ ，则两个曲面为 $z^{2} = y^{2}$ ， $1 - \left( \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)z^{2} = 0$ ，于是

$$z^{2} = y^{2} = \frac{b^{2}c^{2}}{b^{2} + c^{2}},u_{1} = \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} = \frac{b^{4} + c^{4}}{b^{2}c^{2}(b^{2} + c^{2})}$$

（这时 $\lambda = \frac{1}{b^{2}}\left( \frac{1}{b^{2}} - \mu \right) = \frac{1}{c^{2}}\left( \mu - \frac{1}{c^{2}} \right),\quad\mu = \frac{b^{4} + c^{4}}{b^{2}c^{2}(b^{2} + c^{2})}$ ）

类似地，取 $y = 0$ ，可得 $z^{2} = x^{2} = \frac{a^{2}c^{2}}{a^{2} + c^{2}}$ ， $u_{2} = \frac{a^{4} + c^{4}}{a^{2}c^{2}(a^{2} + c^{2})}$

若取 z=0 ，由 $\sum_{2}^{}$ 可得 x=y=0 ，而原点不在 $\sum_{1}^{}$ 上. 矛盾.

由于

$$\begin{aligned}
u_{2} - u_{1} & = \frac{a^{4} + c^{4}}{a^{2}c^{2}(a^{2} + c^{2})} - \frac{b^{4} + c^{4}}{b^{2}c^{2}(b^{2} + c^{2})} \\
 & = \frac{(a^{4} + c^{4})b^{2}(b^{2} + c^{2}) - (b^{4} + c^{4})a^{2}(a^{2} + c^{2})}{a^{2}b^{2}c^{4}(a^{2} + c^{2})(b^{2} + c^{2})} = \frac{(a^{2} - b^{2})(b^{2} - c^{2})(a^{2} - c^{2})c^{2}}{a^{2}b^{2}c^{4}(a^{2} + c^{2})(b^{2} + c^{2})} > 0
\end{aligned}$$

综上所述，若 $a^{2}b^{2} = c^{2}(a^{2} + b^{2} + c^{2})$ ，则所求切平面到原点的距离为常值 $\frac{ab}{\sqrt{a^{2} + b^{2}}}$ ；

若 $a^{2}b^{2} \neq c^{2}(a^{2} + b^{2} + c^{2})$ ，则方程组（\*）无解，这时，所求切平面中离原点最近距离和最远距离分别为

$$d_{\max} = bc\sqrt{\frac{b^{2} + c^{2}}{b^{4} + c^{4}}}\text{和}d_{\min} = ac\sqrt{\frac{a^{2} + c^{2}}{a^{4} + c^{4}}}$$

分别在点 $\left( 0,\frac{\pm bc}{\sqrt{b^{2} + c^{2}}},\frac{\pm bc}{\sqrt{b^{2} + c^{2}}} \right)$ 和 $\left( \frac{\pm ac}{\sqrt{a^{2} + c^{2}}},0,\frac{\pm ac}{\sqrt{a^{2} + c^{2}}} \right)$ 取得.

五、解 $\sum$ 的方程为 $x^{2} + 3y^{2} + z^{2} = 1$ 。记 $F(x,y,z) = x^{2} + 3y^{2} + z^{2} - 1$ ，则椭球面 $\sum$ 在点 $P(x,y,z)$ 处的法向量为： $\mathbf{n} = \{ F_{x},F_{y},F_{z}\}|_{P} = 2\{ x,3y,z\}|_{P}$ .故 $\sum$ 在点 $P$ 处的切平面 $\Pi$ 的方程为：

$$x(X - x) + 3y(Y - y) + z(Z - z) = 0\quad\text{即}\quad xX + 3yY + zZ = 1$$

从而 $\rho(x,y,z) = (x^{2} + 9y^{2} + z^{2})^{- \frac{1}{2}}$

（1）在曲面 S 上， $z = \sqrt{1 - x^{2} - 3y^{2}}$ ， $z_{x} = - \frac{x}{z}$ ， $z_{y} = - \frac{3y}{z}$ .

$$dS = \sqrt{1 + z_{x}^{2} + z_{y}^{2}}dxdy = \frac{\sqrt{1 + 6y^{2}}}{z}dxdy,\quad\rho(x,y,z) = (1 + 6y^{2})^{- \frac{1}{2}}$$

记 $D_{xy}:x^{2} + 3y^{2} \leq 1$ ，令 $x = r\cos\theta,y = \frac{\sqrt{3}}{3}r\sin\theta,0 \leq r \leq 1,0 \leq \theta \leq 2\pi$ ，

$$\begin{aligned}
\iint_{S}^{}\frac{z}{\rho(x,y,z)}dS & = \iint_{D_{xy}}^{}(1 + 6y^{2})dxdy = \frac{\sqrt{3}}{3}\int_{0}^{2\pi}d\theta\int_{0}^{1}(1 + 2r^{2}\sin^{2}\theta)rdr \\
 & = \frac{\sqrt{3}}{3}\left( \pi + 2\int_{0}^{2\pi}\sin^{2}\theta d\theta\int_{0}^{1}r^{3}dr \right) = \frac{\sqrt{3}}{3}\left( \pi + \frac{1}{2}\int_{0}^{2\pi}\sin^{2}\theta d\theta \right) \\
 & = \frac{\sqrt{3}}{3}\left( \frac{3}{2}\pi - \frac{1}{4}\int_{0}^{2\pi}\cos 2\theta d\theta \right) = \frac{\sqrt{3}}{2}\pi
\end{aligned}$$

（2）补充 $xOy$ 平面上椭圆围成的部分坐标面 $S_{1}$ 与 $S$ 构成闭合曲面记为 $S_{0}$ 。由于 $S_{1}:z = 0$ ，从而 $\iint_{S_{1}}^{}z(\lambda x + 3\mu y + \nu z)dS = 0$ ，故

$$\iint_{S}^{}z(\lambda x + 3\mu y + \nu z)dS = ∯_{S_{0}}^{}z(\lambda x + 3\mu y + \nu z)dS = 6\iiint_{V}^{}zdxdydz$$

其中 $V:x^{2} + 3y^{3} + z^{2} \leq 1,z \geq 0$ .

令 $x = r\sin\varphi\cos\theta,y = \frac{\sqrt{3}}{3}r\sin\varphi\sin\theta,z = \cos\varphi$ ，有

$$\iint_{S}^{}z(\lambda x + 3\mu y + \nu z)ds = 2\sqrt{3}\int_{0}^{2\pi}d\theta\int_{0}^{\frac{\pi}{2}}\sin\varphi\cos\varphi d\varphi\int_{0}^{1}r^{3}dr = \frac{\sqrt{3}}{2}\pi$$

六、证明 由微分中值定理，有

$$a_{n} - a_{n - 1} = \ln f(a_{n - 1}) - \ln f(a_{n - 2}) = \frac{f'(\xi)}{f(\xi)}(a_{n - 1} - a_{n - 2})$$

其中 $\xi_{n - 1}$ 在 $a_{n - 1}$ 与 $a_{n}$ 之间. 于是

$$\left| a_{n} - a_{n - 1} \right| \leq \left| \frac{f'(\xi)}{f(\xi)} \right|\left| a_{n - 1} - a_{n - 2} \right| \leq m\left| a_{n - 1} - a_{n - 2} \right|$$

由归纳法知

$$\left| a_{n - 1} - a_{n - 2} \right| \leq m^{n - 1}\left| a_{1} - a_{0} \right|,\left| a_{n} - a_{n - 1} \right| \leq m^{n}\left| a_{1} - a_{0} \right|$$

$$\sum_{k = n + 1}^{n + p}\left| a_{k} - a_{k - 1} \right| \leq \left( m^{n + p - 1} + \ldots + m^{n} \right)\left| a_{1} - a_{0} \right|$$

由于 $m < 1$ ，故 $\forall\varepsilon > 0,\exists N$ ，当 $n > N$ 时， $\sum_{k = n + 1}^{n + p}\left| a_{k} - a_{k - 1} \right| < \varepsilon$ ，由Cauchy准则知级数 $\sum_{n = 1}^{+ \infty}(a_{n} - a_{n - 1})$ 绝对收敛.

七、证明 不存在. 利用定积分的区间可加性，有

$$\int_{0}^{2}f(x)dx = \int_{0}^{1}f(x)dx + \int_{1}^{2}f(x)dx$$

在其中右端第一项，利用微分中值定理，并注意到条件 $f(0) = 1$ 及 $\left| f'(x) \right| \leq 1$ ，所以，存在 $0 < \varepsilon < x$ ，使

$$f(x) = f(0) + f'(\varepsilon)x = 1 + f'(\varepsilon)x \geq 1 - x\quad(\forall x \in \lbrack 0,1\rbrack)$$

从而

$$\int_{0}^{1}f(x)dx \geq \int_{0}^{1}(1 - x)dx = \frac{1}{2}$$

类似地，当 $x \in \lbrack 1,2\rbrack$ 时， $f(x) = f(2) + f'(\eta)(x - 2) \geq x - 1$

所以 $\int_{1}^{2}f(x)dx \geq \int_{1}^{2}(x - 1)dx = \frac{1}{2}$ ，于是， $\int_{0}^{2}f(x)dx \geq 1.$

利用反证法，假设这种 $f$ 存在，由 $\left| \int_{0}^{2}f(x)dx \right| \leq 1$ ，及 $\int_{0}^{2}f(x)dx \geq 1$ ，知

$$\int_{0}^{2}f(x)dx = 1 = \int_{0}^{1}(1 - x)dx + \int_{1}^{2}(x - 1)dx$$

记 $g(x) \equiv \left\{ \begin{matrix}
1 - x, & 0 \leq x \leq 1 \\
x - 1, & 1 < x \leq 2
\end{matrix} \right.\$ ，由此表明连续函数 $f(x) \geq g(x)$ 的积分值相等，从而 $f(x) = g(x)$ 在\[0, 2\]上，但这与 $f$ 的可微性矛盾，所以 $f$ 不存在.

## 第三届预赛试题解答（2011）

一、解 1. 因为 $\frac{(1 + x)^{\frac{2}{x}} - e^{2}\lbrack 1 - \ln(1 + x)\rbrack}{x} = \frac{e^{\frac{2}{x}\ln(1 + x)} - e^{2}\lbrack 1 - \ln(1 + x)\rbrack}{x}$

而

$$\lim_{x \rightarrow 0}\frac{e^{2}\ln(1 + x)}{x} = e^{2}$$

$$\begin{aligned}
\lim_{x \rightarrow 0}\frac{e^{\frac{2}{x}\ln(1 + x)} - e^{2}}{x} & = e^{2}\lim_{x \rightarrow 0}\frac{e^{\frac{2}{x}\ln(1 + x) - 2} - 1}{x} = e^{2}\lim_{x \rightarrow 0}\frac{\frac{2}{x}\ln(1 + x) - 2}{x} \\
 & = 2e^{2}\lim_{x \rightarrow 0}\frac{\ln(1 + x) - x}{x^{2}} = 2e^{2}\lim_{x \rightarrow 0}\frac{\frac{1}{1 + x} - 1}{2x} = - e^{2} \\
 & \lim_{x \rightarrow 0}\frac{(1 + x)^{\frac{2}{x}} - e^{2}\lbrack 1 - \ln(1 + x)\rbrack}{x} = 0.
\end{aligned}$$

所以

2.  若 $\theta = 0$ ，则 $\left. \parallel\lim_{n \rightarrow \infty_{n}} \right.\parallel a_{n} = 1$ .

若 $\theta \neq 0$ ，则当 $n$ 充分大时，有

$$a_{n} = \cos\frac{\theta}{2} \cdot \cos\frac{\theta}{2^{2}}\ldots\cos\frac{\theta}{2^{n}} = \cos\frac{\theta}{2} \cdot \cos\frac{\theta}{2^{2}}\ldots\cos\frac{\theta}{2^{n}} \cdot \sin\frac{\theta}{2^{n}} \cdot \frac{1}{\sin\frac{\theta}{2^{n}}}$$
chars=11560 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 D 全国大学生数学竞赛试题（非数学类） | part=5/8
$$\begin{matrix}
 = \cos\frac{\theta}{2} \cdot \cos\frac{\theta}{2^{2}}\ldots\cos\frac{\theta}{2^{n - 1}} \cdot \frac{1}{2}\sin\frac{\theta}{2^{n - 1}} \cdot \frac{1}{\sin\frac{\theta}{2^{n}}} \\
 = \cos\frac{\theta}{2} \cdot \cos\frac{\theta}{2^{2}}\ldots\cos\frac{\theta}{2^{n - 2}} \cdot \frac{1}{2^{2}}\sin\frac{\theta}{2^{n - 2}} \cdot \frac{1}{\sin\frac{\theta}{2^{n}}} = \frac{\sin\theta}{2^{n}\sin\frac{\theta}{2^{n}}}
\end{matrix}$$

这时，

$$\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}\frac{\sin\theta}{2^{n}\sin\frac{\theta}{2^{n}}} = \frac{\sin\theta}{\theta}.$$

3.  设

$$D_{1} = \left\{ (x,y) \mid 0 \leq x \leq \frac{1}{2},0 \leq y \leq 2 \right\},D_{2} = \left\{ (x,y) \mid \frac{1}{2} \leq x \leq 2,0 \leq y \leq \frac{1}{x} \right\},$$

$$D_{3} = \left\{ (x,y) \mid \frac{1}{2} \leq x \leq 2,\frac{1}{x} \leq y \leq 2 \right\}$$

因为

$$\iint_{D_{1} \cup D_{2}}^{}dxdy = 1 + \int_{\frac{1}{2}}^{2}\frac{dx}{x} = 1 + 2\ln 2,\quad\iint_{D_{3}}^{}dxdy = 3 - 2\ln 2,$$

所以

$$\iint_{D}^{}{sgn}(xy - 1)dxdy = \iint_{D_{3}}^{}dxdy - \iint_{D_{2}\bigcup D_{3}}^{}dxdy = 2 - 4\ln 2.$$

4.  令 $S(x) = \sum_{n = 1}^{\infty}\frac{2n - 1}{2^{n}}x^{2n - 2}$ ，则级数的收敛区间为 $( - \sqrt{2},\sqrt{2})$ 。 $\forall x \in ( - \sqrt{2},\sqrt{2})$ ，有

$$\int_{0}^{x}S(t)dt = \sum_{n = 1}^{\infty}{\int_{0}^{x}\frac{2n - 1}{2^{n}}}t^{2n - 2}dt = \sum_{n = 1}^{\infty}\frac{x^{2n - 1}}{2^{n}} = \frac{x}{2}\sum_{n = 1}^{\infty}\left( \frac{x^{2}}{2} \right)^{n - 1} = \frac{x}{2 - x^{2}}$$

于是，

$$S(x) = \left( \frac{x}{2 - x^{2}} \right)' = \frac{2 + x^{2}}{\left( 2 - x^{2} \right)^{2}},x \in ( - \sqrt{2},\sqrt{2})$$

$$\sum_{n = 1}^{\infty}\frac{2n - 1}{2^{2n - 1}} = \sum_{n = 1}^{\infty}\frac{2n - 1}{2^{n}}\left( \frac{1}{\sqrt{2}} \right)^{2n - 2} = S\left( \frac{1}{\sqrt{2}} \right) = \frac{10}{9}$$

二、证明 1. 由 $\lim_{n \rightarrow \infty}a_{n} = a$ 知数列有界，即 $\exists M > 0$ 使得 $|a_{n}| \leq M$ ，且 $\forall\varepsilon > 0,\exists N_{1} \in \mathbf{N}$ ，当 $n > N_{1}$ 时， $|a_{n} - a| < \frac{\varepsilon}{2}$ .

因为 $\exists N_{2} > N_{1}$ ，当 $n > N_{2}$ 时， $\frac{N_{1}(M + |a|)}{n} < \frac{\varepsilon}{2}$

于是，

$$\left| \frac{a_{1} + \cdots + a_{n}}{n} - a \right| \leq \frac{N_{1}(M + |a|)}{n} \cdot \frac{\varepsilon}{2} + \frac{(n - N_{1})}{n} \cdot \frac{\varepsilon}{2} < \varepsilon$$

所以，

$$\lim_{n \rightarrow \infty}\frac{a_{1} + a_{2} + \cdots + a_{n}}{n} = a$$

2.  对于 $i = 0,1,\cdots,p - 1$ ，令 $A_{n}^{(i)} = a_{(n + 1)p + i} - a_{np + i}$ ，易知 $\{ A_{n}^{(i)}\}$ 为 $\{ a_{n + p} - a_{n}\}$ 的子列.

由 $\lim_{n \rightarrow \infty}(a_{n + p} - a_{n}) = \lambda$ ，知 $\lim_{n \rightarrow \infty}A_{n}^{(i)} = \lambda$ ，从而

$$\lim_{n \rightarrow \infty}\frac{\mathbf{A}_{1}^{(i)} + \mathbf{A}_{2}^{(i)} + \cdots + \mathbf{A}_{n}^{(i)}}{n} = \lambda$$

而 $A_{1}^{(i)} + A_{2}^{(i)} + \cdots + A_{n}^{(i)} = a_{(n + 1)p + i} - a_{p + i}$ ，所以， $\lim_{n \rightarrow \infty}\frac{a_{(n + 1)p + i} - a_{p + i}}{n} = \lambda$ .

由 $\lim_{n \rightarrow \infty}\frac{a_{p + i}}{n} = 0$ ，知 $\lim_{n \rightarrow \infty}\frac{a_{(n + 1)p + i}}{n} = \lambda$

从而

$$\lim_{n \rightarrow \infty}\frac{a_{(n + 1)p + i}}{(n + 1)p + i} = \lim_{n \rightarrow \infty}\frac{n}{(n + 1)p + i} \cdot \frac{a_{(n + 1)p + i}}{n} = \frac{\lambda}{p}$$

即 $\forall n \in \mathbf{N},\exists n,p,i \in \mathbf{N},(0 \leq i \leq p - 1)$ ，使得 $m = np + i$ ，且当 $m \rightarrow \infty$ 时， $n \rightarrow \infty$ .所以， $\lim_{m \rightarrow \infty}\frac{a_{m}}{m} = \frac{\lambda}{p}$

## 三、证明 由马克劳林公式

$$f(x) = f(0) + \frac{1}{2}f^{''}(0)x^{2} + \frac{1}{6}f^{'''}(\eta)x^{3},x \in \lbrack - 1,1\rbrack,\eta\text{介于}0\text{与}x\text{之间}$$

分别取 $x = - 1$ 与1得

$$0 = f(0) + \frac{1}{2}f^{''}(0) - \frac{1}{6}f^{'''}(\eta_{1}),( - 1 < \eta_{1} < 0)$$

$$1 = f(0) + \frac{1}{2}f^{''}(0) + \frac{1}{6}f^{'''}(\eta_{2}),\quad(0 < \eta_{2} < 1)$$

将上面两式相减，可得

$$f^{'''}(\eta_{1}) + f^{'''}(\eta_{2}) = 6$$

由于 $f'''(x)$ 在 $\lbrack - 1,1\rbrack$ 上连续，所以 $f'''(x)$ 在 $\lbrack\eta_{1},\eta_{2}\rbrack$ 上必有最大值与最小值，记 $M = \max_{x \in \lbrack\eta_{1},\eta_{2}\rbrack}f'''(x)$ ， $m = \min_{x \in \lbrack\eta_{1},\eta_{2}\rbrack}f'''(x)$ ，则

$$m \leq \frac{1}{2}\lbrack f^{'''}(\eta_{1}) + f^{'''}(\eta_{2})\rbrack \leq M$$

由连续函数的介值定理知，至少存在一点 $x_{0} \in \lbrack\eta_{1},\eta_{2}\rbrack \subset ( - 1,1)$ ，使得

$$f^{'''}(x_{0}) = \frac{1}{2}\lbrack f^{'''}(\eta_{1}) + f^{'''}(\eta_{2})\rbrack = 3$$

四、解 在 x 轴的 x 处取一小段 dx，其质量是 $\rho dx$ ，到质点的距离为 $\sqrt{h^{2} + x^{2}}$ ，这一小段与质点的引力是 $dF = \frac{Gm\rho dx}{h^{2} + x^{2}}$ （其中 G 为引力常数）.

这个引力在水平方向的分量为 $dF_{x} = \frac{Gm\rho xdx}{(h^{2} + x^{2})^{3/2}}$ ，从而

$$F_{x} = \int_{a}^{+ \infty}\frac{Gm\rho xdx}{\left( h^{2} + x^{2} \right)^{3/2}} = \frac{Gm\rho}{2}\int_{a}^{+ \infty}\frac{d\left( x^{2} \right)}{\left( h^{2} + x^{2} \right)^{3/2}} = - Gm\rho\left( h^{2} + x^{2} \right)^{- 1/2}|_{a}^{+ \infty} = \frac{Gm\rho}{\sqrt{h^{2} + a^{2}}}$$

而 $dF$ 在竖直方向的分量为 $dF_{y} = \frac{Gm\rho hdx}{(h^{2} + x^{2})^{3/2}}$ ，故

$$F_{y} = \int_{a}^{+ \infty}\frac{Gm\rho hdx}{\left( h^{2} + x^{2} \right)^{3/2}} = \int_{\arctan\frac{a}{h}}^{\pi/2}\frac{Gm\rho h^{2}\sec^{2}dt}{h^{3}\sec^{3}t} = \frac{Gm\rho}{h}\int_{\arctan\frac{a}{h}}^{\pi/2}\cos tdt = \frac{Gm\rho}{h}\left( 1 - \sin\arctan\frac{a}{h} \right)$$

所求引力向量为 $\mathbf{F} = (F_{x},F_{y})$

五、解 对方程两边求导，得 $\left( \frac{\partial z}{\partial x} - \frac{1}{x^{2}} \right)F_{1} + \frac{\partial z}{\partial x}F_{2} = 0,\frac{\partial z}{\partial y}F_{1} + \left( \frac{\partial z}{\partial y} - \frac{1}{y^{2}} \right)F_{2} = 0$

由此解得， $\frac{\partial z}{\partial x} = \frac{F_{1}}{x^{2}(F_{1} + F_{2})}$ ， $\frac{\partial z}{\partial y} = \frac{F_{2}}{y^{2}(F_{1} + F_{2})}$ .所以， $x^{2}\frac{\partial z}{\partial x} + y^{2}\frac{\partial z}{\partial y} = 1.$

将上式再求导，得 $x^{2}\frac{\partial^{2}z}{\partial x^{2}} + y^{2}\frac{\partial^{2}z}{\partial y\partial x} = - 2x\frac{\partial z}{\partial x},x^{2}\frac{\partial^{2}z}{\partial x\partial y} + y^{2}\frac{\partial^{2}z}{\partial y^{2}} = - 2y\frac{\partial z}{\partial y}$ 两式分别乘以 $x,y$ 相加得到， $x^{3}\frac{\partial^{2}z}{\partial x^{2}} + xy(x + y)\frac{\partial^{2}z}{\partial x\partial y} + y^{3}\frac{\partial^{2}z}{\partial y^{2}} = - 2$

六、解 由 $\Sigma$ 的面积为 $4\pi$ 可见；当 a, b, c 都为零时，等式成立.

当它们不全为零时，可知，原点到平面 $ax + by + cz + d = 0$ 的距离是 $\frac{|d|}{\sqrt{a^{2} + b^{2} + c^{2}}}$

设平面 $P_{u}$ ： $u = \frac{ax + by + cz}{\sqrt{a^{2} + b^{2} + c^{2}}}$ ，其中 $u$ 固定，则 $|u|$ 是原点到平面 $P_{u}$ 的距离. 平面 $P_{u}$ 与球面 $\sum$ 相截，当且仅当 $- 1 \leq u \leq 1$ . 在 $P_{u}$ 与 $\sum$ 的交线上有 $f(ax + by + cz) = f(\sqrt{a^{2} + b^{2} + c^{2}}u)$ .

当 $du$ 很小时，以两平行平面 $P_{u}$ ， $P_{u + du}$ 截 $\Sigma$ ，取两平面所夹的球面面积为面积微元，则

$$dS = 2\pi(\sqrt{1 - u^{2}})\frac{du}{\sqrt{1 - u^{2}}} = 2\pi du$$

（这部分摊开可以看成一个细长条，这个细长条的长是 $2\pi(\sqrt{1 - u^{2}})$ ，宽是 $\frac{du}{\sqrt{1 - u^{2}}}$ ）

所以

$$I = \iint_{\Sigma}^{}f(ax + by + cz)dS = 2\pi\int_{- 1}^{1}f(\sqrt{a^{2} + b^{2} + c^{2}}u)du$$

## 第三届决赛试题解答（2012）

$$\begin{matrix}
\lim_{x \rightarrow 0}\frac{\sin^{2}x - x^{2}\cos^{2}x}{x^{2}\sin^{2}x} = \lim_{x \rightarrow 0}\frac{\sin^{2}x - x^{2}\cos^{2}x}{x^{4}} = \lim_{x \rightarrow 0}\frac{(\sin x + x\cos x)(\sin x - x\cos x)}{x^{4}} \\
 = \lim_{x \rightarrow 0}\frac{\sin x + x\cos x}{x} \cdot \lim_{x \rightarrow 0}\frac{\sin x - x\cos x}{x^{3}} = 2\lim_{x \rightarrow 0}\frac{x\sin x}{3x^{2}} = \frac{2}{3}\lim_{x \rightarrow 0}\frac{\sin x}{x} = \frac{2}{3}
\end{matrix}$$

2.  易得

$$\begin{matrix}
I = \lim_{t \rightarrow 0^{+}}\frac{1}{t^{3}}\left\lbrack \left( 1 + \frac{t^{2}}{2} - t^{3}\tan t \right)e^{t} - \sqrt{1 + t^{6}} \right\rbrack = \lim_{t \rightarrow 0^{+}}\frac{1}{t^{3}}\left\lbrack \left( 1 + \frac{t^{2}}{2} \right)e^{t} - 1 \right\rbrack \\
 = \lim_{t \rightarrow 0^{+}}\frac{2 + 2t + t^{2}}{6t^{2}} \cdot \lim_{t \rightarrow 0^{+}}e^{t} = + \infty
\end{matrix}$$

3.  $z = f(x,y)$ 两边对 x 求两次偏导，分别得

$$0 = f_{x} + f_{y}\frac{\partial y}{\partial x},0 = f_{xx} + 2f_{xy}\frac{\partial y}{\partial x} + f_{yy}\left( \frac{\partial y}{\partial x} \right)^{2} + f_{y}\frac{\partial^{2}y}{\partial x^{2}}$$

由前式解出 $\frac{\partial y}{\partial x} = - \frac{f_{x}}{f_{y}}$ ，代入后式得： $\frac{f_{y}^{2}f_{xx} - 2f_{xy}f_{x}f_{y} + f_{x}^{2}f_{yy}}{f_{y}^{2}} + f_{y}\frac{\partial^{2}y}{\partial x^{2}} = 0$

由题设条件，我们得到 $f_{y}\frac{\partial^{2}y}{\partial x^{2}} = 0$ ，故 $\frac{\partial^{2}y}{\partial x^{2}} = 0$ 。

$$\begin{matrix}
I = \int\left( 1 + x - \frac{1}{x} \right)e^{x + \frac{1}{x}}dx = \int e^{x + \frac{1}{x}}dx + \int x\left( 1 - \frac{1}{x^{2}} \right)e^{x + \frac{1}{x}}dx \\
 = \int e^{x + \frac{1}{x}}dx + xe^{x + \frac{1}{x}} - \int e^{x + \frac{1}{x}}dx = xe^{x + \frac{1}{x}} + C
\end{matrix}$$

5.  联立 $x^{2} + y^{2} = az,z = 2a - \sqrt{x^{2} + y^{2}}$ ，解得两曲面的交线所在的平面为 $z = a$ （舍去 $z = 4a$ ），它将立体的表面分割为 $S_{1}$ 和 $S_{2}$ 两部分，它们在 $xOy$ 平面的投影均为 $x^{2} + y^{2} \leq a^{2}$ .

立体的表面积为

$$S = \iint_{x^{2} + y^{2} \leq a^{2}}^{}\left( \sqrt{1 + \frac{4x^{2}}{a^{2}} + \frac{4y^{2}}{a^{2}}} + \sqrt{2} \right)dxdy = \int_{0}^{2\pi}d\theta\int_{0}^{a}\frac{\sqrt{a^{2} + 4r^{2}}}{a}rdr + \sqrt{2}\pi a^{2} = \pi a^{2}\left( \frac{5\sqrt{5} - 1}{6} + \sqrt{2} \right)$$

二、证明 记 $f(x) = \frac{x}{\cos^{2}x + x^{\alpha}\sin^{2}x}$ .

若 $\alpha \leq 0$ ，则 $f(x) \geq \frac{x}{2}(\forall x > 1)$ ；若 $0 < \alpha \leq 2$ ，则 $\alpha - 1 \leq 1$ ，而 $f(x) \geq \frac{x^{1 - \alpha}}{2}(\forall x > 1)$ 。所以 $\int_{0}^{+ \infty}\frac{x}{\cos^{2}x + x^{\alpha}\sin^{2}x}dx$ 发散；

若 $\alpha > 2$ ，记 $a_{n} = \int_{n\pi}^{(n + 1)\pi}f(x)dx$ ，则考虑级数 $\sum_{n = 1}^{\infty}a_{n}$ 敛散性即可.

当 $n\pi \leq x \leq (n + 1)\pi$ 时，

$$\frac{n\pi}{1 + (n + 1)^{\alpha}\pi^{\alpha}\sin^{2}x} \leq f(x) = \frac{x}{1 + x^{\alpha}\sin^{2}x} \leq \frac{(n + 1)\pi}{1 + n^{\alpha}\pi^{\alpha}\sin^{2}x}$$

对任何 $b > 0$ ，我们有

$$\int_{n\pi}^{(n + 1)\pi}\frac{dx}{1 + b\sin^{2}x} = 2\int_{0}^{\pi/2}\frac{dt}{1 + b\sin^{2}x} = 2\int_{0}^{\pi/2}\frac{d\cot x}{b + \csc^{2}x} = 2\int_{0}^{+ \infty}\frac{dt}{b + 1 + t^{2}} = \frac{\pi}{\sqrt{b + 1}}.$$

这样，存在 $0 < A_{1} \leq A_{2}$ ，使得 $\frac{A_{1}}{n^{\alpha/2 - 1}} \leq a_{n} \leq \frac{A_{2}}{n^{\alpha/2 - 1}}$ ，从而可知：当 $\alpha > 4$ ，所讨论的积分收敛，否则发散.

三、证明 因为 $f(x)$ 在 $( - \infty,\infty)$ 上无穷次可微，且 $|f^{(k)}(x)| \leq M,(k = 1,2,\cdots)$ ，所以

$$f(x) = \sum_{n = 0}^{\infty}\frac{f^{(n)}(0)}{n!}x^{n}$$

由于， $f\left( \frac{1}{2^{n}} \right) = 0,\ (n = 1,2,\cdots)$ ，得 $f(0) = \lim_{n \rightarrow \infty}f\left( \frac{1}{2^{n}} \right) = 0$ .

于是

$$f'(0) = \lim_{n \rightarrow \infty}\frac{f\left( \frac{1}{2^{n}} \right) - f(0)}{\frac{1}{2^{n}}} = 0$$

由罗尔定理知，对于自然数 $n$ ，在 $\left\lbrack \frac{1}{2^{n + 1}},\frac{1}{2^{n}} \right\rbrack$ 上，存在 $\xi_{n}^{(1)} \in \left( \frac{1}{2^{n + 1}},\frac{1}{2^{n}} \right)$ ，使得

$f'(\xi_{n}^{(1)}) = 0$ ，从而 $\xi_{n}^{(1)} \rightarrow 0(n \rightarrow \infty),(n = 1,2,3,\cdots)$

这里， $\xi_{1}^{(1)} > \xi_{2}^{(1)} > \xi_{3}^{(1)} > \ldots > \xi_{n}^{(1)} > \xi_{n + 1}^{(1)} > \ldots$

在 $\left\lbrack \xi_{n + 1}^{(1)},\xi_{n}^{(1)} \right\rbrack(n = 1,2,\cdots)$ 上，对 $f'(x)$ 应用罗尔定理，则存在 $\xi_{n}^{(2)} \in (\xi_{n + 1}^{(1)},\xi_{n}^{(1)})$ ，使得 $f''(\xi_{n}^{(2)}) = 0$ ，且 $\xi_{n}^{(2)} \rightarrow 0(n \rightarrow \infty)$ ，于是 $f''(0) = \lim_{n \rightarrow \infty}\frac{f'(\xi_{n}^{(2)}) - f'(0)}{\xi_{n}^{(2)}} = 0$ .

类似地，对于任意的 $n$ ，有 $f^{(n)}(0) = 0$ 。由（\*）式得 $f(x) = \sum_{n = 0}^{\infty}\frac{f^{(n)}(0)}{n!}x^{n} \equiv 0$ 。

四、解 1. $J = \iint_{D}^{}\left\lbrack (c + x)^{2} + y^{2} \right\rbrack\rho dxdy$ $= 2\rho\int_{0}^{\pi}d\varphi\int_{0}^{1}(c^{2} + 2act\cos\varphi + a^{2}t^{2}\cos^{2}\varphi + b^{2}t^{2}\sin^{2}\varphi)abtdt$ $= \frac{ab\pi}{4}(5a^{2} - 3b^{2})\rho$
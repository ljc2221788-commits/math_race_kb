chars=11627 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=8/14
18. 证明 对于正整数 K 及 $K - 1 \leq x < K$ ，我们有 $\sqrt{K} > \sqrt{x}$ ，所以 $\sqrt{K} > \int_{K - 1}^{K}\sqrt{x}dx$ ，相加则得 $\sqrt{1} + \sqrt{2} + \cdots + \sqrt{n} > \int_{0}^{n}\sqrt{x}dx = \frac{2}{3}n^{3/2}$ .

因为 $\sqrt{x}$ 为严格上凸函数，则对应于区间 $\lbrack K - 1,K\rbrack$ 上的曲边梯形面积大于对应弦的梯形面积（附图2.5），即

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId168.jpg){width="3.3333333333333335in" height="2.0833333333333335in"}

$$\frac{1}{2}(\sqrt{K - 1} + \sqrt{K}) < \int_{K - 1}^{K}\sqrt{x}dx$$

附图 2.5

所以

$$\begin{aligned}
\sqrt{1} + \sqrt{2} + \ldots + \sqrt{n} & = \frac{1}{2}(\sqrt{0} + \sqrt{1}) + \frac{1}{2}(\sqrt{1} + \sqrt{2}) + \ldots + \frac{1}{2}(\sqrt{n - 1} + \sqrt{n}) + \frac{1}{2}\sqrt{n} \\
 & < \int_{0}^{n}\sqrt{x}dx + \frac{1}{2}\sqrt{n} = \frac{4n + 3}{6}\sqrt{n}
\end{aligned}$$

19. 解 被积函数乘积中的第一部分为 $xe^{- x^{2}/2}$ ，且对任何 $x \geq 0$ ，其值都大于等于 0，所以由单调收敛定理得，所求积分等于

由分部积分法，有

$$\begin{matrix}
\lim_{n \rightarrow \infty}\int_{0}^{\infty}xe^{- x^{2}/2}\sum_{k = 0}^{n}\frac{x^{2k}}{2^{2k}(k!)^{2}}dx = \sum_{k = 0}^{n}{\int_{0}^{\infty}\frac{x^{2k + 1}e^{- x^{2}/2}}{2^{2k}(k!)^{2}}}dx \\
\int_{0}^{\infty}x^{2k + 1}e^{- x^{2}/2}dx = 2k\int_{0}^{\infty}x^{2k - 1}e^{- x^{2}/2}dx
\end{matrix}$$

对 $k$ 作递推，有

$$\int_{0}^{+ \infty}x^{2k + 1}e^{- x^{2}/2}dx = 2^{k}k!\int_{0}^{+ \infty}xe^{- x^{2}/2}dx = 2^{k}k!\lbrack - e^{- x^{2}/2}\rbrack_{0}^{+ \infty} = 2^{k}k!$$

所以所求积分值为

$$\sum_{k = 0}^{\infty}(2^{k}k!)^{- 1} = \sqrt{e}$$

注：上面的积分也可以利用 $\Gamma$ 函数来计算，即

$$\int_{0}^{\infty}x^{2k + 1}e^{- x^{2}/2}dx\overset{x^{2} = 2t}{=}2^{k}\int_{0}^{\infty}t^{k}e^{- t}dt = 2^{k}\Gamma(k + 1) = 2^{k}k!$$

20. 证明 由于 $\int_{1}^{+ \infty}\sin x\sin x^{2}dx = \lim_{b \rightarrow + \infty}\int_{1}^{b}\sin x\sin x^{2}dx$ 。考虑定积分 $\int_{1}^{b}\sin x\sin x^{2}dx$ ，对其应用分部积分得

$$\begin{aligned}
\int_{1}^{b}\sin x\sin x^{2}dx & = \int_{1}^{b}\frac{\sin x}{x}d\left( - \frac{\cos x^{2}}{2} \right) \\
 & = \left( \frac{\sin x}{x} \right)\left( \frac{- \cos x^{2}}{2} \right)|_{1}^{b} - \int_{1}^{b}\left( \frac{- \cos x^{2}}{2} \right)\left( \frac{- \sin x}{x^{2}} + \frac{\cos x}{x} \right)dx \\
 & = \left( \frac{\sin x}{x} \right)\left( \frac{- \cos x^{2}}{2} \right)|_{1}^{b} - \int_{1}^{b}\frac{\cos x^{2}\sin x}{2x^{2}}dx + \int_{1}^{b}\frac{\cos x^{2}\cos x}{2x}dx \\
 & = \left( \frac{\sin x}{x} \right)\left( \frac{- \cos x^{2}}{2} \right)|_{1}^{b} - \int_{1}^{b}\frac{\cos x^{2}\sin x}{2x^{2}}dx + \frac{\cos x}{2x^{2}}\left( \frac{\sin x^{2}}{2} \right)|_{1}^{b} - \\
 & \int_{1}^{b}\left( \frac{\sin x^{2}}{2} \right)\left\lbrack \frac{1}{2}\left( \frac{- \sin x}{x^{2}} - \frac{2\cos x}{x^{3}} \right) \right\rbrack dx
\end{aligned}$$

由于 $\lim_{b \rightarrow + \infty}\frac{\sin b\cos b^{2}}{b} = 0$ ，以及 $\lim_{b \rightarrow + \infty}\frac{\cos b\sin b^{2}}{b^{2}} = 0$ ，故只需证明，当 $b \rightarrow + \infty$ 时， $\int_{1}^{b}\frac{\cos x^{2}\sin x}{x^{2}}dx,$ $\int_{1}^{b}\frac{\sin x^{2}\sin x}{x^{2}}dx,\int_{1}^{b}\frac{\sin x^{2}\cos x}{x^{3}}dx$ 都收敛.

因为在 $(1, + \infty)$ ，有 $\left| \frac{\cos x^{2}\sin x}{x^{2}} \right| \leq \frac{1}{x^{2}}$ ， $\left| \frac{\sin x^{2}\sin x}{x^{2}} \right| \leq \frac{1}{x^{2}}$ ， $\left| \frac{\sin x^{2}\cos x}{x^{3}} \right| \leq \frac{1}{x^{3}}$ ，

而 $\int_{1}^{+ \infty}\frac{1}{x^{2}}dx$ 和 $\int_{1}^{+ \infty}\frac{1}{x^{3}}dx$ 都收敛. 故以上三个积分都绝对收敛. 所以 $\int_{1}^{+ \infty}\sin x\sin x^{2}dx$ 收敛

21. 证明 我们要证明 $\sum_{k = 0}^{n}\frac{n^{k}}{k!} = e^{n} - \frac{1}{n!}\int_{0}^{n}(n - t)^{n}e^{t}dt > \frac{e^{n}}{2}$ ，或等价地证明

$n! > 2e^{- n}\int_{0}^{n}(n - t)^{n}e^{t}dt$ ，即 $\int_{0}^{\infty}t^{n}e^{- t}dt > 2e^{- n}\int_{0}^{n}(n - t)^{n}e^{t}dt$

令 $u = n - t$ ，则上式可变换为 $\int_{0}^{\infty}t^{n}e^{- t}dt > 2\int_{0}^{n}u^{n}e^{- n}du$ ，它等价于

$$\int_{0}^{\infty}u^{n}e^{- u}du > 2\int_{0}^{n}u^{n}e^{- u}du\quad\text{即}\quad\int_{n}^{\infty}u^{n}e^{- u}du > \int_{0}^{n}u^{n}e^{- u}du$$

左边积分令 $u = n + h$ ，右边积分令 $u = n - h$ ，则不等式变为

$$\int_{0}^{\infty}(n + h)^{n}e^{- (n + h)}dh > \int_{0}^{n}(n - h)^{n}e^{- (n - h)}dh,\text{即}\int_{0}^{\infty}(n + h)^{n}e^{- h}dh > \int_{0}^{n}(n - h)^{n}e^{h}dh$$

令 $f(u) = u^{n}e^{- u}$ ，则只需证明：对于 $0 \leq h \leq n$ 有 $f(n + h) \geq f(n - h)$ 就可以了，这等价于 $(n + h)^{n}e^{- h} \geq (n - h)^{n}e^{h}$ ， $n\ln(n + h) - h \geq n\ln(n - h) + h$ .

令 $g(h) = n\ln(n + h) - n\ln(n - h) - 2h$ ，则 $g(0) = 0$ ，而且对于 $0 < h < n$ 有

$$\frac{dg}{dh} = \frac{n}{n + h} + \frac{n}{n - h} - 2 = \frac{2n^{2}}{n^{2} - h^{2}} - 2 > 0$$

因此，对于 0 \< h \< n 有 $g(h) > 0$ ，即得所需要的结果.

注：泰勒公式的积分余项形式为： $f(x) = \sum_{k = 0}^{n}\frac{f^{(k)}(x_{0})}{k!} + \frac{1}{n!}\int_{x_{0}}^{x}(x - t)^{n}f^{(n + 1)}(t)\, dt$ ．这可由 $f(x) - f(x_{0}) = - \int_{x_{0}}^{x}f'(t)\, d(x - t)$ 逐次作分部积分得到.

22. 证明 设区域的最大直径为 $2d$ . 用反证法, 假定 $d < \frac{1}{2}$ , 取某个最大直径为 $x$ 轴并以它的中心为原点, 则该区域必被限定于 $x = - d$ 和 $x = d$ 之间. 这区域的上边界与下边界都是 $x$ 的函数. 由于凸性, 可将它们记为 $f(x)$ 及 $- g(x)$ , 这里 $f$ 与 $g$ 在 $- d \leq x \leq d$ 上为非负. 在上下边界线上分别取点 $P(x,f(x))$ 与 $Q( - x, - g( - x))( - d \leq x \leq d)$ , 则有 $|PQ| < 1$ , 即 $f(x) + g( - x) < \sqrt{1 - 4x^{2}}$ .

则该区域的面积则为

$$\begin{aligned}
\int_{- d}^{d}\lbrack f(x) - ( - g(x))\rbrack dx & = \int_{- d}^{d}\lbrack f(x) + g(x)\rbrack dx = \int_{- d}^{d}f(x)dx + \int_{d}^{- d}g( - t)d( - t) \\
 & = \int_{- d}^{d}\lbrack f(x) + g( - x)\rbrack dx < \int_{- d}^{d}\sqrt{1 - 4x^{2}}dx < \int_{- \frac{1}{2}}^{\frac{1}{2}}\sqrt{1 - 4x^{2}}dx = \frac{\pi}{4}
\end{aligned}$$

这个矛盾表明 $d \geq \frac{1}{2}$ ，即至少存在一对相距为 1 的点.

23. 证明 由形心的定义并限制为正，有

$$g(x) = \frac{\int_{0}^{x}tf(t)dt}{\int_{0}^{x}f(t)dt},x \neq 0$$

令 $F(x) = \int_{0}^{x}f(t)dt$ ，则 $F'(x) = f(x)$ ，①式成为

微分得

所以 $F$ 满足线性微分方程

$$\begin{matrix}
F(x)g(x) = \int_{0}^{x}tf(t)dt \\
F'(x)g(x) + F(x)g'(x) = xf(x) = xF'(x) \\
F'(x) = \frac{g'(x)}{x - g(x)}F(x)
\end{matrix}$$

解得 $F(x) = Ae^{\psi(x)}$ ，这里 $A$ 是正的常数，并且

$$\psi(x) = \int_{0}^{x}\frac{g'(t)}{t - g(x)}dt = \int_{0}^{x}\frac{dt}{t - g(t)} - \ln(x - g(x))$$

于是

$$F(x) = \frac{A}{x - g(x)}\exp\int_{0}^{x}\frac{dt}{t - g(t)}$$

将④式代入②式得

$$f(x) = A\frac{g'(x)}{(x - g(x))^{2}}\exp\int_{0}^{x}\frac{dt}{t - g(t)}$$

即为所求.

在问题的条件下对所有的正的 $x$ ，有 $x > g(x)$ ，即分母 $x - g(x)$ 不能造成函数的奇异性。对于 $x < 0$ 有 $g(x) > 0$ ，故必须用 $\ln(g(x) - x)$ 代换③式中的 $\ln(x - g(x))$ ，则⑤式成为

$$f(x) = \frac{- Ag'(x)}{(x - g(x))^{2}}\exp\int_{0}^{x}\frac{dt}{t - g(t)}$$

在这种情形下，④式的常数 A 一定是负的，再次得所求公式.

24. 证明 由于立体的平行截面面积为 $a_{0}z^{3} + a_{1}z^{2} + a_{2}z + a_{3}$ ，其体积为

$$V = \int_{- h/2}^{h/2}\left( a_{0}z^{3} + a_{1}z^{2} + a_{2}z + a_{3} \right)dz = \frac{a_{1}h^{3}}{12} + a_{3}h$$

而两底的面积与 $M$ 的面积由

$$B_{1} = \frac{a_{0}h^{3}}{8} + \frac{a_{1}h^{2}}{4} + \frac{a_{2}h}{2} + a_{3},\quad B_{2} = - \frac{a_{0}h^{3}}{8} + \frac{a_{1}h^{2}}{4} - \frac{a_{2}h}{2} + a_{3},\quad M = a_{3}$$

得出，代入公式 $(1/3)h(B_{1} + B_{2} + 4M)$ ，得

$$\frac{1}{6}h\left( \frac{a_{1}h^{2}}{2} + 6a_{3} \right) = \frac{a_{1}h^{3}}{12} + a_{3}h = V$$

关于锥和球的情形：对于锥，将顶点放在平面 z = h / 2 上，底放在平面 z = -h / 2 上，则坐标 z 处水平截面面积为

$$A = (B/h^{2})(z - (h/2))^{2},\quad\left( \because\frac{A}{B} = \frac{(z - (h/2))^{2}}{h^{2}} \right)$$

取 z=0 得 M=B/4，这里 B 是底的面积. 故

$$V = (h/6)(B + 4(B/4) + 0) = (1/3)Bh$$

这是熟知的结果.

对于半径为 $r = h/2$ ，夹于两平面 $z = - h/2$ 和 $z = h/2$ 之间的球，其在 $z$ 的水平截面面积为 $A = \pi(r^{2} - z^{2})$ ，故 $V = (h/6)(0 + 4\pi r^{2} + 0) = (4/3)\pi r^{3}.$

在球与锥的截面面积公式中， $z^{3}$ 的系数 $a_{0}$ 等于 0.

## 综合题4

1.  解 三条直线相互平行，其方向向量为 $s = (0,1,1)$ ，过原点作垂直于三条直线的平面

$$\pi:y + z = 0$$

平面 $\pi$ 与三直线的交点分别为 $O(0,0,0),A(0, - 1,1),B(\sqrt{2},0,0)$ 。设平面 $\pi$ 上过此三点的圆的圆心为 $C(x_{0},y_{0},z_{0})$ ，则由 $OC = AC = BC$ ，及 $y_{0} + z_{0} = 0$ 可得 $x_{0} = \frac{\sqrt{2}}{2},y_{0} = - \frac{1}{2},z_{0} = \frac{1}{2}$ 。因此圆柱面的轴线

方程为

$$L:\frac{x - \frac{\sqrt{2}}{2}}{0} = \frac{y + \frac{1}{2}}{1} = \frac{z - \frac{1}{2}}{1}$$

又

$$OC = \sqrt{\left( \frac{\sqrt{2}}{2} \right)^{2} + \left( - \frac{1}{2} \right)^{2} + \left( \frac{1}{2} \right)^{2}} = 1$$

故圆柱面的半径为 1.

设 $P(x,y,z)$ 是圆柱面上的任一点，则它到直线 $L$ 的距离为1，由点到直线的距离公式，有

$$1 = \frac{\left. \parallel\overrightarrow{CP} \times \mathbf{s} \right.\parallel}{\left. \parallel\mathbf{s} \right.\parallel} = \frac{\left. \parallel\left( x - \frac{\sqrt{2}}{2},y + \frac{1}{2},z - \frac{1}{2} \right) \times (0,1,1) \right.\parallel}{\left. \parallel(0,1,1) \right.\parallel} = \frac{\left. \parallel\left( y - z + 1, - x + \frac{\sqrt{2}}{2},x - \frac{\sqrt{2}}{2} \right) \right.\parallel}{\sqrt{2}}$$

即

$$2x^{2} + y^{2} + z^{2} - 2yz - 2\sqrt{2}x + 2y - 2z = 0$$

这就是所求的圆柱面方程.

2.  证明 不妨设 $f(x,y)$ 关于变量 $x$ 是单调的，设 $(x_{0},y_{0})$ 是 $D$ 内任一点，由 $f(x,y)$ 关于 $x$ 连续，则对 $\forall\varepsilon > 0$ ， $\exists\delta_{1} > 0$ ，当 $|x - x_{0}| < \delta_{1}$ 时，有

$$\mid f(x,y_{0}) - f(x_{0},y_{0}) \mid < \frac{1}{2}\varepsilon$$

对于点 $(x_{0} - \delta_{1},y_{0})$ 和 $(x_{0} + \delta_{1},y_{0})$ ，因为 $f(x,y)$ 关于y连续，所以对于上述 $\varepsilon,\exists\delta_{2} > 0$ ，当 $|y - y_{0}| < \delta_{2}$ 时，有

$$\mid f(x_{0} - \delta_{1},y) - f(x_{0} - \delta_{1},y_{0}) \mid < \frac{1}{2}\varepsilon\text{和} \mid f(x_{0} + \delta_{1},y) - f(x_{0} + \delta_{1},y_{0}) \mid < \frac{1}{2}\varepsilon$$

令 $\delta = \min\{\delta_{1},\delta_{2}\}$ ，则当 $|x - x_{0}| < \delta,|y - y_{0}| < \delta$ 时，由 $f(x,y)$ 关于 $x$ 单调，记 $\Delta x = x - x_{0}$ ， $\Delta y = y - y_{0}$ ，有 $|f(x_{0} + \Delta x,y_{0} + \Delta y) - f(x_{0},y_{0})|$

$$\leq \max\left\{ \mid f(x_{0} + \delta_{1},y_{0} + \Delta y) - f(x_{0},y_{0}) \mid , \mid f(x_{0} - \delta_{1},y_{0} + \Delta y) - f(x_{0},y_{0}) \mid \right\}$$

而

$$\mid f(x_{0} \pm \delta_{1},y_{0} + \Delta y) - f(x_{0},y_{0}) \mid$$

$$\leq \left| f\left( x_{0} \pm \delta_{1},y_{0} + \Delta y \right) - f\left( x_{0} \pm \delta_{1},y_{0} \right) \right| + \left| f\left( x_{0} \pm \delta_{1},y_{0} \right) - f\left( x_{0},y_{0} \right) \right| \leq \frac{1}{2}\varepsilon + \frac{1}{2}\varepsilon = \varepsilon$$

于是当 $|x - x_{0}| < \delta$ ， $|y - y_{0}| < \delta$ 时，有 $|f(x,y) - f(x_{0},y_{0})| < \varepsilon$ ，即 $f(x,y)$ 在点 $(x_{0},y_{0})$ 连续，由 $(x_{0},y_{0})$ 的任意性有 $f(x,y)$ 在D内连续.

3.  解 方程 $\int_{1}^{xy}f(t)\, dt = x\int_{1}^{y}f(t)\, dt + y\int_{1}^{y}f(t)\, dt$ 两边对 $x$ 求偏导得

$$yf(xy) = \int_{1}^{y}f(t)dt + yf(x)$$

上式两边对 $y$ 求偏导得

$$f(xy) + xy'f(xy) = f(y) + f(x)$$

令 $y = 1$ 且利用 $f(1) = 1$ 得 $f'(x) = \frac{1}{x}$ ， $f(x) = \ln x + 1$

再在方程 $F(xe^{x + y},f(xy)) = x^{2} + y^{2}$ 两边对 x 求偏导得

$$F_{u}(u,v)\left\lbrack e^{x + y} + xe^{x + y}\left( 1 + \frac{dy}{dx} \right) \right\rbrack + F_{v}(u,v)\left( \frac{1}{x} + \frac{1}{y}\frac{dy}{dx} \right) = 2x + 2y\frac{dy}{dx}$$

其中 $u = xe^{x + y}$ ， $v = \ln(xy) + 1$ 。由上式解得

$$\frac{dy}{dx} = \frac{2x - F_{u}(u,v) \cdot e^{x + y}(1 + x) - F_{v}(u,v) \cdot \frac{1}{x}}{F_{u}(u,v) \cdot xe^{x + y} + F_{v}(u,v) \cdot \frac{1}{y} - 2y}$$

4.  证明 所证等式即为 $u_{x}^{2} + u_{y}^{2} + u_{z}^{2} = 2(xu_{x} + yu_{y} + zu_{z})$ .

将方程 $\frac{x^{2}}{a^{2} + u} + \frac{y^{2}}{b^{2} + u} + \frac{z^{2}}{c^{2} + u}$ 中的 $u$ 视为 $x,y,z$ 的函数，在方程两边对 $x$ 求偏导得

$$\frac{(a^{2} + u)2x - x^{2}u_{x}}{(a^{2} + u)^{2}} - \frac{y^{2}u_{x}}{(b^{2} + u)^{2}} - \frac{z^{2}u_{x}}{(c^{2} + u)^{2}} = 0$$

即

$$\frac{2x}{a^{2} + u} = \left\lbrack \frac{x^{2}}{(a^{2} + u)^{2}} + \frac{y^{2}}{(b^{2} + u)^{2}} + \frac{z^{2}}{(c^{2} + u)^{2}} \right\rbrack u_{x}$$

由 $x,y,z$ 的轮换对称性有

$$\frac{2y}{b^{2} + u} = \left\lbrack \frac{x^{2}}{(a^{2} + u)^{2}} + \frac{y^{2}}{(b^{2} + u)^{2}} + \frac{z^{2}}{(c^{2} + u)^{2}} \right\rbrack u_{y}$$

$$\frac{2z}{c^{2} + u} = \left\lbrack \frac{x^{2}}{(a^{2} + u)^{2}} + \frac{y^{2}}{(b^{2} + u)^{2}} + \frac{z^{2}}{(c^{2} + u)^{2}} \right\rbrack u_{z}$$

将上面三式平方后相加，并在等式两端约去公因子，得

$$4 = \left\lbrack \frac{x^{2}}{(a^{2} + u)^{2}} + \frac{y^{2}}{(b^{2} + u)^{2}} + \frac{z^{2}}{(c^{2} + u)^{2}} \right\rbrack(u_{x}^{2} + u_{y}^{2} + u_{z}^{2})$$

将①，②，③式分别乘以 x, y, z 后相加，再利用题设条件，得
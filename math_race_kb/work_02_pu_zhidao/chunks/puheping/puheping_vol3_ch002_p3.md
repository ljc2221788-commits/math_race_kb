chars=11687 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 D 全国大学生数学竞赛试题（非数学类） | part=3/8
$$\frac{1}{y}\int_{0}^{y}xf(x)dx = \frac{1}{y}\int_{0}^{y}xdF(x) = \frac{1}{y}xF(x)|_{x = 0}^{x = y} - \frac{1}{y}\int_{0}^{y}F(x)dx = F(y) - \frac{1}{y}\int_{0}^{y}F(x)dx$$

根据洛必达法则和变上限积分的求导公式，不难看出

$$\lim_{y \rightarrow + \infty}\frac{1}{y}\int_{0}^{y}F(x)dx = \lim_{y \rightarrow + \infty}F(y) = l$$

因此， $\lim_{y \rightarrow + \infty}\frac{1}{y}\int_{0}^{y}xf(x)dx = l - l = 0.$

五、证明（1）令 $F(x) = f(x) - x$ ，则 $F(x)$ 在\[0,1\]上连续，且有 $F\left( \frac{1}{2} \right) = \frac{1}{2} > 0,F(1) = - 1 < 0$

所以，存在一个 $\xi \in \left( \frac{1}{2},1 \right)$ ，使得 $F(\xi) = 0$ ，即 $F(\xi) = \xi$ 。

（2）令 $G(x) = e^{- x}\lbrack f(x) - x\rbrack$ ，那么 $G(0) = G(\xi) = 0$ 。这样，存在一个 $\eta \in (0,\xi)$ ，使得 $G'(\eta) = 0$ 。即 $G'(\eta) = e^{- \eta}\lbrack f'(\eta) - 1\rbrack - e^{- \eta}\lbrack f(\eta) - \eta\rbrack = 0$ ，也即 $f'(\eta) = f(\eta) - \eta + 1$ ，证毕。

六、证明 因为

$$e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right) < 1,(\forall t > 0)$$

故有

$$F\left( \frac{n}{2} \right) = \int_{0}^{\frac{n}{2}}e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right)dt < \frac{n}{2}$$

下面只需证明 $F(n) > \frac{n}{2}$ 即可. 因为

$$\begin{aligned}
F(n) & = \int_{0}^{n}e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right)dt = - \int_{0}^{n}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right){de}^{- t} \\
 & = 1 - e^{- n}\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} \right) + \int_{0}^{n}e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n - 1}}{(n - 1)!} \right)dt
\end{aligned}$$

由此推出

$$\begin{matrix}
F(n) = \int_{0}^{n}e^{- t}\left( 1 + \frac{t}{1!} + \frac{t^{2}}{2!} + \ldots + \frac{t^{n}}{n!} \right)dt \\
 = 1 - e^{- n}\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} \right) + 1 - e^{- n}\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n - 1}}{(n - 1)!} \right) \\
 + \ldots + 1 - e^{- n}\left( 1 + \frac{n}{1!} \right) + 1 - e^{- n}
\end{matrix}$$

记 $a_{i} = \frac{n^{i}}{i!}$ ，那么 $a_{0} = 1 < a_{1} < a_{2} < \cdots < a_{n}$ ．观察下面的方阵

$$\begin{pmatrix}
a_{0} & 0 & \ldots & 0 \\
a_{0} & a_{1} & \ldots & 0 \\
 \vdots & \vdots & \ddots & 0 \\
a_{0} & a_{1} & \ldots & a_{n}
\end{pmatrix} + \begin{pmatrix}
a_{0} & a_{1} & \ldots & a_{n} \\
0 & a_{1} & \ldots & a_{n} \\
0 & \vdots & \ddots & \vdots \\
0 & 0 & 0 & a_{n}
\end{pmatrix} = \begin{pmatrix}
2a_{0} & a_{1} & \ldots & a_{n} \\
a_{0} & 2a_{1} & \ldots & a_{n} \\
 \vdots & \vdots & \vdots & \vdots \\
a_{0} & a_{1} & \ldots & 2a_{n}
\end{pmatrix}$$

整个矩阵的所有元素之和为

$$(n + 2)\left( 1 + a_{1} + a_{2} + \ldots + a_{n} \right) = (n + 2)\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} \right)$$

基于上述观察，由（\*）式我们便得到

$$F(n) > n + 1 - \frac{(2 + n)}{2}e^{- n}\left( 1 + \frac{n}{1!} + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} \right) > n + 1 - \frac{n + 2}{2} = \frac{n}{2},$$

七、解 方法1 不存在. 假设存在 $\mathbf{R}^{1}$ 中的可微函数 $f(x)$ 使得

$$f(f(x)) = 1 + x^{2} + x^{4} - x^{3} - x^{5}$$

考虑方程 $f(f(x)) = x$ ，即 $1 + x^{2} + x^{4} - x^{3} - x^{5} = x$ ，或 $(x - 1)(x^{4} + x^{2} + 1) = 0$ 。此方程有唯一实数根 $x = 1$ ，即 $f(f(x))$ 有唯一不动点 $x = 1$ 。

下面说明 x=1 也是 $f(x)$ 的不动点.

事实上，令 $f(1) = t$ ，则 $f(t) = f(f(1)) = 1$ ， $f(f(t)) = f(1) = t$ ，因此 t=1 如所需.

记 $g(x) = f(f(x))$ ，则一方面， $\lbrack g(x)\rbrack' = \lbrack f(f(x))\rbrack' \Rightarrow g'(1) = (f'(1))^{2} \geq 0$ ；

另一方面， $g'(x) = (1 + x^{2} + x^{4} - x^{3} - x^{5})' = 2x + 4x^{3} - 3x^{2} - 5x^{4}$ ，从而 $g'(1) = - 2$ 。矛盾。所以，不存在 $R^{1}$ 中的可微函数 $f(x)$ 使得 $f(f(x)) = 1 + x^{2} + x^{4} - x^{3} - x^{5}$ 。证毕。

方法 2 不存在.

首先，不存在 $x_{k} \rightarrow + \infty$ ，使 $f(x_{k})$ 有界，否则 $f(f(x_{k})) = 1 + x_{k}^{2} + x_{k}^{4} - x_{k}^{3} - x_{k}^{5}$ 有界，矛盾

$$\lim_{x \rightarrow + \infty}f(x) = \infty$$

$$\lim_{x \rightarrow + \infty}f(x) = + \infty$$

$$\lim_{x \rightarrow + \infty}f(x) = - \infty$$

若 $\lim_{x \rightarrow + \infty}f(x) = + \infty$ ，则 $\lim_{x \rightarrow + \infty}f(f(x)) = \lim_{y \rightarrow + \infty}f(y) = - \infty$ ，矛盾.

若 $\lim_{x \rightarrow + \infty}f(x) = - \infty$ ，则 $\lim_{x \rightarrow + \infty}f(f(x)) = \lim_{y \rightarrow - \infty}f(y) = + \infty$ ，矛盾.

因此，无论哪种情况都不可能.

八、证明 由于 $f(x)$ 在 $\lbrack 0, + \infty)$ 上一致连续，故对于任意给定的 $\varepsilon > 0$ ，存在一个 $\delta > 0$ 使得

$$|f(x_{1}) - f(x_{2})| < \frac{\varepsilon}{2},\text{只要}|x_{1} - x_{2}| < \delta(x_{1} \geq 0,x_{2} \geq 0)$$

取一个充分大的自然数 m，使得 $m > \delta^{- 1}$ ，并在 $\lbrack 0,1\rbrack$ 中取 m 个点：

$$x_{1} = 0 < x_{2} < \ldots < x_{m} = 1$$

其中 $x_{j} = \frac{j}{m}(j = 1,2,\cdots,m)$ 。这样，对于每一个 j， $\left| x_{j + 1} - x_{j} \right| = \frac{1}{m} < \delta$

又由于 $\lim_{n \rightarrow \infty}f(x + n) = 0$ ，故对于每一个 $x_{j}$ ，对前面给定的 $\varepsilon$ ，存在一个 $N_{j} > 0$ ，使得

$$\left| f(x_{j} + n) \right| < \frac{\varepsilon}{2},\text{只要}n > N_{j}.$$

令 $N = \max\{ N_{1},\cdots,N_{m}\}$ ，那么

$$\left| f(x_{j} + n) \right| < \frac{\varepsilon}{2},\text{只要}n > N.(j = 1,2,\ldots,m)$$

设 $x \in \lbrack 0,1\rbrack$ 是任意一点，这时总有一个 $x_{j}$ 使得 $x \in \lbrack x_{j},x_{j + 1}\rbrack$ . 由 $f(x)$ 在 $\lbrack 0, + \infty)$ 上一致连续性及 $|x - x_{j}| < \delta$ 可知，

$$\left| f\left( x_{j} + n \right) - f(x + n) \right| < \frac{\varepsilon}{2}(\forall n = 1,2,\ldots)$$

另一方面，我们已经知道

$$\left| f(x_{j} + n) \right| < \frac{\varepsilon}{2},\text{只要}n > N.$$

这样，由后面证得的两个式子就得到

$$|f(x + n)| < \varepsilon,\text{只要}n > N,x \in \lbrack 0,1\rbrack$$

注意到这里的 N 的选取与点 x 无关，这就证明了函数序列 $\{ f(x + n):n = 1,2,\cdots\}$ 在 $\lbrack 0,1\rbrack$ 上一致收敛于 0.

## 第二届预赛试题解答（2010）

## 一、解（1）将 $x_{n}$ 恒等变形

$$\begin{aligned}
x_{n} & = (1 - a)(1 + a) \cdot (1 + a^{2})\ldots(1 + a^{2^{n}})\frac{1}{1 - a} = (1 - a^{2}) \cdot (1 + a^{2})\ldots(1 + a^{2^{n}})\frac{1}{1 - a} \\
 & = (1 - a^{4})(1 + a^{4})\ldots(1 + a^{2^{n}})\frac{1}{1 - a} = \frac{1 - a^{2^{n + 1}}}{1 - a}
\end{aligned}$$

由 $|a| < 1$ ，可知 $\lim_{n \rightarrow \infty}a^{2^{n}} = 0$ ，从而 $\lim_{n \rightarrow \infty}x_{n} = \frac{1}{1 - a}$ .

$$\begin{aligned}
\lim_{x \rightarrow \infty}e^{- x}\left( 1 + \frac{1}{x} \right)^{x^{2}} & = \lim_{x \rightarrow \infty}\left\lbrack \left( 1 + \frac{1}{x} \right)^{x}e^{- 1} \right\rbrack^{x} = \exp\left( \lim_{x \rightarrow \infty}\left\lbrack \ln\left( 1 + \frac{1}{x} \right)^{x} - 1 \right\rbrack x \right) \\
 & = \exp\left( \lim_{x \rightarrow \infty}x\left\lbrack x\ln\left( 1 + \frac{1}{x} \right) - 1 \right\rbrack \right) = \exp\left( \lim_{x \rightarrow \infty}x\left\lbrack x\left( \frac{1}{x} - \frac{1}{2x^{2}} + o(\frac{1}{x^{2}}) \right) - 1 \right\rbrack \right) = e^{- \frac{1}{2}}.
\end{aligned}$$

（3）因为 s \> 0 时， $\lim_{x \rightarrow + \infty}e^{- sx}x^{n} = 0$ ，

所以

$$I_{n} = - \frac{1}{s}\int_{0}^{+ \infty}x^{n}{de}^{- sx} = - \frac{1}{s}\left\lbrack x^{n}e^{- sx}|_{0}^{+ \infty} - \int_{0}^{+ \infty}e^{- sx}dx^{n} \right\rbrack = \frac{n}{s}I_{n - 1}$$

由此得到

$$I_{n} = \frac{n}{s}I_{n - 1} = \frac{n}{s} \cdot \frac{n - 1}{s}I_{n - 2} = \ldots = \frac{n!}{s^{n}}I_{0} = \frac{n!}{s^{n + 1}}$$

（4）因为 $\frac{\partial r}{\partial x} = \frac{x}{r},\frac{\partial r}{\partial y} = \frac{y}{r}$

所以

$$\frac{\partial g}{\partial x} = - \frac{x}{r^{3}}f'\left( \frac{1}{r} \right),\frac{\partial^{2}g}{\partial x^{2}} = \frac{x^{2}}{r^{6}}f^{''}\left( \frac{1}{r} \right) + \frac{2x^{2} - y^{2}}{r^{5}}f'\left( \frac{1}{r} \right)$$

利用对称性，得

$$\frac{\partial^{2}g}{\partial x^{2}} + \frac{\partial^{2}g}{\partial y^{2}} = \frac{1}{r^{4}}f^{''}\left( \frac{1}{r} \right) + \frac{1}{r^{3}}f'\left( \frac{1}{r} \right)$$

（5）直线 $l_{1}$ 的对称式方程为 $l_{1}:\frac{x}{1} = \frac{y}{1} = \frac{z}{0}$ ，两直线的方向向量分别为

$$\mathbf{l}_{1} = (1,1,0),\mathbf{l}_{2} = (4, - 2, - 1)$$

两直线上的定点分别为 $P_{1}(0,0,0)$ 和 $P_{2}(2,1,3)$ ，记 $\mathbf{a} = \overrightarrow{P_{1}P_{2}} = (2,1,3)$ 。由于 $\mathbf{l}_{1} \times \mathbf{l}_{2} = ( - 1,1, - 6)$ ，则两直线的距离为

$$d = \frac{\left| \mathbf{a} \cdot \left( \mathbf{l}_{1} \times \mathbf{l}_{2} \right) \right|}{\left. \parallel\mathbf{l}_{1} \times \mathbf{l}_{2} \right.\parallel} = \frac{| - 2 + 1 - 18|}{\sqrt{1 + 1 + 36}} = \frac{19}{\sqrt{38}} = \sqrt{\frac{19}{2}}$$

二、证明 方法 1 由 $\lim_{x \rightarrow - \infty}f'(x) = \alpha > 0$ 知必有一个充分大的 $a > x_{0}$ ，使得 $f'(a) > 0$ 。由 $f''(x) > 0$ 知 $y = f(x)$ 是凹函数，

从而

$$f(x) > f(a) + f'(a)(x - a)\quad(x > a)$$

当 $x \rightarrow + \infty$ 时， $f( + \infty) + f'(a)(x - a) \rightarrow + \infty$ 。故存在 $b > a$ ，使得

$$f(b) > f(a) + f'(a)(b - a) > 0$$

同样，由 $\lim_{x \rightarrow - \infty}f'(x) = \beta < 0$ 知，必有 $c < x_{0}$ ，使得 $f'(c) < 0$ 。

由 $f''(x) > 0$ 知 $y = f(x)$ 是凹函数，从而

$$f(x) > f(c) + f'(c)(x - c)\quad(x < c)$$

当 $x \rightarrow - \infty$ 时， $f( - \infty) + f'(c)(x - c) \rightarrow + \infty$ ，故存在 $d < c$ ，使得

$$f(d) > f(c) + f'(c)(d - c) > 0$$

可在 $\lbrack x_{0},b\rbrack$ 和 $\lbrack d,x_{0}\rbrack$ 利用零点定律，即 $\exists x_{1} \in (x_{0},b)$ ， $x_{2} \in (d,x_{0})$ 使得 $f(x_{1}) = f(x_{2}) = 0$ 。即方程 $f(x) = 0$ 在 $( - \infty, + \infty)$ 内至少有两个实根。

也可用反证法. 假设方程 $f(x) = 0$ 在 $( - \infty, + \infty)$ 内有三个实根，不妨设为 $x_{1},x_{2},x_{3}$ ，且 $x_{1} < x_{2} < x_{3}$ ，对 $f(x)$ 在区间 $\lbrack x_{1},x_{2}\rbrack$ 和 $\lbrack x_{2},x_{3}\rbrack$ 上分别应用罗尔定理，则各至少存在一点 $\xi_{1}(x_{1} < \xi_{1} < x_{2})$ 和 $\xi_{2}(x_{2} < \xi_{2} < x_{3})$ ，使得 $f'(\xi_{1}) = f'(\xi_{2}) = 0$ ，再将 $f'(x)$ 在区间 $\lbrack\xi_{1},\xi_{2}\rbrack$ 上使用罗尔定理，则至少存在一点 $\eta(\xi_{1} < \eta < \xi_{2})$ ，使 $f''(\eta) = 0$ ，此与条件 $f''(x) > 0$ 矛盾，从而方程 $f(x) = 0$ 在 $( - \infty, + \infty)$ 不能多于两个根.

## 方法 2 先证明方程 $f(x) = 0$ 至少有两个实根.

由 $\lim_{x \rightarrow + \infty}f'(x) = \alpha > 0$ 知，必有一个充分大的 $a > x_{0}$ ，使得 $f'(a) > 0$ .

因 $f(x)$ 在 $( - \infty, + \infty)$ 上具有二阶导数，故 $f'(x)$ 及 $f''(x)$ 在 $( - \infty, + \infty)$ 均连续，由拉格朗日中值定理知，对于 x \> a 有

$$\begin{aligned}
f(x) - \lbrack f(a) + f'(a)(x - a)\rbrack & = f(x) - f(a) - f'(a)(x - a) \\
 & = f'(\xi)(x - a) - f'(a)(x - a) = \lbrack f'(\xi) - f'(a)\rbrack(x - a) \\
 & = f^{''}(\eta)(\xi - a)(x - a)
\end{aligned}$$

其中 $a < \xi < x$ ， $a < \eta < x$ ，注意到 $f''(\eta) > 0$ （因为 $f''(x) > 0$ ），则

$$f(x) > f(a) + f'(a)(x - a)\quad(x > a)$$

又因 $f'(a) > 0$ ，故存在 b\>a ，使得

$$f(b) > f(a) + f'(a)(b - a) > 0$$

又已知 $f(x_{0}) < 0$ ，由连续函数的中间值定理知，至少存在一点 $x_{1}(x_{0} < x_{1} < b)$ 使得 $f(x_{1}) = 0$ ，即方程 $f(x) = 0$ 在 $(x_{0}, + \infty)$ 上至少有一个根 $x_{1}$ .

同理可证方程 $f(x) = 0$ 在 $( - \infty,x_{0})$ 上至少有一个根 $x_{2}$

再证明方程 $f(x) = 0$ 在 $( - \infty, + \infty)$ 只有两个实根，（同方法 1）

## 三、解 因为 $\frac{dy}{dx} = \frac{\psi'(t)}{2 + 2t}$ ,

$$\frac{d^{2}y}{dx^{2}} = \frac{1}{2 + 2t} \cdot \frac{(2 + 2t)\psi^{''}(t) - 2\psi'(t)}{(2 + 2t)^{2}} = \frac{(1 + t)\psi^{''}(t) - \psi'(t)}{4(1 + t)^{3}}$$

由题设得 $\frac{d^{2}y}{dx^{2}} = \frac{3}{4(1 + t)}$ ，故 $\frac{(1 + t)\psi''(t) - \psi'(t)}{4(1 + t)^{3}} = \frac{3}{4(1 + t)}$ ，从而

$(1 + t)\psi''(t) - \psi'(t) = 3(1 + t)^{2}$ ，即 $\psi''(t) - \frac{1}{1 + t}\psi'(t) = 3(1 + t)$

设 $u = \psi'(t)$ ，则有 $u' - \frac{1}{1 + t}u = 3(1 + t)$ ，从而微分方程的通解为

$$u = e^{\int\frac{1}{1 + t}dt}\left\lbrack \int 3(1 + t)e^{- \int\frac{1}{1 + t}dt}dt + C_{1} \right\rbrack = (1 + t)\left\lbrack \int 3(1 + t)(1 + t)^{- 1}dt + C_{1} \right\rbrack = (1 + t)(3t + C_{1})$$

由曲线 $y = \psi(t)$ 与 $y = \int_{1}^{t^{2}}e^{- u^{2}}du + \frac{3}{2e}$ 在 $t = 1$ 处相切知 $\psi(1) = \frac{3}{2e}$ ， $\psi'(1) = \frac{2}{e}$ .所以 $u|_{t = 1} = \psi'(1) = \frac{2}{e}$ 知 $C_{1} = \frac{1}{e} - 3$

于是

$$\psi(t) = \int(1 + t)\left( 3t + C_{1} \right)dt = \int\left\lbrack 3t^{2} + \left( 3 + C_{1} \right)t + C_{1} \right\rbrack dt = t^{3} + \frac{3 + C_{1}}{2}t^{2} + C_{1}t + C_{2}$$

由 $\psi(1) = \frac{3}{2e}$ ，知 $C_{2} = 2$ ，所以

$$\psi(t) = t^{3} + \frac{1}{2e}t^{2} + \left( \frac{1}{e} - 3 \right)t + 2(t > - 1)$$

## 四、证明 （见8.1例17）

五、答案：（1） $I = \frac{4}{15}\pi abc\left\lbrack (1 - l^{2})a^{2} + (1 - m^{2})b^{2} + (1 - n^{2})c^{2} \right\rbrack$ ;
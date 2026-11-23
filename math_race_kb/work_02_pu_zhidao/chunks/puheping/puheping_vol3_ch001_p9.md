chars=11609 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 C 模拟试题（十套） | part=9/11
故 $\varphi(x)$ 在 $\left( 0,\frac{1}{2} \right\rbrack$ 上递减，在 $\left\lbrack \frac{1}{2},1 \right)$ 上递增，当 $x = \frac{1}{2}$ 时， $\varphi(x)$ 取到最小值， $\varphi(x)$ 的最小值为

$$\varphi\left( \frac{1}{2} \right) = \left( \frac{1}{2} \right)^{\frac{1}{2}}\left( 1 - \frac{1}{2} \right)^{1 - \frac{1}{2}} = \frac{1}{2}$$

根据连续函数的介值定理，对 $\frac{1}{2} \leq r < 1$ ，方程 $\varphi(x) = r$ 在区间 $\left( 0,\frac{1}{2} \right)$ 与 $\left\lbrack \frac{1}{2},1 \right)$ 上各有一个根，所以在 $(0,1)$ 内有且仅有两个根.

四、解 由条件 $\frac{\partial f}{\partial u} = \frac{\partial g}{\partial v}$ 两边对 $u$ 求偏导，得 $\frac{\partial^{2}f}{\partial u^{2}} = \frac{\partial^{2}g}{\partial u\partial v}$ ；由条件 $\frac{\partial f}{\partial v} = - \frac{\partial g}{\partial u}$ ，两边对 $v$ 求偏导，得 $\frac{\partial^{2}f}{\partial v^{2}} = - \frac{\partial^{2}g}{\partial u\partial v}$ 。故有

$$\frac{\partial^{2}f}{\partial u^{2}} + \frac{\partial^{2}f}{\partial v^{2}} = \frac{\partial^{2}g}{\partial u\partial v} - \frac{\partial^{2}g}{\partial u\partial v} = 0$$

同理可得

$$\frac{\partial^{2}g}{\partial u^{2}} + \frac{\partial^{2}g}{\partial v^{2}} = 0,\frac{\partial w}{\partial u} = \frac{\partial w}{\partial x} \cdot \frac{\partial x}{\partial u} + \frac{\partial w}{\partial y} \cdot \frac{\partial y}{\partial u}$$

故

$$\begin{matrix}
\frac{\partial^{2}w}{\partial u^{2}} = \left( \frac{\partial^{2}w}{\partial x^{2}} \cdot \frac{\partial x}{\partial u} + \frac{\partial^{2}w}{\partial x\partial y} \cdot \frac{\partial y}{\partial u} \right)\frac{\partial x}{\partial u} + \frac{\partial w}{\partial x} \cdot \frac{\partial^{2}x}{\partial u^{2}} + \left( \frac{\partial^{2}w}{\partial x\partial y} \cdot \frac{\partial x}{\partial u} + \frac{\partial^{2}w}{\partial y^{2}} \cdot \frac{\partial y}{\partial u} \right)\frac{\partial y}{\partial u} + \frac{\partial w}{\partial y} \cdot \frac{\partial^{2}y}{\partial u^{2}} \\
 = \frac{\partial^{2}w}{\partial x^{2}}\left( \frac{\partial x}{\partial u} \right)^{2} + 2\frac{\partial^{2}w}{\partial x\partial y} \cdot \frac{\partial x}{\partial u} \cdot \frac{\partial y}{\partial u} + \frac{\partial^{2}w}{\partial y^{2}}\left( \frac{\partial y}{\partial u} \right)^{2} + \frac{\partial w}{\partial x} \cdot \frac{\partial^{2}x}{\partial u^{2}} + \frac{\partial w}{\partial y} \cdot \frac{\partial^{2}y}{\partial u^{2}}
\end{matrix}$$

同理

$$\frac{\partial^{2}w}{\partial v^{2}} = \frac{\partial^{2}w}{\partial x^{2}}\left( \frac{\partial x}{\partial v} \right)^{2} + 2\frac{\partial^{2}w}{\partial x\partial y} \cdot \frac{\partial x}{\partial v} \cdot \frac{\partial y}{\partial v} + \frac{\partial^{2}w}{\partial y^{2}}\left( \frac{\partial y}{\partial v} \right)^{2} + \frac{\partial w}{\partial x} \cdot \frac{\partial^{2}x}{\partial v^{2}} + \frac{\partial w}{\partial y} \cdot \frac{\partial^{2}y}{\partial v^{2}}$$

由条件 $\frac{\partial x}{\partial u} = \frac{\partial y}{\partial v},\frac{\partial x}{\partial v} = - \frac{\partial y}{\partial u},\frac{\partial^{2}w}{\partial x^{2}} + \frac{\partial^{2}w}{\partial y^{2}} = 0$ 及已证结论： $\frac{\partial^{2}x}{\partial u^{2}} + \frac{\partial^{2}x}{\partial v^{2}} = 0,\frac{\partial^{2}y}{\partial u^{2}} + \frac{\partial^{2}y}{\partial v^{2}} = 0,$ 可得到 $\frac{\partial^{2}w}{\partial u^{2}} + \frac{\partial^{2}w}{\partial v^{2}} = 0.$

五、解 矩形的角点 $A(a,b)$ , $B(a + h,b)$ , $C(a + h,b + h)$ , $D(a,b + h)$ 对应于 uOv 面上的点 $A'\left( \frac{b^{2}}{a},\sqrt{ab} \right)$ , $B'\left( \frac{b^{2}}{a + h},\sqrt{(a + h)b} \right)$ , $C'\left( \frac{(b + h)^{2}}{a + h},\sqrt{(a + h)(b + h)} \right)$ , $D'\left( \frac{(b + h)^{2}}{a},\sqrt{a(b + h)} \right)$ . 矩形的四条边 y=b, x=a+h, y=b+h, x=a 对应于 uOv 面上的四条曲线，即 $A'B'$ : $u = \frac{b^{3}}{v^{2}}$ , $B'C'$ : $u = \frac{v^{4}}{(a + h)^{3}}$ ; $C'D'$ : $u = \frac{(b + h)^{3}}{v^{2}}$ ; $D'A'$ : $u = \frac{v^{4}}{a^{3}}$ . 这四条曲线围成的区域即为 $S'$ .

于是 $S'$ 的面积为

则

由于

$$\begin{aligned}
S' & = \iint_{S'}^{}dudv = \iint_{S}^{}\left| \frac{\partial(u,v)}{\partial(x,y)} \right|dxdy = \iint_{S}^{}\frac{3}{2}\left( \frac{y}{x} \right)^{\frac{3}{2}}dxdy \\
 & = \frac{3}{2}\int_{a}^{a + h}x^{- \frac{3}{2}}dx\int_{b}^{b + h}y^{\frac{3}{2}}dy = \frac{6}{5}\left( \frac{1}{\sqrt{a}} - \frac{1}{\sqrt{a + h}} \right)\left( \sqrt{(b + h)^{5}} - \sqrt{b^{5}} \right) \\
 & \quad\frac{S'}{S} = \frac{6}{5h^{2}}\left( \frac{1}{\sqrt{a}} - \frac{1}{\sqrt{a + h}} \right)\left( \sqrt{(b + h)^{5}} - \sqrt{b^{5}} \right) \\
 & \quad\lim_{h \rightarrow 0}\frac{1}{h}\left( \frac{1}{\sqrt{a}} - \frac{1}{\sqrt{a + h}} \right) = \lim_{h \rightarrow 0}\frac{1}{2}(a + h)^{- \frac{3}{2}} = \frac{1}{2}a^{- \frac{3}{2}} \\
 & \quad\lim_{h \rightarrow 0}\frac{1}{h}\left( \sqrt{(b + h)^{5}} - \sqrt{b^{5}} \right) = \lim_{h \rightarrow 0}\frac{5}{2}\sqrt{(b + h)^{3}} = \frac{5}{2}b^{\frac{3}{2}} \\
 & \quad\lim_{h \rightarrow 0}\frac{S'}{S} = \frac{6}{5} \cdot \frac{1}{2}a^{- \frac{3}{2}} \cdot \frac{5}{2}b^{\frac{3}{2}} = \frac{3}{2}\left( \frac{b}{a} \right)^{\frac{3}{2}}
\end{aligned}$$

所以

六、解 采用极坐标 $x = \rho\cos\varphi,y = \rho\sin\varphi$ ，则

$$I = \int_{0}^{1}\rho d\rho\int_{0}^{2\pi}\left( \rho\cos\varphi \cdot \frac{\partial f}{\partial x} + \rho\sin\varphi \cdot \frac{\partial f}{\partial y} \right)d\varphi = \int_{0}^{1}\rho d\rho\int_{x^{2} + y^{2} = \rho^{2}}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right)$$

记 $L_{\rho}$ : $x = \rho\cos\varphi,y = \rho\sin\varphi$ （逆时针方向）是半径为 $\rho(0 \leq \rho \leq 1)$ 的圆，则

$$\rho\cos\varphi d\varphi = dy,\rho\sin\varphi d\varphi = - dx$$

$$I = \int_{0}^{1}\rho d\rho\int_{L_{\rho}}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right)$$

对曲线积分利用格林公式有

$$\begin{aligned}
 & \int_{L_{\rho}}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right) = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)dxdy = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}|y + \sqrt{3}x|dxdy \\
 & = = = \int_{- \frac{\pi}{3}}^{\frac{2\pi}{3}}d\theta\int_{0}^{\rho}(r\sin\theta + \sqrt{3}r\cos\theta)rdr - \int_{\frac{2\pi}{3}}^{\frac{5\pi}{3}}d\theta\int_{0}^{\rho}(r\sin\theta + \sqrt{3}r\cos\theta)rdr \\
 & = \frac{8}{3}\rho^{3}
\end{aligned}$$

所以

$$I = \int_{0}^{1}\frac{8}{3}\rho^{4}d\rho = \frac{8}{15}$$

七、解 （1）因为 $A^{T} = (\alpha\beta^{T} + \beta\alpha^{T})^{T} = \beta\alpha^{T} + \alpha\beta^{T} = A$ . A 为实对称矩阵，所以一定能相似对角化.

（2）因为 $\alpha,\beta$ 是单位正交列向量组，所以 $\left\{ \begin{aligned}
\mathbf{\alpha}^{T}\mathbf{\beta} & = 0,\mathbf{\beta}^{T}\mathbf{\alpha} = 0 \\
\mathbf{\alpha}^{T}\mathbf{\alpha} & = 1,\mathbf{\beta}^{T}\mathbf{\beta} = 1
\end{aligned} \right.\$ ，由此可得到

$$\left\{ \begin{matrix}
A\mathbf{\alpha} = (\mathbf{\alpha}\mathbf{\beta}^{T} + \mathbf{\beta}\mathbf{\alpha}^{T})\mathbf{\alpha} = \mathbf{\beta} \\
A\mathbf{\beta} = (\mathbf{\alpha}\mathbf{\beta}^{T} + \mathbf{\beta}\mathbf{\alpha}^{T})\mathbf{\beta} = \mathbf{\alpha}
\end{matrix} \Rightarrow \left\{ \begin{matrix}
A(\mathbf{\alpha} + \mathbf{\beta}) = 1 \cdot (\mathbf{\alpha} + \mathbf{\beta}) \\
A(\mathbf{\alpha} - \mathbf{\beta}) = - 1 \cdot (\mathbf{\alpha} - \mathbf{\beta})
\end{matrix} \right.\  \right.\ $$

又 $\alpha$ 与 $\beta$ 正交 $\Rightarrow \alpha$ 与 $\beta$ 线性无关 $\Rightarrow (\alpha + \beta) \neq 0,(\alpha - \beta) \neq 0 \Rightarrow 1, - 1$ 是 A 的两个特征值. 所以， $\alpha + \beta,\alpha - \beta$ 分别为对应的特征向量，且相互正交.

又 $r(A) \leq r(\alpha\beta^{T}) + r(\beta\alpha^{T}) \leq r(\alpha) + r(\beta) = 2 \Rightarrow AX = 0$ 必有非零解. 设 $\gamma$ 是方程组 $AX = 0$ 的一个非零解，即有 $A\gamma = 0 \cdot \gamma \Rightarrow 0$ 是 $A$ 的一个特征值， $\gamma$ 是对应的特征向量.

由 A 为实对称阵知 $\alpha + \beta,\alpha - \beta,\gamma$ 为正交向量组，故可取 $\gamma = (\alpha + \beta) \times (\alpha - \beta)$ ，将 $\alpha + \beta,\alpha - \beta,\gamma$ 单位化： $\gamma_{1} = \frac{1}{\sqrt{2}}(\alpha + \beta),\gamma_{2} = \frac{1}{\sqrt{2}}(\alpha - \beta),\gamma_{3} = \frac{1}{2}\gamma.$

记 $\mathbf{C} = (\mathbf{\gamma}_{1},\mathbf{\gamma}_{2},\mathbf{\gamma}_{3})$ ，则 $C^{T}AC =$ diag(1,-1,0).

## 试题九 解答

## 一、解 1. 当 $x \neq n(n \in \mathbf{N})$ 时，显然是可导的；

为研究在点 $x = n(n \in N)$ 的可导性，令 $0 < \delta < 1$ ，则有

$$f(x) = \left\{ \begin{matrix}
(n - 1)\sin\pi x, & x \in (n - \delta,n) \\
n\sin\pi x, & x \in \lbrack n,n + \delta)
\end{matrix} \right.\ $$

在各分段区间内(除 $x = n$ 外)直接求导，得

$$f'(x) = \left\{ \begin{matrix}
(n - 1)\pi\cos\pi x, & x \in (n - \delta,n) \\
n\pi\cos\pi x, & x \in (n,n + \delta)
\end{matrix} \right.\ $$

因 $f(x)$ 在 $( - \infty, + \infty)$ 连续，可知

$$\begin{matrix}
f_{-}'(n) = \lim_{x \rightarrow n^{-}}(n - 1)\pi\cos\pi x = ( - 1)^{n}(n - 1)\pi \\
f_{+}'(n) = \lim_{x \rightarrow n^{+}}n\pi\cos\pi x = ( - 1)^{n}n\pi
\end{matrix}$$

由此可见 $f_{-}'(n) \neq f_{+}'(n)$ ，故 $f(x)$ 在点 $x = n\quad(n \in \mathbb{N})$ 处不可导.

2.  设 $u = bx + a(1 - x)$ ，则定积分变成 $I(t) = \frac{1}{b - a}\int_{a}^{b}u^{t}\, du = \frac{b^{t + 1} - a^{t + 1}}{(1 + t)(b - a)}$ .

则 $\lim_{t \rightarrow 0}I(t)^{1/t} = e^{\lim_{t \rightarrow 0}\frac{1}{t}\ln I(t)}$ ，而

$$\begin{aligned}
\lim_{t \rightarrow 0}\frac{1}{t}\ln I(t) & = \lim_{t \rightarrow 0}\frac{1}{t}\ln\left( \frac{b^{t + 1} - a^{t + 1}}{(1 + t)(b - a)} \right) = \lim_{t \rightarrow 0}\frac{1}{t}\ln\left( \frac{b^{t + 1} - a^{t + 1}}{(1 + t)(b - a)} - 1 + 1 \right) \\
 & = \lim_{t \rightarrow 0}\frac{1}{t}\left( \frac{b^{t + 1} - a^{t + 1}}{(1 + t)(b - a)} - 1 \right) = \lim_{t \rightarrow 0}\frac{b^{t + 1} - a^{t + 1} - (1 + t)(b - a)}{t(b - a)} \\
 & = \lim_{t \rightarrow 0}\frac{b^{t + 1}\ln b - a^{t + 1}\ln a - (b - a)}{b - a} = \frac{b\ln b - a\ln a}{b - a} - 1
\end{aligned}$$

所以 $\lim_{t \rightarrow 0}I(t)^{1/t} = e^{- 1}\left( \frac{b^{b}}{a^{a}} \right)^{1/(b - a)}.$

$$3.y = f(x) = \lim_{a \rightarrow + \infty}\frac{x}{1 + x^{2} - e^{ax}} = \left\{ \begin{matrix}
\frac{x}{1 + x^{2}}, & x < 0 \\
0, & x \geq 0
\end{matrix}. \right.\ $$

曲线与直线 $y = \frac{1}{2}x$ 及 x=1 的交点为 $A\left( - 1, - \frac{1}{2} \right),B\left( 1,\frac{1}{2} \right)$ （如附图 3.6 所示）．所求面积为

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId63.jpg){width="5.180555555555555in" height="3.375in"}

$$S = \int_{- 1}^{0}\left( \frac{1}{2}x - \frac{x}{1 + x^{2}} \right)dx + \frac{1}{4} = \left. \ \left( \frac{1}{4}x^{2} - \frac{1}{2}\ln|1 + x^{2}| \right) \right|_{- 1}^{0} + \frac{1}{4} = \frac{1}{2}\ln 2$$

附图 3.6

4.  令 $u = xt$ ，则 $g(x) = \frac{1}{x}\int_{0}^{x}\tan^{6}u\, du$

$$g'(x) = - \frac{1}{x^{2}}\int_{0}^{x}\tan^{6}udu + \frac{1}{x}\tan^{6}x,\quad f'(x) = \sin(1 - \cos x)^{2} \cdot \sin x,$$

由洛必达法则有

$$\begin{aligned}
\lim_{x \rightarrow 0}\frac{f(x)}{g(x)} & = \lim_{x \rightarrow 0}\frac{\sin(1 - \cos x)^{2} \cdot \sin x}{- \frac{1}{x^{2}}\int_{0}^{x}\tan^{6}udu + \frac{1}{x}\tan^{6}x} = \lim_{x \rightarrow 0}\frac{x^{2}\sin(1 - \cos x)^{2} \cdot \sin x}{- \int_{0}^{x}\tan^{6}udu + x\tan^{6}x} \\
 & = \lim_{x \rightarrow 0}\frac{\frac{1}{4}x^{7}}{- \int_{0}^{x}\tan^{6}udu + x\tan^{6}x} = \lim_{x \rightarrow 0}\frac{7x^{6}}{24x\tan^{5}x\sec^{2}x} = \frac{7}{24}
\end{aligned}$$

所以当 $x \rightarrow 0$ 时， $f(x)$ 是 $g(x)$ 的同阶无穷小.

5.  由题意知齐次方程组 Ax = 0 有通解 $k_{1}( - 2,1,0)^{T} + k_{2}(2,0,1)^{T}$ ，记 $\mathbf{\xi}_{1} = ( - 2,1,0)^{T}$ ， $\mathbf{\xi}_{2} = (2,0,1)^{T}$ ，则 $\xi_{1},\xi_{2}$ 是矩阵 A 对应于特征值 $\lambda_{1} = 0$ 的两个线性无关的特征向量.

又 Ax=b 有解 $\mathbf{\eta} = (1,2, - 2)^{T}$ ，即 $A\begin{pmatrix}
1 \\
2 \\
 - 2
\end{pmatrix} = \begin{pmatrix}
9 \\
18 \\
 - 18
\end{pmatrix} = 9\begin{pmatrix}
1 \\
2 \\
 - 2
\end{pmatrix}$ .

所以 $\mathbf{\eta} = (1,2, - 2)^{T}$ 是 A 的对应于 $\lambda_{2} = 9$ 的特征向量，

从而可逆矩阵 $\mathbf{P} = (\mathbf{\xi}_{1},\mathbf{\xi}_{2},\mathbf{\eta})$ 使得 $P^{- 1}AP = \Lambda,$ 即 $A = P\Lambda P^{- 1}$ ，其中
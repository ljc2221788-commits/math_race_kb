chars=11654 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 C 模拟试题（十套） | part=3/11
$$\int_{\frac{1}{e}}^{1}|f(x)|dx = \int_{\frac{1}{e}}^{1}x^{2}(1 + \ln x)dx = \frac{1}{3}x^{3}\left( \frac{2}{3} + \ln x \right)|_{\frac{1}{e}}^{1} = \frac{2}{9} + \frac{1}{9e^{3}}$$

所以， $\int_{c}^{d}|f(x)|dy = \int_{- \frac{1}{2}e^{- 3}}^{0}|f(x)|dx + \int_{0}^{\frac{1}{e}}|f(x)|dx + \int_{\frac{1}{e}}^{1}|f(x)|dx = \frac{1}{24e^{9}} + \frac{2}{9e^{3}} + \frac{2}{9}$

四、证明 由泰勒公式可知

$$\begin{matrix}
f(1) = f(0) + f'(0) + \frac{f^{''}(0)}{2!} + \frac{f^{'''}(\xi_{1})}{3!} \\
f( - 1) = f(0) - f'(0) + \frac{f^{''}(0)}{2!} - \frac{f^{'''}(\xi_{2})}{3!}
\end{matrix}$$

其中 $\xi_{1} \in (0,1),\xi_{2} \in ( - 1,0)$ . 于是有

$$f(1) - f( - 1) = 2f'(0) + \frac{1}{6}\left\lbrack f^{'''}\left( \xi_{1} \right) + f^{'''}\left( \xi_{2} \right) \right\rbrack$$

由导数的达布定理知道存在 $\xi \in (\xi_{1},\xi_{2})$ 使得 $f'''(\xi) = \frac{1}{2}(f'''(\xi_{1}) + f'''(\xi_{2}))$ ，因此

$$\frac{f^{'''}(\xi)}{6} = \frac{f(1) - f( - 1)}{2} - f'(0)$$

五、解 取 O 点位坐标原点，从 O 指向对岸 A 的方向为 x 轴正向，以河岸的顺水方向为 y 轴正向，如附图 3.2 所示建立坐标系。与第 7.2 节例 6 完全相同，得渡船的轨迹曲线方程为

$$y = \frac{h}{2}\left\lbrack \left( \frac{x}{h} \right)^{1 - \frac{a}{b}} - \left( \frac{x}{h} \right)^{1 + \frac{a}{b}} \right\rbrack,\quad 0 \leq x \leq h.$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId33.jpg){width="3.7916666666666665in" height="3.4444444444444446in"}

六、解 $S$ 关于平面 $x = x_{0}$ 对称，由对称性得

附图 3.2

$$I_{1} = \iint_{S}^{}\frac{x}{x - x_{0}}dydz = \iint_{S}^{}\left( 1 + \frac{x_{0}}{x - x_{0}} \right)dydz = \iint_{S}^{}\frac{x_{0}dydz}{x - x_{0}}$$

把坐标平移，记 $\sum$ 为椭球面 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1$ ，方向向外，记 $\sum_{1}^{}$ 为 $\sum$ 在第一卦限部分，则

$$I_{1} = x_{0}\iint_{\Sigma}^{}\frac{dydz}{x} = 8x_{0}\iint_{\Sigma_{1}}^{}\frac{dydz}{x} = \frac{8x_{0}}{a}\iint_{D}^{}\frac{dydz}{\sqrt{1 - \frac{y^{2}}{b^{2}} - \frac{z^{2}}{c^{2}}}}$$

$= \frac{8x_{0}}{a}\int_{0}^{\pi/2}d\varphi\int_{0}^{1}\frac{bc\rho d\rho}{\sqrt{1 - \rho^{2}}} = \frac{4x_{0}bc\pi}{a},$ （其中 $D$ 为 $\sum_{1}^{}$ 在 $yOz$ 面的投影）

同理

$$I_{2} = \iint_{\Sigma}^{}\frac{y_{0}dzdx}{y} = \frac{4y_{0}ca\pi}{b},\quad I_{3} = \iint_{\Sigma}^{}\frac{z_{0}dxdy}{z} = \frac{4z_{0}ab\pi}{c}$$

所以

$$I = I_{1} + I_{2} + I_{3} = \frac{4\pi}{abc}(x_{0}a^{2}b^{2} + y_{0}b^{2}c^{2} + z_{0}c^{2}a^{2})$$

七、证明 由已知条件得

$$\int_{0}^{1}\varphi(u)du = \int_{1}^{2}\varphi(u)du = \ldots = \int_{n - 1}^{n}\varphi(u)du = 0$$

令 $F(x) = \int_{0}^{x}\varphi(t)dt$ ，则 $F(x)$ 是周期为 1 的函数，且 $F'(nx) = \varphi(nx),F(0) = F(n) = 0$ 。因此

$$\begin{aligned}
a_{n} & = \int_{0}^{1}f(x)F'(nx)dx = \frac{1}{n}\int_{0}^{1}f(x)dF(nx) = \frac{1}{n}f(x)F(nx)|_{0}^{1} - \frac{1}{n}\int_{0}^{1}f'(x)F(nx)dx \\
 & = \frac{1}{n}f(1)F(n) - \frac{1}{n}f(0)F(0) - \frac{1}{n}\int_{0}^{1}f'(x)F(nx)dx = - \frac{1}{n}\int_{0}^{1}f'(x)F(nx)dx
\end{aligned}$$

因为 $F(x)$ 是连续的周期函数，所以 $F(x)$ 有界，即 $\exists M_{1} > 0$ ，使 $\forall x \in ( - \infty, + \infty)$ ，有 $|F(x)| \leq M_{1}$ ， $|F(nx)| \leq M_{1}$ ；又 $f'(x)$ 在\[0,1\]连续，则 $\exists M_{2} > 0$ ，使 $\forall x \in \lbrack 0,1\rbrack$ ，有 $|f'(x)| \leq M_{2}$ 。故

$$\mid a_{n} \mid \leq \frac{1}{n}\int_{0}^{1} \mid f'(x)F(nx) \mid dx \leq \frac{1}{n}M_{1}M_{2},a_{n}^{2} \leq \frac{1}{n^{2}}M_{1}^{2}M_{2}^{2}$$

由于 $\sum_{n = 1}^{\infty}\frac{1}{n^{2}}$ 收敛，由正项级数比较法知 $\sum_{n = 1}^{\infty}a_{n}^{2}$ 收敛.

八、证明 只需证明线性方程组 $A^{n}X = 0$ 与 $A^{n + 1}X = 0$ 同解.

显然方程组 $A^{n}X = 0$ 的解都是 $A^{n + 1}X = 0$ 的解；下证 $A^{n + 1}X = 0$ 的解也是 $A^{n}X = 0$ 的解.

运用反证法，设 $\alpha \neq 0$ 是 $A^{n + 1}X = 0$ 的解向量，但不是 $A^{n}X = 0$ 的解，则 $A^{n}\alpha \neq 0$ ，下证 $\alpha,A\alpha,\cdots,A^{n}\alpha$ 线性无关.

作线性组合

$$k_{0}\mathbf{\alpha} + k_{1}\mathbf{A\alpha} + \ldots k_{n}\mathbf{A}^{n}\mathbf{\alpha} = 0$$

用 $A^{n}$ 左乘（\*）式两边可得 $k_{0}A^{n}\alpha = 0$ ，因为 $A^{n}\alpha \neq 0$ ，故 $k_{0} = 0$ 。

将 $k_{0} = 0$ 代入（\*）式，继续用 $A^{n - 1}$ 左乘等式两边，同理可得 $k_{1} = 0$ 。以此类推可知 $k_{0} = k_{1} = \ldots = k_{n} = 0$ 。所以 $\alpha,A\alpha,\cdots,A^{n}\alpha$ 线性无关。

由此我们得到有 $n + 1$ 个 $n$ 维向量线性无关，矛盾. 所以方程组 $A^{n + 1}X = 0$ 的解也都是 $A^{n}X = 0$ 的解，从而 $A^{n}X = 0$ 与 $A^{n + 1}X = 0$ 同解，所以 $r(A^{n}) = r(A^{n + 1})$

## 试题二 解答

一、解 1. 因为 $F'(x) = G^{2}(x)$ ，则有 $f'(x) + \frac{f'(x)}{f^{2}(x)} = f^{2}(x) + \frac{1}{f^{2}(x)} + 2$ ，即

$$f'(x)\left\lbrack f^{2}(x) + 1 \right\rbrack = \left\lbrack f^{2}(x) + 1 \right\rbrack^{2} \Rightarrow \frac{f'(x)}{1 + f^{2}(x)} = 1$$

积分得 $\arctan f(x) = x + C$ ，由 $f\left( \frac{\pi}{4} \right) = 1 \Rightarrow C = 0,f(x) = \tan x$ .

2.  当 $0 < x < \frac{\pi}{2}$ 时，容易证明 $\frac{2}{\pi}x < \sin x$ ，则有 $\frac{4x}{\pi} < 1 + \sin x < 2$

而 $\left\lbrack \int_{0}^{\pi/2}\left( \frac{4x}{\pi} \right)^{n}dt \right\rbrack^{\frac{1}{n}} = 2\sqrt[n]{\frac{\pi}{2(n + 1)}},\left\lbrack \int_{0}^{\pi/2}2^{n}dt \right\rbrack^{\frac{1}{n}} = 2\sqrt[n]{\frac{\pi}{2}},$ 所以

$$2\sqrt[n]{\frac{\pi}{2(n + 1)}} \leq x_{n} \leq 2\sqrt[n]{\frac{\pi}{2}}$$

由夹逼原理可得 $\lim_{n \rightarrow \infty}x_{n} = 2$ .

3.  圆的参数方程为 $\left\{ \begin{aligned}
    x & = R + r\cos t \\
    y & = r\sin t
    \end{aligned} \right.\$ ， $dS = 2\pi x\, dl = 2\pi(R + r\cos t)r\, dt$ ，表面积

$$S = \int_{0}^{2\pi}2\pi(R + r\cos t)rdt = 4\pi^{2}Rr$$

4.  由 $S(x)$ 的形式可知, 这里对 $f(x)$ 作的是奇延拓, 先将 $f(x)$ 延拓为 $\lbrack - 1,1)$ 上的奇函数, 再将 $f(x)$ 延拓为以 2 为周期的函数. 由狄利克雷收敛定理, 知

$$S\left( \frac{3}{2} \right) = S\left( 2 - \frac{1}{2} \right) = S\left( - \frac{1}{2} \right) = f\left( - \frac{1}{2} \right) = - f\left( \frac{1}{2} \right)$$

而由 $\lim_{x \rightarrow \frac{1}{2}}\frac{f(x)}{\cos\pi x} = - 1$ 知 $f\left( \frac{1}{2} \right) = 0$ ，从而有 $S\left( \frac{3}{2} \right) = - f\left( \frac{1}{2} \right) = 0$

5.  作矩阵 $P = (x,Ax,A^{2}x)$ ，因为向量组 $x,Ax,A^{2}x$ 线性无关，所以 $P$ 可逆。且有

$$\mathbf{AP} = (\mathbf{Ax},\mathbf{A}^{2}\mathbf{x},\mathbf{A}^{3}\mathbf{x}) = (\mathbf{Ax},\mathbf{A}^{2}\mathbf{x},3\mathbf{Ax} - 2\mathbf{A}^{2}\mathbf{x}) = (\mathbf{x},\mathbf{Ax},\mathbf{A}^{2}\mathbf{x})\begin{pmatrix}
0 & 0 & 0 \\
1 & 0 & 3 \\
0 & 1 & - 2
\end{pmatrix} = \mathbf{PB}$$

其中 $B = \begin{pmatrix}
0 & 0 & 0 \\
1 & 0 & 3 \\
0 & 1 & - 2
\end{pmatrix}$ . 则 $A = PBP^{- 1}$ ，即 A 与 B 相似，从而有相同的特征值. 易求得

$$|\lambda I - B| = \left| \begin{matrix}
\lambda & 0 & 0 \\
 - 1 & \lambda & - 3 \\
0 & - 1 & \lambda + 2
\end{matrix} \right| = \lambda(\lambda - 1)(\lambda + 3)$$

所以 A 的特征值为 0,1,-3.

二、解 由 $\ln^{p}x(x \geq 1)$ 单调递增，可得

$$\int_{1}^{n}\ln^{p}xdx = \sum_{k = 2}^{n}{\int_{k - 1}^{k}\ln^{p}}xdx \leq \sum_{k = 1}^{n}\ln^{p}k \leq \sum_{k = 1}^{n}{\int_{k}^{k + 1}\ln^{p}}xdx = \int_{1}^{n + 1}\ln^{p}xdx$$

所以

$$\frac{1}{n\ln^{p}n}\int_{1}^{n}\ln^{p}xdx \leq x_{n} \leq \frac{1}{n\ln^{p}n}\int_{1}^{n + 1}\ln^{p}xdx$$

转化为函数极限，再由洛必达法则得

$$\lim_{n \rightarrow \infty}\frac{1}{n\ln^{p}n}\int_{1}^{n}\ln^{p}xdx = \lim_{x \rightarrow \infty}\frac{1}{x\ln^{p}x}\int_{1}^{x}\ln^{p}tdt = \lim_{x \rightarrow \infty}\frac{\ln^{p}x}{\ln^{p}x + p\ln^{p - 1}x} = 1$$

同理 $\lim_{n \rightarrow \infty}\frac{1}{n\ln^{p}n}\int_{1}^{n + 1}\ln^{p}xdx = 1$ ，于是 $\lim_{n \rightarrow \infty}x_{n} = 1.$

## 三、解（1）用 $- x$ 代替

\$\$ f \^ {\\prime} (x) + x f \^ {\\prime} (- x) = x\\tag{①} \$\$

中的 $x$ 得

$$f'( - x) - xf'(x) = - x,$$

①-②·x得

$$(1 + x^{2})f'(x) = x(x + 1),\text{即}f'(x) = \frac{x(x + 1)}{1 + x^{2}}( - \infty < x < + \infty)$$

由③知方程 $f'(x) = 0$ 的根为 x=-1，0，据此列附表 3.1 如下：

附表 3.1

---------- ---------- ---------- ---------- ---------- ----------
  x          (-∞,-1)    -1         (-1,0)     0          (0,+∞)

f\'(x)     \+         0          \-         0          \+

f(x)       ↗          极大值     ↘          极小值     ↗
  ---------- ---------- ---------- ---------- ---------- ----------

由表可知， $f(x)$ 只有一个极大点x=-1和一个极小值点x=0，因此 $x_{0} = 0,x_{1} = - 1$

（2）由方程 $e^{xy} = \frac{y}{1 + x^{2}}$ 知x=0时，y=1，

$$\begin{aligned}
\varphi(t) & = \frac{d}{dx}f(x + ty)|_{x = x_{0} = 0} = \frac{d}{dx}f(x + ty)|_{\begin{matrix}
x = 0 \\
y = 1
\end{matrix}} \\
 & = f'(x)\left( 1 + t\frac{dy}{dx}|_{\begin{matrix}
x = 0 \\
y = 1
\end{matrix}} \right) = \left\lbrack f'(x + ty)\left( 1 + t\frac{dy}{dx} \right) \right\rbrack|_{\begin{matrix}
x = 0 \\
y = 1
\end{matrix}}
\end{aligned}$$

下面计算 $\frac{dy}{dx}|_{\begin{matrix}
x = 0 \\
y = 1
\end{matrix}}$ 。

方程 $e^{xy} = \frac{y}{1 + x^{2}}$ 的两边对 $x$ 求导得 $e^{xy}\left( y + x\frac{dy}{dx} \right) = \frac{\frac{dy}{dx}(1 + x^{2}) - 2xy}{(1 + x^{2})^{2}}$

将 $x = 0,y = 1$ 代入上式得

$$\left. \ \frac{dy}{dx} \right|_{\begin{matrix}
x = 0 \\
y = 1
\end{matrix}} = 1$$

将⑤代入④得

$$\varphi(t) = f'(t)(1 + t) = \frac{t(1 + t)^{2}}{1 + t^{2}} = t + 2 - \frac{2}{1 + t^{2}}( - \infty < t < + \infty)$$

由于

$$\varphi'(t) = 1 + \frac{4t}{(1 + t^{2})^{2}},\quad\varphi^{''}(t) = - \frac{12\left( t^{2} - \frac{1}{3} \right)}{(1 + t^{2})^{3}}\left\{ \begin{matrix}
 < 0, & - 1 < t < - \frac{1}{\sqrt{3}} \\
 = 0, & t = - \frac{1}{\sqrt{3}} \\
 > 0, & - \frac{1}{\sqrt{3}} < t < 0
\end{matrix} \right.\ 。$$

所以 $\varphi'(t)$ 在 $( - 1,0)$ 内有最小值 $\varphi'\left( - \frac{1}{\sqrt{3}} \right) = 1 - \frac{3\sqrt{3}}{4} < 0$ ，且在 $\left( - 1, - \frac{1}{\sqrt{3}} \right)$ 内 $\varphi'(x)$ 单调减少， $\varphi'( - 1) = 0$ ；在 $\left( - \frac{1}{\sqrt{3}},0 \right)$ 上 $\varphi'(x)$ 单调增加，且 $\varphi'(0) = 1$ 。由此可知 $\varphi'(t)$ 在 $( - 1,0)$ 内有且只有一个零点 $t = t_{0}$ 。即 $\varphi(t)$ 在 $( - 1,0)$ 内有且只有一个最小值点 $t_{0}$ ，而无最大值点。

四、证明 （1）设 $f(x)$ 在 $x_{0}$ 处取得最大值，则 $f(x_{0}) = 2$ .

$$\frac{f(x_{0}) - f(0)}{x_{0} - 0} = f'(\xi),\quad\xi \in (0,x_{0}),$$

即 $\frac{2}{x_{0}} = f'(\xi)$ ，又 $0 < x_{0} < 1$ ，故 $f'(\xi) > 2$ ；

（2）因为 $f(x)$ 在 $x_{0} \in (0,1)$ 时取得最大值，则必是 $f(x)$ 的极大值，又 $f(x)$ 可导，则有

$$f'(x_{0}) = 0$$

设 $f(x)$ 在 $x_{1}$ 处取得最小值，即 $f(x_{1}) = m$ ，由于 $f(0) = 0$ ，则 $m \leq 0$ 。

$$f(x) = f(x_{0}) + \frac{f^{''}(\eta)}{2!}(x - x_{0})^{2},\quad(\eta\text{在}x\text{与}x_{0}\text{之间})$$

所以

$$f(x_{1}) = 2 + \frac{f^{''}(\eta)}{2!}(x_{1} - x_{0})^{2} \leq 0$$

即

$$\frac{f^{''}(\eta)}{2!}(x_{1} - x_{0})^{2} \leq - 2,\quad f^{''}(\eta) \leq \frac{- 4}{(x_{1} - x_{0})^{2}} < - 4,\quad(\text{因为}(x_{1} - x_{0})^{2} < 1)$$

五、解

$$\begin{matrix}
a = \int_{0}^{1}dy\int_{y}^{1}\frac{e^{x^{2}}}{x}dx - \int_{0}^{1}dy\int_{y}^{1}e^{y^{2}}dx = \int_{0}^{1}dx\int_{0}^{x}\frac{e^{x^{2}}}{x}dy - \int_{0}^{1}e^{y^{2}}(1 - y)dy \\
 = \int_{0}^{1}e^{x^{2}}dx - \int_{0}^{1}e^{y^{2}}(1 - y)dy = \int_{0}^{1}ye^{y^{2}}dy = \frac{1}{2}(e - 1)
\end{matrix}$$

于是

$$\lim_{x \rightarrow \infty}\left( \frac{x - a}{x + a} \right)^{\frac{2x}{e - 1}} = \lim_{x \rightarrow \infty}\left\lbrack \frac{\left( 1 - \frac{a}{x} \right)^{x}}{\left( 1 + \frac{a}{x} \right)^{x}} \right\rbrack^{\frac{2}{e - 1}} = \left( \frac{e^{- a}}{e^{a}} \right)^{\frac{2}{e - 1}} = \left( e^{- 2 \cdot \frac{1}{2}(e - 1)} \right)^{\frac{2}{e - 1}} = e^{- 2}$$

又

$$\frac{1}{3}\int_{b}^{+ \infty}xe^{- x}dx = - \frac{1}{3}(x + 1)e^{- x}|_{b}^{+ \infty} = \frac{1}{3}(b + 1)e^{- b}$$

由题设得 $e^{- 2} = \frac{1}{3}(b + 1)e^{- b}$ ，即 b=2。

六、解 建立坐标系，以容器底平面作为 $xOy$ 平面，底面中心作为坐标原点 $O$ ，过 $O$ 与底面垂直向上作为 $z$ 轴，过 $O$ 向底面接地点作 $y$ 轴（正向），再按右手法则作 $x$ 轴.

水表面（平面）的法向量为 $\mathbf{n} = \left( 0, - \frac{1}{\sqrt{2}},\frac{1}{\sqrt{2}} \right)$ .

当容器贮水量最大时，水表面经过点（0，R，H），水面方程为

$$0(x - 0) - \frac{1}{\sqrt{2}}(y - R) + \frac{1}{\sqrt{2}}(z - H) = 0,\text{即}z = y + H - R,$$

定义域为 $x^{2} + y^{2} \leq R^{2}$ ，且 $y \geq R - H$

容器可贮存水的容积为

$$\begin{matrix}
V = \iiint_{\Omega}^{}dV = \int_{R - H}^{R}dy\int_{- \sqrt{R^{2} - y^{2}}}^{\sqrt{R^{2} - y^{2}}}dx\int_{0}^{y + H - R}dz \\
 = 2\int_{R - H}^{R}dy\int_{0}^{\sqrt{R^{2} - y^{2}}}(y + H - R)dx = 2\int_{R - H}^{R}(y + H - R)\sqrt{R^{2} - y^{2}}dy \\
 = 2\int_{R - H}^{R}y\sqrt{R^{2} - y^{2}}dy + 2(H - R)\int_{R - H}^{R}\sqrt{R^{2} - y^{2}}dy \\
 = \frac{2}{3}(2HR - H^{2})^{\frac{3}{2}} + 2(H - R)\left\lbrack \frac{\pi R^{2}}{4} + \frac{1}{2}(H - R)\sqrt{2HR - H^{2}} + \frac{R^{2}}{2}\arcsin\frac{H - R}{R} \right\rbrack
\end{matrix}$$
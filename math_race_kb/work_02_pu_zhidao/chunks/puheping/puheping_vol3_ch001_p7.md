chars=11632 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 C 模拟试题（十套） | part=7/11
将 $\mathbf{\alpha}_{1} = 2\mathbf{\alpha}_{2} - \mathbf{\alpha}_{3}$ 代入得

$$(2x_{1} + x_{2} - 3)\mathbf{\alpha}_{2} + (x_{3} - x_{1})\mathbf{\alpha}_{3} + (x_{4} - 1)\mathbf{\alpha}_{4} = 0$$

因 $\alpha_{2},\alpha_{3},\alpha_{4}$ 线性无关，得 $\left\{ \begin{matrix}
2x_{1} + x_{2} - 3 = 0 \\
 - x_{1} + x_{3} = 0 \\
x_{4} - 1 = 0
\end{matrix} \right.\$ ，该方程组的通解为

$$\mathbf{x} = \begin{pmatrix}
0 \\
3 \\
0 \\
1
\end{pmatrix} + k\begin{pmatrix}
1 \\
 - 2 \\
1 \\
0
\end{pmatrix},(k\text{为任意实数})$$

该通解也就是所求方程组 $Ax = \beta$ 的通解.

## 二、解 由导数的定义可得

$$\begin{aligned}
\lim_{h \rightarrow 0}\left\lbrack \frac{f(x + h\cos^{2}x)}{f(x)} \right\rbrack^{\frac{1}{h}} & = e^{\lim_{h \rightarrow 0}\frac{\ln f(x + h\cos^{2}x) - \ln f(x)}{h}} = e^{\lim_{h \rightarrow 0}\left\lbrack \frac{\ln f(x + h\cos^{2}x) - \ln f(x)}{h\cos^{2}x} \right\rbrack\cos^{2}x} \\
 & = e^{\left\lbrack \ln f(x) \right\rbrack'\cos^{2}x} = e^{\frac{f'(x)}{f(x)}\cos^{2}x}
\end{aligned}$$

由条件得

$$\frac{f'(x)}{f(x)}\cos^{2}x = x\cos^{2}x + \tan x,\text{即}\frac{f'(x)}{f(x)} = x + \tan x\sec^{2}x$$

积分得

$$\ln|f(x)| = \frac{1}{2}x^{2} + \frac{1}{2}\tan^{2}x + \ln|C|$$

即

$$f(x) = Ce^{\frac{1}{2}x^{2} + \frac{1}{2}\tan^{2}x}$$

由 $f(0) = 1,$ 得 $C = 1$ ，所以 $f(x) = e^{\frac{1}{2}x^{2} + \frac{1}{2}\tan^{2}x}$

又

$$f'(x) = \left( x + \tan x\sec^{2}x \right)e^{\frac{1}{2}x^{2} + \frac{1}{2}\tan^{2}x}$$

令 $f'(x) = 0$ 得到 x=0 。当 $x \in \left( - \frac{\pi}{2},0 \right)$ 时， $f'(x) < 0$ ；当 $x \in \left( 0,\frac{\pi}{2} \right)$ 时， $f'(x) > 0$ ，所以 x=0 时 $f(x)$ 取极小值 $f(0) = 1$ 。

三、证明 作 $y_{1}(x) = mx^{2} - x + \ln(1 + x)$ . 显然 $y_{1}(x)$ 在 $\lbrack 0,x\rbrack$ 上满足拉格朗日定理的条件，且 $y_{1}(0) = 0,y_{1}(x) > 0$ . 对任意 $x > 0$ ，在 $\lbrack 0,x\rbrack$ 上应用拉格朗日中值定理，有

$$y_{1}'(\xi) = \frac{y_{1}(x) - y_{1}(0)}{x - 0} > 0,\quad(0 < \xi < x)$$

由

$$y_{1}'(\xi) = 2m\xi - 1 + \frac{1}{1 + \xi} > 0$$

得

$$m > \frac{1}{2} \cdot \frac{1}{1 + \xi}$$

令 $x \rightarrow 0$ ，则 $\xi \rightarrow 0$ ，便有

$$m \geq \frac{1}{2}$$

又作 $y_{2}(x) = x - \ln(1 + x) - \frac{mx^{2}}{1 + x}$ ，同理在 $\lbrack 0,x\rbrack$ 上应用拉格朗日中值定理，有

$$y_{2}'(\eta) = \frac{y_{2}(x) - y_{2}(0)}{x - 0} > 0,\quad(0 < \eta < x)$$

由

$$y_{2}'(\eta) = 1 - \frac{1}{1 + \eta} - \frac{2m\eta(1 + \eta) - m\eta^{2}}{(1 + \eta)^{2}} > 0$$

得

$$m < \frac{1 + \eta}{2 + \eta}$$

令 $x \rightarrow 0$ 则 $\eta \rightarrow 0$ ，便有

$$m \leq \frac{1}{2}$$

综合①、②式得 $m = \frac{1}{2}$ .

四、解 如附图 3.4 所示，圆内接三角形 $\bigtriangleup ABC$ ，半径为 R，其三条边所对应的三个圆心角，均在 $(0,\pi)$ 内，且 $0 < \theta_{1} + \theta_{2} < 2\pi$ 。有两种情况： $\pi < \theta_{1} + \theta_{2} < 2\pi,\quad\theta_{3} = 2\pi - \theta_{1} - \theta_{2}$ ，或 $0 < \theta_{1} + \theta_{2} < \pi,\quad\theta_{3} = \theta_{1} + \theta_{2}$ 。无论哪种情况都有：

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId51.jpg){width="5.958333333333333in" height="2.7916666666666665in"}

$$S_{\bigtriangleup ABC} = \frac{R^{2}}{2}\lbrack\sin\theta_{1} + \sin\theta_{2} - \sin(\theta_{1} + \theta_{2})\rbrack$$

附图 3.4

对此求极值.

令

$$\left\{ \begin{matrix}
\frac{\partial S}{\partial\theta_{1}} = \frac{R^{2}}{2}\lbrack\cos\theta_{1} - \cos(\theta_{1} + \theta_{2})\rbrack = 0 \\
\frac{\partial S}{\partial\theta_{2}} = \frac{R^{2}}{2}\lbrack\cos\theta_{2} - \cos(\theta_{1} + \theta_{2})\rbrack = 0
\end{matrix} \right.\ $$

得 $\cos\theta_{1} = \cos\theta_{2}$ 由于 $0 < \theta_{1} < \pi,0 < \theta_{2} < \pi$ ，知 $\theta_{1} = \theta_{2}$

再解 $\cos\theta_{1} - \cos(\theta_{1} + \theta_{2}) = 0$ 得 $2\cos^{2}\theta_{1} - \cos\theta_{1} - 1 = 0,\quad\cos\theta_{1} = \frac{1 \pm 3}{4}$ ，即

$$\cos\theta_{1} = 1\quad\text{或}\quad\cos\theta_{1} = - \frac{1}{2}$$

由 $\cos\theta_{1} = 1$ ，得 $\theta_{1} = 0$ （舍去）；由 $\cos\theta_{1} = - \frac{1}{2}$ ，得 $\theta_{1} = \frac{2}{3}\pi$ ，又得 $\theta_{2} = \theta_{1} = \frac{2}{3}\pi$

因圆内接三角形一定存在面积最大者，故 $\theta_{1} = \theta_{2} = \frac{2}{3}\pi$ 时， $S_{\bigtriangleup ABC}$ 取得极大值也是其最大值.

由于 $\theta_{1} + \theta_{2} = \frac{4}{3}\pi > \pi$ ，所以 $\theta_{3} = 2\pi - \left( \frac{2}{3}\pi + \frac{2}{3}\pi \right) = \frac{2}{3}\pi.$

故内接于定圆的三角形中以正三角形面积最大.

五、解 选取 $S:z = \sqrt{4 - x^{2} - y^{2}}$ ，以 $L$ 为边界，取上侧，如附图3.5所示，由斯托克斯公式有

$$\begin{matrix}
I = \oint_{L}^{}y^{2}dx + z^{2}dy + x^{2}dz = \iint_{S}^{}\left| \begin{matrix}
dydz & dzdx & dxdy \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
y^{2} & z^{2} & x^{2}
\end{matrix} \right| \\
 = \iint_{S}^{} - 2zdydz - 2xdzdx - 2ydxdy
\end{matrix}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId54.jpg){width="5.263888888888889in" height="4.569444444444445in"}

附图 3.5

因为 $S$ 的法向量为

所以

$$\begin{aligned}
\mathbf{n}(x,y) & = ( - z_{x}, - z_{y},1) = \left( \frac{x}{\sqrt{4 - x^{2} - y^{2}}},\frac{y}{\sqrt{4 - x^{2} - y^{2}}},1 \right) \\
D_{xy} & = \left\{ (x,y) \mid (x - 1)^{2} + y^{2} \leq 1 \right\} \\
I & = \iint_{D_{xy}}^{}( - 2\sqrt{4 - x^{2} - y^{2}}, - 2x, - 2y) \cdot \left( \frac{x}{\sqrt{4 - x^{2} - y^{2}}},\frac{y}{\sqrt{4 - x^{2} - y^{2}}},1 \right)dxdy \\
 & = \iint_{D_{xy}}^{}\left( - 2x - \frac{2xy}{\sqrt{4 - x^{2} - y^{2}}} - 2y \right)dxdy = - 2\iint_{D_{xy}}^{}xdxdy \\
 & = - 2\int_{- \frac{\pi}{2}}^{\frac{\pi}{2}}d\theta\int_{0}^{2\cos\theta}r\cos\theta \cdot rdr = - \frac{32}{3}\int_{0}^{\frac{\pi}{2}}\cos^{2}\theta d\theta = - 2\pi
\end{aligned}$$

其中 $\iint_{D_{xy}}^{}\frac{2xy}{\sqrt{4 - x^{2} - y^{2}}}dxdy = 0,$ $\iint_{D_{xy}}^{}2ydxdy = 0,$ （因为 $D_{xy}$ 关于 $x$ 轴对称， $y$ 为奇函数）

六、解

$$gradf(r) = \left( \frac{\partial f(r)}{\partial x},\frac{\partial f(r)}{\partial y},\frac{\partial f(r)}{\partial z} \right) = f'(r)\left( \frac{\partial r}{\partial x},\frac{\partial r}{\partial y},\frac{\partial r}{\partial z} \right) = f'(r)\left( \frac{x}{r},\frac{y}{r},\frac{z}{r} \right)$$

$$div\lbrack gradf(r)\rbrack = \frac{\partial}{\partial x}\left( f'(r)\frac{x}{r} \right) + \frac{\partial}{\partial y}\left( f'(r)\frac{y}{r} \right) + \frac{\partial}{\partial z}\left( f'(r)\frac{z}{r} \right)$$

$$\frac{\partial}{\partial x}\left( f'(r)\frac{x}{r} \right) = f^{''}(r)\frac{x^{2}}{r^{2}} + f'(r)\frac{r - x \cdot \frac{x}{r}}{r^{2}} = \frac{x^{2}}{r^{2}}f^{''}(r) + \frac{f'(r)}{r} - \frac{x^{2}}{r^{3}}f'(r)$$

类似地可得

$$\frac{\partial}{\partial y}\left( f'(r)\frac{y}{r} \right) = \frac{y^{2}}{r^{2}}f^{''}(r) + \frac{f'(r)}{r} - \frac{y^{2}}{r^{3}}f'(r)$$

$$\frac{\partial}{\partial z}\left( f'(r)\frac{z}{r} \right) = \frac{z^{2}}{r^{2}}f^{''}(r) + \frac{f'(r)}{r} - \frac{z^{2}}{r^{3}}f'(r)$$

故

$$div\lbrack gradf(r)\rbrack = f^{''}(r) + \frac{2}{r}f'(r) = 0$$

此为可降阶的二阶方程，令 $f'(r) = p(r)$ ，则 $f''(r) = \frac{dp}{dr}$ ，代入以上方程得

$$\frac{dp}{dr} + \frac{2}{r} \cdot p = 0$$

分离变量解得 $p = \frac{C_{1}}{r^{2}}$ ，即 $\frac{df(r)}{dr} = \frac{C_{1}}{r^{2}}$ ，积分得 $f(r) = \frac{1}{r}C_{1} + C_{2}$ .

七、证明 （1） $AB = A + B \Rightarrow (A - I)(B - I) = I$ ， $(B - I)(A - I) = I$ ，从而

$$(A - I)(B - I) = (B - I)(A - I) \Rightarrow AB - A - B + I = BA - A - B + I \Rightarrow AB = BA$$

(2) 由 $(A - I)(B - I) = I$ 知 $|I - A| \neq 0,|I - B| \neq 0$ ，所以 1 不是 $A$ 和 $B$ 的特征值. 设 $\beta$ 是 $B$ 的任一特征向量，且有 $B\beta = \mu\beta$ ，则

$$AB\beta = A\beta + B\beta \Rightarrow \mu A\beta = A\beta + \mu\beta$$

因为 $\mu \neq 1$ ，上式整理得 $A\beta = \frac{\mu}{\mu - 1}\beta$ ，这说明 $\beta$ 也是 $B$ 的特征向量.

由于 A, B 乘法可交换，又有 $BA = A + B$ ，故 A 的任一特征向量也是 B 的特征向量。所以 A 与 B 有完全相同的特征向量。

## 试题七 解答

一、解 1. 当 $|x| < 1$ 时， $f(x) = \lim_{n \rightarrow \infty}\sqrt[n]{1 + |x|^{3}n} = 1$ ，当 $|x| = 1$ 时， $f(x) = \lim_{n \rightarrow \infty}\sqrt[n]{1 + 1} = 1$ .

当 $|x| > 1$ 时， $f(x) = \lim_{n \rightarrow \infty}|x|^{3}\left( \frac{1}{|x|^{3n}} + 1 \right)^{\frac{1}{n}} = |x|^{3}$ . 即 $f(x) = \left\{ \begin{aligned}
 - x^{3}, & x < - 1 \\
1, & - 1 \leq x \leq 1 \\
x^{3}, & x > 1
\end{aligned} \right.\$

可见 $f(x)$ 仅在 $x = \pm 1$ 时不可导.

$$\begin{aligned}
2. & \int\frac{x\cos^{4}\frac{x}{2}}{\sin^{3}x}dx = \frac{1}{8}\int\frac{x\cos^{4}\frac{x}{2}}{\sin^{3}\frac{x}{2}\cos^{3}\frac{x}{2}}dx = - \frac{1}{8}\int xd\sin^{- 2}\frac{x}{2} = - \frac{1}{8}x\sin^{- 2}\frac{x}{2} + \frac{1}{8}\int\sin^{- 2}\frac{x}{2}dx \\
 & = - \frac{1}{8}x\sin^{- 2}\frac{x}{2} + \frac{1}{4}\int\sin^{- 2}\frac{x}{2}d\frac{x}{2} = - \frac{1}{8}x\sin^{- 2}\frac{x}{2} - \frac{1}{4}\cot\frac{x}{2} + C
\end{aligned}$$

3.  因为 $F(x,y) = \int_{1}^{x}\left\lbrack \int_{0}^{yu}f(tu)g\left( \frac{1}{u} \right)dt \right\rbrack du$ ，于是

$$\frac{\partial F}{\partial x} = \int_{0}^{xy}f(xt)g\left( \frac{1}{x} \right)dt = \frac{1}{x}g\left( \frac{1}{x} \right)\int_{0}^{x^{2}y}f(v)dv,(xt = v)$$

从而有

$$\frac{\partial^{2}F}{\partial x\partial y} = \frac{1}{x}g\left( \frac{1}{x} \right)f(x^{2}y) \cdot x^{2} = xg\left( \frac{1}{x} \right)f(x^{2}y)$$

4.  由曲线方程消去 $z$ ，得曲线 $\Gamma$ 在 $xOy$ 面的投影曲线 $L:\left\{ \begin{matrix}
    x^{2} + y^{2} = 2 \\
    z = 0
    \end{matrix} \right.\$ ，问题即转化为求函数 $z = x^{2} + 2y^{2}$ （或 $z = 6 - 2x^{2} - y^{2}$ ）在条件 $x^{2} + y^{2} = 2$ 之下的极值问题。令

$$L(x,y,\lambda) = x^{2} + 2y^{2} + \lambda(2 - x^{2} - y^{2})$$

由 $\left\{ \begin{aligned}
L_{x} & = 2x - 2\lambda x = 0 \\
L_{y} & = 4y - 2\lambda y = 0
\end{aligned} \right.\$ ，求得驻点 $P(0, \pm \sqrt{2})$ 或 $Q( \pm \sqrt{2},0)$ . $L_{\lambda} = 2 - x^{2} - y^{2} = 0$

在 $P$ 点处有 $z(0, \pm \sqrt{2}) = 4$ ，在 $Q$ 点处有 $z( \pm \sqrt{2},0) = 2$ 。所以曲线 $\Gamma$ 上竖坐标最大的点是 $(0, \pm \sqrt{2},4)$ ，最小的点是 $( \pm \sqrt{2},0,2)$ 。

5.  由 $a_{ij} = A_{ij}$ , 知 $\mathbf{A}^{*} = \mathbf{A}^{T} \Rightarrow \mathbf{A}\mathbf{A}^{T} = \mathbf{A}\mathbf{A}^{*} = (\det\mathbf{A})\mathbf{I}$ , 两边取行列式得

$$(\det A)^{2} = (\det A)^{3}, \Rightarrow \det A = 1\text{或}0.$$

由于 $\det A = a_{31}A_{31} + a_{32}A_{32} + a_{33}A_{33} = a_{31}^{2} + a_{32}^{2} + a_{33}^{2} \neq 0$ ，所以 $\det A = 1$ 且 $a_{31} = a_{32} = 0$ .

由此可得方程组 AX=b 的解为

$$\mathbf{X} = \mathbf{A}^{- 1}\mathbf{b} = (\det\mathbf{A})^{- 1}\mathbf{A}^{*}\mathbf{b} = \mathbf{A}^{T}\mathbf{b} = (a_{31},a_{32},a_{33})^{T} = (0,0, - 1)^{T}$$

二、解 由于 $f(x)$ 可导，所以由拉格朗日中值定理知存在 $\xi \in (x,x + 1)$ ，使得

$$f(x + 1) - f(x) = f'(\xi)$$

于是 $\lim_{x \rightarrow + \infty}\lbrack f(x + 1) - f(x)\rbrack = \lim_{x \rightarrow + \infty}f'(\xi) = \lim_{\xi \rightarrow + \infty}f'(\xi) = c \neq 0$ ，即

$$\lim_{x \rightarrow 0}\frac{bx - \sin x}{\int_{a}^{x}\frac{\ln(1 + t^{3})}{t}dt} = c \neq 0$$

由此可知 $\lim_{x \rightarrow 0}\int_{a}^{x}\frac{\ln(1 + t^{3})}{t}dt = 0$ ，从而必有 $a = 0$ .其原因为：如果 $a > 0$ ，则

$$\lim_{x \rightarrow 0}\int_{a}^{x}\frac{\ln\left( 1 + t^{3} \right)}{t}dt = \int_{a}^{0}\frac{\ln\left( 1 + t^{3} \right)}{t}dt < 0$$

如果 $a < 0$ ，则

$$\lim_{x \rightarrow 0}\int_{a}^{x}\frac{\ln\left( 1 + t^{3} \right)}{t}dt = \int_{a}^{0}\frac{\ln\left( 1 + t^{3} \right)}{t}dt > 0$$

它们都与 $\lim_{x \rightarrow 0}\int_{a}^{x}\frac{\ln(1 + t^{3})}{t}dt = 0$ 矛盾.

将 $a = 0$ 代入①式得

\$\$ c = \\lim \_ {x \\rightarrow 0} \\frac {b x - \\sin x}{\\int\_ {0} \^ {x} \\frac {\\ln \\left(1 + t \^ {3}\\right)}{t} \\mathrm{d} t} \\xlongequal {\\text {洛必达法则}} \\lim \_ {x \\rightarrow 0} \\frac {b - \\cos x}{\\frac {\\ln \\left(1 + x \^ {3}\\right)}{x}} = \\lim \_ {x \\rightarrow 0} \\frac {b - \\cos x}{x \^ {2}}\\tag{②} \$\$

于是 $\lim_{x \rightarrow 0}(b - \cos x) = 0$ ，因此 $b = \lim_{x \rightarrow 0}\cos x = 1$

将它代入②式得

$$c = \lim_{x \rightarrow 0}\frac{1 - \cos x}{x^{2}} = \lim_{x \rightarrow 0}\frac{\frac{1}{2}x^{2}}{x^{2}} = \frac{1}{2}$$

三、解 由题意，此渐近线为水平渐近线或斜渐近线，设其方程为 $y = ax + b$ 。令 $F(x) = f(x) - ax - b$ ，则

$$\lim_{x \rightarrow + \infty}F(x) = \lim_{x \rightarrow + \infty}\lbrack f(x) - ax - b\rbrack = 0,\quad(\text{或极限过程改为}x \rightarrow - \infty)$$

且 $F''(x) = f''(x) > 0$ ，因此 $F'(x)$ 在 $\lbrack c, + \infty)$ 上严格递增.

若 $\exists\alpha \in (c, + \infty)$ ，使 $F'(a) > 0$ ，在 $\lbrack\alpha,x\rbrack$ 上应用拉格朗日中值定理，必 $\exists\xi \in (\alpha,x)$ ，使得
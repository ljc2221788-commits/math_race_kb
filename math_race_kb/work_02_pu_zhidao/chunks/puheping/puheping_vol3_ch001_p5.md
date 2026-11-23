chars=11686 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 C 模拟试题（十套） | part=5/11
由 $f'(x) = \left\{ \begin{aligned}
 - x, & - 2 < x < 0 \\
x, & 0 \leq x \leq 2
\end{aligned} \right.\$ ，得 $f(x) = \left\{ \begin{aligned}
 - \frac{1}{2}x^{2} + c_{1}, & - 2 < x < 0 \\
0, & x = 0 \\
\frac{1}{2}x^{2} + c_{2}, & 0 \leq x \leq 2
\end{aligned} \right.\$

因为 $f(x)$ 在x=0处连续，所以 $c_{1} = c_{2} = 0$ ，即 $f(x) = \left\{ \begin{aligned}
 - \frac{1}{2}x^{2}, & - 2 < x < 0 \\
\frac{1}{2}x^{2} & 0 \leq x \leq 2
\end{aligned} \right.\$

从而 $f(19) = f( - 1) = - \frac{1}{2}$ .

3.  方法1 $f'(x) = \frac{1}{\sqrt{1 + x^{2}}} \Rightarrow (1 + x^{2})(f'(x))^{2} = 1$ ，两边再求导化简得

$$xf'(x) + \left( 1 + x^{2} \right)f^{''}(x) = 0$$

用莱布尼茨法则，对上式求 $n$ 阶导数，并取 $x = 0$ ，得

$$f^{(n + 2)}(0) = - n^{2}f^{(n)}(0)$$

利用 $f'(0) = 1,f''(0) = 0$ ，可求得 $f^{(k)}(0) = \left\{ \begin{matrix}
 & ( - 1)^{n}\lbrack(2n - 1)!!\rbrack^{2}, & k = 2n + 1 \\
 & 0, & k = 2n
\end{matrix} \right.\$

方法2

$$\begin{matrix}
f'(x) = \frac{1}{\sqrt{1 + x^{2}}} = (1 + x^{2})^{- \frac{1}{2}} = 1 + \sum_{n = 1}^{\infty}\frac{- \frac{1}{2}\left( - \frac{1}{2} - 1 \right)\cdots\left( - \frac{1}{2} - n + 1 \right)}{n!}x^{2n} \\
 = 1 + \sum_{n = 1}^{\infty}\frac{( - 1)^{n}(2n - 1)!!}{2^{n} \cdot n!}x^{2n},x \in \lbrack - 1,1\rbrack \\
f(x) = x + \sum_{n = 1}^{\infty}\frac{( - 1)^{n}(2n - 1)!!}{2^{n} \cdot n!(2n + 1)}x^{2n + 1} = \sum_{n = 0}^{\infty}\frac{f^{(n)}(0)}{n!}x^{n}. \\
f^{(k)}(0) = \left\{ \begin{matrix}
( - 1)^{n}\lbrack(2n - 1)!!\rbrack^{2}, & k = 2n + 1 \\
0, & k = 2n
\end{matrix}. \right.\ 
\end{matrix}$$

所以

4.  记 $\sum_{1}^{}$ 为 $\sum$ 落在第一卦限的部分，由对称性得

$$\begin{aligned}
\iint_{\Sigma}^{}|z|dS & = 4\iint_{\Sigma_{1}}^{}zdS = 4\iint_{D_{xy}}^{}\frac{1}{a}xy \cdot \sqrt{1 + \frac{x^{2} + y^{2}}{a^{2}}}dxdy \\
 & = \frac{4}{a^{2}}\int_{0}^{\frac{\pi}{2}}\sin\varphi\cos\varphi d\varphi\int_{0}^{R}\rho^{3}\sqrt{a^{2} + \rho^{2}}d\rho \\
 & = \frac{2}{a^{2}}\int_{0}^{R}\rho^{3}\sqrt{a^{2} + \rho^{2}}d\rho\overset{t = a^{2} + \rho^{2}}{=}\frac{1}{a^{2}}\int_{a^{2}}^{a^{2} + \rho^{2}}(t - a^{2})\sqrt{t}dt \\
 & = \frac{2}{5a^{2}}(a^{2} + R^{2})^{\frac{5}{2}} - \frac{2}{3}(a^{2} + R^{2})^{\frac{3}{2}} + \frac{4}{15}a^{3}
\end{aligned}$$

5.  由题设知，矩阵 $\mathbf{A}$ 与矩阵 $\mathbf{B} = \begin{pmatrix}
    1 & 0 & 0 \\
    0 & - 1 & 0 \\
    0 & 0 & 2
    \end{pmatrix}$ 相似，所以

$$|\lambda I - A| = |\lambda I - B| = (\lambda - 1)(\lambda + 1)(\lambda - 2)$$

所以 A 的特征值为 $\lambda_{1} = 1,\lambda_{2} = - 1,\lambda_{3} = 2$ 。由此得 $|A| = \lambda_{1}\lambda_{2}\lambda_{3} = - 2 \neq 0$ 。A 可逆，且有

$$\left| \mathbf{A}^{*} \right| = \left| \mathbf{A} \right|^{3 - 1} = ( - 2)^{2} = 4,\quad\mathbf{A}^{*} = \left| \mathbf{A} \right|\mathbf{A}^{- 1} = - 2\mathbf{A}^{- 1}$$

所以

$$\left| 2\mathbf{A}^{- 1} - \mathbf{A}^{*} \right| = \left| - \mathbf{A}^{*} - \mathbf{A}^{*} \right| = \left| - 2\mathbf{A}^{*} \right| = ( - 2)^{3}|\mathbf{A}^{*}| = - 32$$

## 二、解（1）由 $y = f(x)$ 的表达式得它的反函数

$y = g(x) = \left\{ \begin{matrix}
\frac{1}{2}(x - 1), & x < - 1 \\
\sqrt[3]{x}, & - 1 \leq x < 8 \\
\sqrt{x - 4}, & x \geq 8
\end{matrix} \right.\$ ，由此可知， $x = - 1$ 是 $g(x)$ 的不可导点，且由

$$\lim_{x \rightarrow 8^{-}}\frac{g(x) - g(8)}{x - 8} = \lim_{x \rightarrow 8^{-}}\frac{\sqrt[3]{x} - 2}{x - 8} = \frac{1}{12},\quad\lim_{x \rightarrow 8^{+}}\frac{g(x) - g(8)}{x - 8} = \lim_{x \rightarrow 8^{+}}\frac{\sqrt{x - 4} - 2}{x - 8} = \frac{1}{4}.$$

知 $x = 8$ 也是 $g(x)$ 的不可导点，除此以外， $g(x)$ 无不可导点，因此 $\alpha = - 1,\beta = 8$ .

（2）由于对 $x_{0} \in (\alpha,\beta) = ( - 1,8)$ ，由归纳法容易证明

$$x_{n + 1} = \frac{2(1 + x_{n})}{2 + x_{n}} > 0$$

则

$$\begin{aligned}
\left| x_{n + 1} - \sqrt{2} \right| & = \left| \frac{(2 - \sqrt{2})(x_{n} - \sqrt{2})}{2 + x_{n}} \right| \leq (2 - \sqrt{2})\left| x_{n} - \sqrt{2} \right| \\
 & \leq (2 - \sqrt{2})^{2}\left| x_{n - 1} - \sqrt{2} \right| \leq \ldots \leq (2 - \sqrt{2})^{n}\left| x_{1} - \sqrt{2} \right| \rightarrow 0
\end{aligned}$$

所以， $\lim_{n \rightarrow \infty}x_{n} = \sqrt{2}$

三、解 由 $\Delta y = \frac{1 - x}{\sqrt{2x - x^{2}}}\Delta x + o(\Delta x)$ ，有

$$\frac{\Delta y}{\Delta x} = \frac{1 - x}{\sqrt{2x - x^{2}}} + \frac{o(\Delta x)}{\Delta x}$$

两边取极限，得

$$y' = \lim_{\Delta x \rightarrow \infty}\frac{\Delta y}{\Delta x} = \lim_{\Delta x \rightarrow 0}\left\lbrack \frac{1 - x}{\sqrt{2x - x^{2}}} + \frac{o(\Delta x)}{\Delta x} \right\rbrack = \frac{1 - x}{\sqrt{2x - x^{2}}}$$

再对两边积分得

$$y(x) = \int\frac{1 - x}{\sqrt{2x - x^{2}}}dx = \sqrt{2x - x^{2}} + C$$

又由 $y(1) = 1$ ，有 $C = 0$ 故 $y = \sqrt{2x - x^{2}}$ 于是

$$\int_{1}^{2}y(x)dx = \int_{1}^{2}\sqrt{2x - x^{2}}dx = \int_{1}^{2}\sqrt{1 - (x - 1)^{2}}dx\overset{x - 1 = \sin t}{=}\int_{0}^{\frac{\pi}{2}}\cos^{2}tdt = \frac{\pi}{4}$$

四、证明 考虑函数 $g(x) = \arctan f(x) + x,x \in (a,b)$ ，则

$$g'(x) = \frac{f'(x)}{1 + f^{2}(x)} + 1 \geq 0$$

因此 $g(x)$ 是单调增加的函数，于是 $\lim_{x \rightarrow a^{+}}g(x) \leq \lim_{x \rightarrow b^{-}}g(x)$ ，即 $\frac{\pi}{2} + a \leq - \frac{\pi}{2} + b$ ，移项得

$$b - a \geq \pi$$

取 $f(x) = \cot x,a = 0,b = \pi$ ，则 $f(x)$ 满足题设条件，且 $b - a = \pi$ .

五、解

$$\begin{aligned}
\int_{0}^{n\pi}x|\sin x|dx & = \int_{0}^{\pi}\pi\sin xdx - \int_{\pi}^{2\pi}x\sin xdx + \ldots + ( - 1)^{n - 1}\int_{(n - 1)}^{n\pi}x\sin xdx \\
 & = \sum_{k = 1}^{n}( - 1)^{k - 1}\int_{(k - 1)\pi}^{k\pi}x\sin xdx = \sum_{k = 1}^{n}( - 1)^{k}\int_{(k - 1)\pi}^{k\pi}xd(\cos x) \\
 & = \sum_{k = 1}^{n}( - 1)^{k}\lbrack x\cos x|_{(k - 1)\pi}^{k\pi} - \int_{(k - 1)\pi}^{k\pi}\cos xdx\rbrack \\
 & = \sum_{k = 1}^{n}( - 1)^{k}\lbrack k\pi\cos k\pi - (k - 1)\pi\cos(k - 1)\pi\rbrack \\
 & = \sum_{k = 1}^{n}( - 1)^{k}\lbrack k\pi( - 1)^{k} - (k - 1)\pi( - 1)^{k - 1}\rbrack = \pi\sum_{k = 1}^{n}(2k - 1) = n^{2}\pi
\end{aligned}$$

则

$$\sum_{n = 1}^{\infty}( - 1)^{n - 1}a_{n} = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{n}{\int_{0}^{n\pi}x|\sin x|dx} = \frac{1}{\pi}\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{n}$$

显然级数收敛. 由于

$$\sum_{n = 1}^{\infty}\frac{x^{n}}{n} = \sum_{n = 1}^{\infty}{\int_{0}^{x}t^{n - 1}}dt = \int_{0}^{x}\left( \sum_{n = 1}^{\infty}t^{n - 1} \right)dt = \int_{0}^{x}\frac{1}{1 - t}dt = - \ln|1 - x|( - 1 \leq x < 1)$$

所以

$$\sum_{n = 1}^{\infty}( - 1)^{n - 1}a_{n} = \frac{1}{\pi}\left\lbrack \sum_{n = 1}^{\infty}\frac{x^{n}}{n} \right\rbrack_{x = - 1} = \frac{1}{\pi}\lbrack - \ln|1 - x|\rbrack_{x = - 1} = - \frac{\ln 2}{\pi}$$

六、解（1）在椭球面上任意取一点 $(x_{0},y_{0},z_{0})$ ，求过点的切平面方程为

$$\frac{x_{0}x}{a^{2}} + \frac{x_{0}y}{b^{2}} + \frac{z_{0}z}{c^{2}} = 1$$

于是 $A = \frac{a^{2}}{x_{0}},B = \frac{b^{2}}{y_{0}},C = \frac{c^{2}}{z_{0}}$ .

为求 $A + B + C = \frac{a^{2}}{x_{0}} + \frac{b^{2}}{y_{0}} + \frac{c^{2}}{z_{0}}$ 在条件 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1$ 之下的极值，作函数

$$F(x,y,z,\lambda) = \frac{a^{2}}{x} + \frac{b^{2}}{y} + \frac{c^{2}}{z} + \lambda\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} - 1 \right),\quad(x > 0,y > 0,z > 0)$$

$$\left\{ \begin{matrix}
\frac{\partial F}{\partial x} = - \frac{a^{2}}{x^{2}} + \frac{2\lambda x}{a^{2}} = 0 \\
\frac{\partial F}{\partial y} = - \frac{b^{2}}{y^{2}} + \frac{2\lambda y}{b^{2}} = 0 \\
\frac{\partial F}{\partial z} = - \frac{c^{2}}{z^{2}} + \frac{2\lambda z}{c^{2}} = 0 \\
\frac{\partial F}{\partial\lambda} = \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} - 1 = 0
\end{matrix} \right.\ $$

由前三个方程可求得 $x^{3} = \frac{a^{4}}{2\lambda},y^{3} = \frac{b^{4}}{2\lambda},z^{3} = \frac{c^{4}}{2\lambda}$

代入最后一个方程，得 $2\lambda = (a^{\frac{2}{3}} + b^{\frac{2}{3}} + c^{\frac{2}{3}})^{\frac{3}{2}}$ 从而解得极限点坐标为

$$x_{0} = \frac{a^{\frac{4}{3}}}{\left\lbrack a^{\frac{2}{3}} + b^{\frac{2}{3}} + c^{\frac{2}{3}} \right\rbrack^{\frac{1}{2}}},\quad y_{0} = \frac{b^{\frac{4}{3}}}{\left\lbrack a^{\frac{2}{3}} + b^{\frac{2}{3}} + c^{\frac{2}{3}} \right\rbrack^{\frac{1}{2}}},\quad z_{0} = \frac{c^{\frac{4}{3}}}{\left\lbrack a^{\frac{2}{3}} + b^{\frac{2}{3}} + c^{\frac{2}{3}} \right\rbrack^{\frac{1}{2}}}$$

所给问题的最小值一定存在，因此过点 $M(x_{0},y_{0},z_{0})$ 作切平面能使 $A + B + C$ 最小.

（2）由题意， $P(x,y,z) = kz$ ，k 为比例常数，则质量 M 为

$$\begin{matrix}
M = \iiint_{V}^{}kzdV = k\int_{0}^{a}dx\int_{0}^{\frac{b}{a}\sqrt{a^{2} - x^{2}}}dy\int_{0}^{c}\sqrt{1 - \frac{x^{2}}{a^{2}} - \frac{y^{2}}{b^{2}}}zdz \\
 = \frac{kc^{2}}{2}\int_{0}^{a}dx\int_{0}^{\frac{b}{a}\sqrt{a^{2} - x^{2}}}\left( 1 - \frac{x^{2}}{a^{2}} - \frac{y^{2}}{b^{2}} \right)dy \\
 = \frac{kbc^{2}}{3a^{3}}\int_{0}^{a}(a^{2} - x^{2})^{\frac{3}{2}}dx = \frac{kbc^{2}a}{3}\int_{0}^{a}\cos^{4}tdt = \frac{kabc^{2}}{16}\pi
\end{matrix}$$

七、证明 显然 C 为实对称矩阵，任取 $X = (x_{1},x_{2},\cdots,x_{n})^{T} \neq 0$ ，则由 A,B 都是正定矩阵，可知同时有

$$\mathbf{X}^{T}\mathbf{AX} = \sum_{k = 1}^{n}{\sum_{j = 1}^{n}a_{jk}}x_{j}x_{k} > 0,\quad x^{T}Bx = \sum_{k = 1}^{n}{\sum_{j = 1}^{n}b_{jk}}x_{j}x_{k} > 0$$

现在需要证明

$$\sum_{k = 1}^{n}{\sum_{j = 1}^{n}a_{jk}}b_{jk}x_{j}x_{k} > 0$$

由 B 正定，知存在 n 阶可逆矩阵 $\mathbf{Q} = (q_{ij})$ ，使 $B = Q^{T}Q$ ，即

$$b_{jk} = \sum_{l = 1}^{n}q_{lj}q_{lk}\quad(j,k = 1,2,\ldots,n)$$

所以

$$\sum_{k = 1}^{n}{\sum_{j = 1}^{n}a_{jk}}b_{jk}x_{j}x_{k} = \sum_{k = 1}^{n}{\sum_{j = 1}^{n}a_{jk}}\sum_{l = 1}^{n}q_{lj}q_{lk}x_{j}x_{k} = \sum_{l = 1}^{n}{\sum_{k = 1}^{n}{\sum_{j = 1}^{n}a_{jk}}}(x_{j}q_{lj})(x_{k}q_{lk})$$

对任一 $\mathbf{X} = (x_{1},x_{2},\cdots,x_{n})^{T} \neq 0$ ，由于 Q 可逆，所以至少存在一个 l ，使得

$$\left( x_{1}q_{l1},x_{2}q_{l2},\ldots,x_{n}q_{ln} \right)^{T} \neq 0$$

（若 $x_{1} \neq 0$ ，则由 Q 可逆知 Q 的第一列总有一元不为零，设 $q_{l1} \neq 0$ ，于是 $x_{1}q_{l1} \neq 0$ ）

由 A 为正定矩阵，知

$$\sum_{k = 1}^{n}{\sum_{j = 1}^{n}a_{jk}}(x_{j}q_{lj})(x_{k}q_{lk}) \geq 0,(l = 1,2,\ldots,n)$$

且上面不等式中至少有一个保持不等号"\>"成立，所以

$$\sum_{l = 1}^{n}{\sum_{k = 1}^{n}{\sum_{j = 1}^{n}a_{jk}}}(x_{j}q_{lj})(x_{k}q_{lk}) > 0,\text{即}\quad\sum_{k = 1}^{n}{\sum_{j = 1}^{n}a_{jk}}b_{jk}x_{j}x_{k} > 0$$

故 $C = (a_{ij}b_{ij})$ 是正定矩阵.

## 试题五 解答

一、解 1. 由于 $f(x)$ 是奇函数，而奇函数的导数是偶函数，偶函数的导数是奇函数，所以 $f''(x)$ 与 $xf'''(x)$ 均是奇函数，则 $f''(0) = 0$ ， $\int_{- 1}^{1}xf'''(x)\, dx = 0$ .

2.  由题设条件易知 $f'(x)$ 单调增加，且 $f(0) = 0$ ，下证 $f'(x) \equiv 0$ .

若不然，不妨设 $\exists x_{0}$ 使 $f'(x_{0}) > 0$ ，则当 $x > x_{0}$ 时，有

$$f(x) - f\left( x_{0} \right) = \int_{x_{0}}^{x}f'(x)dx \geq \int_{x_{0}}^{x}f'\left( x_{0} \right)dx = \left( x - x_{0} \right)f'\left( x_{0} \right) \rightarrow + \infty,(x \rightarrow + \infty)$$

另一方面又有 $\lim_{x \rightarrow + \infty}f(x) = 0$ ，矛盾．故 $f'(x) \leq 0$ ，同理可证 $f'(x) \geq 0$ ，因此只能有 $f'(x) \equiv 0$ 所以 $f(x) \equiv f(0) = 0$ ：

$$\frac{\partial z}{\partial x} = f_{1} + f_{2} + g',\frac{\partial z}{\partial y} = - f_{1} + f_{2} + kg',\frac{\partial^{2}z}{\partial x^{2}} = f_{11} + 2f_{12} + f_{22} + g^{''}$$

$$\frac{\partial^{2}z}{\partial y^{2}} = f_{11} - 2f_{12} + f_{22} + k^{2}g^{''},\quad\frac{\partial^{2}z}{\partial x\partial y} = - f_{11} + f_{22} + kg^{''},$$

由此得

$$\frac{\partial^{2}z}{\partial x^{2}} + 2\frac{\partial^{2}z}{\partial x\partial y} + \frac{\partial^{2}z}{\partial y^{2}} = 4f_{22} + (1 + 2k + k^{2})g^{''}$$

所以 $(1 + 2k + k^{2})g'' \equiv 0$ ，又因为 $g'' \neq 0$ ，所以 $1 + 2k + k^{2} = 0,\ k = - 1$ .

4.  添加曲面 $\sum_{0}^{}:y = 1,\left( D:(x - 1)^{2} + \frac{z^{2}}{4} \leq 1 \right)$ 左侧，记 $\sum + \sum_{0}^{}$ 围成的区域为 $\Omega$ ，则

$$\text{原式} = \left( \iint_{\Sigma + \Sigma_{0}}^{}{\iint_{\Sigma + \Sigma_{0}}^{}} \right)x^{2}dydz + y^{2}dzdx + z^{2}dxdy$$

由于

$$∯_{\Sigma_{0}}^{} = x^{2}dydz + y^{2}dzdx + z^{2}dxdy = - \iint_{D}^{}dzdx = - 2\pi$$

由高斯公式

$$\begin{aligned}
\iint_{\Sigma + \Sigma_{0}}^{} & = 2\iiint_{\Omega}^{}(x + y + z)dV = 2\iiint_{\Omega}^{}(x + y)dV \\
 & = 2\int_{0}^{\pi}d\theta\int_{0}^{\pi}d\varphi\int_{0}^{1}2(r\cos\theta\sin\varphi + r\sin\theta\sin\varphi + 2)r^{2}\sin\varphi dr \\
 & = 4\int_{0}^{\pi}d\theta\int_{0}^{\pi}\left( \frac{1}{4}\cos\theta\sin^{2}\varphi + \frac{1}{4}\sin\theta\sin^{2}\varphi + \frac{2}{3}\sin\varphi \right)d\varphi = \frac{19}{3}\pi
\end{aligned}$$

所以
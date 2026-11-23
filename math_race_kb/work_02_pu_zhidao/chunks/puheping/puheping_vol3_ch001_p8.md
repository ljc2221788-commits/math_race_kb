chars=11689 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 C 模拟试题（十套） | part=8/11
$$F(x) = F(\alpha) + F'(\xi)(x - \alpha) > F(\alpha) + F'(\alpha)(x - \alpha)$$

令 $x \rightarrow + \infty$ 得 $\lim_{x \rightarrow + \infty}F(x) = + \infty$ ，此与 $F( + \infty) = 0$ 矛盾。故 $\forall x \in (c, + \infty)$ ，有 $F'(x) \leq 0$ ，因此 $F(x)$ 在 $\lbrack c, + \infty)$ 上单调递减。

若 $\exists\beta \in (c, + \infty)$ ，使 $F(\beta) < 0$ ，则 $x > \beta$ 时， $F(x) < F(\beta) < 0$ ，故 $\lim_{x \rightarrow + \infty}F(x) \leq F(\beta) < 0$ ，此与 $F( + \infty) = 0$ 矛盾。若 $F(\beta) = 0$ ，因 $F( + \infty) = 0$ ，所以 $x > \beta$ 时， $F(x) \equiv 0$ ，因而 $x > \beta$ 时 $F'(x) = 0$ ，此与 $F''(x) > 0$ 矛盾。

故 $\forall x \in (c, + \infty),F(x) > 0$ ，此表明 $f(x) > ax + b$ ，即 $y = f(x)$ 的图象从上方趋近于渐近线

四、解（1）曲线段 $y = y(x)$ 在点 $(x,y)$ 的曲率为

$$K = \frac{\mid y^{''} \mid}{\left\lbrack 1 + (y')^{2} \right\rbrack^{\frac{3}{2}}} = - \frac{y^{''}}{\left\lbrack 1 + (y')^{2} \right\rbrack^{\frac{3}{2}}}(\text{这里利用曲线段}y = y(x)\text{是上凸的})$$

于是由题设得

$$- \frac{y^{''}}{\left\lbrack 1 + (y')^{2} \right\rbrack^{\frac{3}{2}}} = \frac{1}{\sqrt{1 + (y')^{2}}}\text{, 即}y^{''} = - \lbrack 1 + (y')^{2}\rbrack$$

此外，由该曲线在点(0,1)的切线方程为 $y = x + 1$ 得 $y(0) = 1$ ， $y'(0) = 1$ .

②

令 $p = y'$ ，则①式为 $\frac{dp}{dx} = - (1 + p^{2})$ ，解此微分方程得

$$\arctan p = - x + C_{1}$$

利用②式得 $C_{1} = \frac{\pi}{4}$ ，将它代入③式得 $\frac{dy}{dx} = \tan\left( \frac{\pi}{4} - x \right)$ ，解此微分方程得

$$y = \ln\left| \cos\left( \frac{\pi}{4} - x \right) \right| + C_{2}$$

利用②式得 $1 = \ln\frac{\sqrt{2}}{2} + C_{2}$ ，即 $C_{2} = 1 + \frac{1}{2}\ln 2$ 。将它代入④式得

$$y = \ln\left| \cos\left( \frac{\pi}{4} - x \right) \right| + 1 + \frac{1}{2}\ln 2$$

由题设知，所求曲线段是连续的，且过点(0,1)，曲线上凸，有 $x \in \left( - \frac{\pi}{4},\frac{3\pi}{4} \right)$ .

于是， $y = \ln\cos\left( \frac{\pi}{4} - x \right) + 1 + \frac{1}{2}\ln 2,\left( - \frac{\pi}{4} < x < \frac{3\pi}{4} \right)$

(2) 由于 $\frac{dy}{dx} = \tan\left( \frac{\pi}{4} - x \right)$ $\left\{ \begin{matrix}
     > 0, & - \frac{\pi}{4} < x < \frac{\pi}{4} \\
     = 0, & x = \frac{\pi}{4} \\
     < 0, & \frac{\pi}{4} < x < \frac{3\pi}{4}
    \end{matrix} \right.\$

所以 $y\left( \frac{\pi}{4} \right) = 1 + \frac{1}{2}\ln 2$ 是函数 $y = y(x)\left( - \frac{\pi}{4} < x < \frac{3\pi}{4} \right)$ 的最大值.

五、证明 设平面 $\Pi$ 的方程为 $Ax + By + Cz + D = 0$ ，光滑曲面 $\Sigma$ 的方程为 $F(x,y,z) = 0$ ，点 $P(x_{0},y_{0},z_{0})$ 是 $\Sigma$ 到平面 $\Pi$ 的最近距离点。根据点到平面的距离公式，求曲面 $\Sigma$ 到 $\Pi$ 的最近距离就是在约束条件 $F(x,y,z) = 0$ 下，求 $d = \frac{|Ax + By + Cz + D|}{\sqrt{A^{2} + B^{2} + C^{2}}}$ 的最小值。

构造拉格朗日函数

$$L = (Ax + By + Cz + D)^{2} + \lambda F(x,y,z)$$

则 $P$ 的坐标必满足方程组

$$\left\{ \begin{matrix}
2A(Ax_{0} + By_{0} + Cz_{0} + D) + \lambda F_{x}(x_{0},y_{0},z_{0}) = 0 \\
2B(Ax_{0} + By_{0} + Cz_{0} + D) + \lambda F_{y}(x_{0},y_{0},z_{0}) = 0 \\
2C(Ax_{0} + By_{0} + Cz_{0} + D) + \lambda F_{z}(x_{0},y_{0},z_{0}) = 0 \\
F(x_{0},y_{0},z_{0}) = 0
\end{matrix} \right.\ $$

显然 $\lambda \neq 0$ ，否则可推出点 P 在平面上，矛盾！由前两个方程可得

$$\frac{A}{C} = \frac{F_{x}(x_{0},y_{0},z_{0})}{F_{z}(x_{0},y_{0},z_{0})},\quad\frac{B}{C} = \frac{F_{y}(x_{0},y_{0},z_{0})}{F_{z}(x_{0},y_{0},z_{0})}$$

于是

$$\frac{A}{F_{x}\left( x_{0},y_{0},z_{0} \right)} = \frac{B}{F_{y}\left( x_{0},y_{0},z_{0} \right)} = \frac{C}{F_{z}\left( x_{0},y_{0},z_{0} \right)}$$

这表明向量 $(A,B,C)//(F_{x}(x_{0},y_{0},z_{0}),F_{y}(x_{0},y_{0},z_{0}),F_{x}(x_{0},y_{0},z_{0}))$ ，即结论成立.

六、解 椭球面 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1$ 任一点 $P(x,y,z)$ 处的外法向量为

$$\mathbf{n} = \left( \frac{x}{a^{2}},\frac{y}{b^{2}},\frac{z}{c^{2}} \right)$$

切平面方程为

$$\frac{x}{a^{2}}(X - x) + \frac{y}{b^{2}}(Y - y) + \frac{z}{c^{2}}(Z - z) = 0$$

化简得

$$\frac{xX}{a^{2}} + \frac{yY}{b^{2}} + \frac{zZ}{c^{2}} = 1$$

坐标原点到切平面的距离为

$$\varphi(x,y,z) = \frac{1}{\sqrt{\frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}}}}$$

记 $r = (x,y,z),e_{n} = \frac{n}{\parallel n \parallel}$ ，易知 $\varphi(x,y,z) = r \cdot e_{n}$ ，利用高斯公式得

$$\begin{aligned}
\iint_{\Sigma}^{}\frac{dS}{\varphi(x,y,z)} & = \iint_{\Sigma}^{}\frac{\mathbf{r}}{\varphi^{2}(x,y,z)} \cdot \mathbf{e}_{n}dS = \iiint_{\Omega}^{}{div}\left( \frac{\mathbf{r}}{\varphi^{2}(x,y,z)} \right)dV(\Omega\text{是}\Sigma\text{所围成的区域}) \\
 & = \iiint_{\Omega}^{}\frac{5}{\varphi^{2}(x,y,z)}dV = 5\iiint_{\Omega}^{}\left( \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} \right)dV
\end{aligned}$$

作坐标变换： $x = au,y = bv,z = cw$ ，记 $\Omega'$ ： $u^{2} + v^{2} + w^{2} \leq 1$ ，再利用对称性可得

$$\begin{matrix}
5\iiint_{\Omega}^{}\left( \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} \right)dV = 5abc\iiint_{\Omega'}^{}\left( \frac{u^{2}}{a^{2}} + \frac{v^{2}}{b^{2}} + \frac{w^{2}}{c^{2}} \right)dudvdw \\
 = 5abc\left( \frac{1}{a^{2}}\iiint_{\Omega'}^{}u^{2}dudvdw + \frac{1}{b^{2}}\iiint_{\Omega'}^{}v^{2}dudvdw + \frac{1}{c^{2}}\iiint_{\Omega'}^{}w^{2}dudvdw \right) \\
 = 5abc\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\iiint_{\Omega'}^{}u^{2}dudvdw \\
 = \frac{5}{3}abc\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\iiint_{\Omega'}^{}(u^{2} + v^{2} + w^{2})dudvdw \\
 = \frac{5}{3}abc\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\int_{0}^{2\pi}d\varphi\int_{0}^{\pi}d\theta\int_{0}^{1}r^{2} \cdot r^{2}\sin\theta dr \\
 = \frac{4}{3}abc\pi\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)
\end{matrix}$$

七、证明 $A,B$ 均是正定阵，故存在可逆阵 $P$ ，使得 $P^{T}AP = I$ ，而 $P^{T}BP$ 仍是正定阵，对 $P^{T}BP$ ，存在正交阵 $R$ ，使

而

$$\begin{matrix}
\mathbf{R}^{T}(\mathbf{P}^{T}\mathbf{B}\mathbf{P})\mathbf{R} = diag(b_{1},b_{2},\ldots,b_{n}) \triangleq \Lambda(b_{i} > 0,i = 1,2,\ldots,n) \\
\mathbf{R}^{T}(\mathbf{P}^{T}\mathbf{A}\mathbf{P})\mathbf{R} = \mathbf{R}^{T}\mathbf{I}\mathbf{R} = \mathbf{I}
\end{matrix}$$

记 $PR = Q$ ，则有

$$\mathbf{Q}^{T}\mathbf{BQ} = \mathbf{\Lambda},\quad\mathbf{Q}^{T}\mathbf{AQ} = \mathbf{I}$$

可得

$$\mathbf{Q}^{T}(\mathbf{A} + \mathbf{B})\mathbf{Q} = \mathbf{Q}^{T}\mathbf{AQ} + \mathbf{Q}^{T}\mathbf{BQ} = \mathbf{\Lambda} + \mathbf{I}$$

②式两边取行列式，并缩小，得

$$\left| \mathbf{Q}^{T}(\mathbf{A} + \mathbf{B})\mathbf{Q} \right| = \left| \mathbf{Q} \right|^{2}|\mathbf{A} + \mathbf{B}| = |\mathbf{\Lambda} + \mathbf{I}| = \prod_{i = 1}^{n}\left( 1 + b_{i} \right) \geq 1 + \prod_{i = 1}^{n}b_{i} = |\mathbf{I}| + |\mathbf{\Lambda}|$$

由①两边取行列式得： $|\mathbf{A}| = |\mathbf{Q}|^{2}|\mathbf{B}|$ ， $|\mathbf{I}| = |\mathbf{Q}|^{2}|\mathbf{A}|$

所以

$$\left| \mathbf{Q} \right|^{2}\left| \mathbf{A} + \mathbf{B} \right| \geq \left| \mathbf{I} \right| + \left| \mathbf{\Lambda} \right| = \left| \mathbf{Q} \right|^{2}(\left| \mathbf{A} \right| + \left| \mathbf{B} \right|) \Rightarrow \left| \mathbf{A} + \mathbf{B} \right| \geq \left| \mathbf{A} \right| + \left| \mathbf{B} \right|$$

## 试题八 解答

一、解 1. 令 $u = \sqrt{\frac{(1 + x)\sqrt{x}}{e^{x - 1}}}$ ， $v = \arcsin\frac{1 - x}{\sqrt{1 + x^{2}}}$ ，则

$$\ln u = \frac{1}{2}\left\lbrack \ln(1 + x) + \frac{1}{2}\ln x - (x - 1) \right\rbrack$$

$$\frac{u'}{u} = \frac{1}{2}\left( \frac{1}{1 + x} + \frac{1}{2x} - 1 \right),\quad u'|_{x = 1} = \frac{1}{2}\left( \frac{1}{1 + x} + \frac{1}{2x} - 1 \right)u|_{x = 1} = 0$$

而

$$\left. \ v' \right|_{x = 1} = \lim_{x \rightarrow 1}\frac{\arcsin\frac{1 - x}{\sqrt{1 + x^{2}}} - 0}{x - 1} = - \lim_{x \rightarrow 1}\frac{1}{\sqrt{1 + x^{2}}} = - \frac{1}{\sqrt{2}}$$

所以

$$f'(1) = \left( u' + v' \right)|_{x = 1} = - \frac{1}{\sqrt{2}}$$

2.  解 $f(x) = \lim_{t \rightarrow \infty}t^{2}\sin\frac{x}{t} \cdot \left\lbrack g\left( 2x + \frac{1}{t} \right) - g(2x) \right\rbrack = \lim_{t \rightarrow \infty}\frac{\sin\frac{x}{t}}{\frac{x}{t}} \cdot x \cdot \frac{g\left( 2x + \frac{1}{t} \right) - g(2x)}{\frac{1}{t}} = xg'(2x)$

于是

$$\begin{aligned}
\int_{0}^{1}f(x)dx & = \int_{0}^{1}xg'(2x)dy\overset{2x = t}{=}\int_{0}^{2}\frac{t}{2}g'(t)\frac{1}{2}dt = \frac{1}{4}\int_{0}^{2}xdg(x) \\
 & = \frac{1}{4}\left\lbrack xg(x)|_{0}^{2} - \int_{0}^{2}g(x)dx \right\rbrack = \frac{1}{4}\left\lbrack x \cdot \frac{1}{1 + x} - \ln(x + 1) \right\rbrack|_{0}^{2} = \frac{1}{4}\left\lbrack \frac{2}{3} - \ln 3 \right\rbrack
\end{aligned}$$

3.  $y' = \frac{1}{2\sqrt{x}}$ ， $y'' = \frac{1}{4\sqrt{x^{3}}}$ ，曲率半径

$$\rho = \frac{1}{\kappa} = \frac{\left( 1 + y^{'2} \right)^{3/2}}{|y^{''}|} = \frac{1}{2}(4x + 1)^{3/2}$$

弧长

$$s = \widehat{AM} = \int_{1}^{x}\sqrt{1 + y^{'2}}dx = \int_{1}^{x}\sqrt{1 + \frac{1}{4t}}dt$$

$$\left. \ \frac{d\rho}{ds} \right|_{x = 1} = \left( \frac{d\rho}{dx}/\frac{ds}{dx} \right)|_{x = 1} = 6\sqrt{x}|_{x = 1} = 6$$

4.  $f(x) = - \left( \frac{1}{x} \right)'$ ，而

$$\frac{1}{x} = \frac{1}{3\left( 1 + \frac{x - 3}{3} \right)} = \frac{1}{3}\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{3^{n}}(x - 3)^{n},|x - 3| < 3$$

所以

$$f(x) = - \left( \frac{1}{x} \right)' = \sum_{n = 1}^{\infty}\frac{( - 1)^{n + 1}n}{3^{n + 1}}(x - 3)^{n - 1},|x - 3| < 3$$

5.  由 $\sum_{k = 1}^{5}a_{ik}A_{jk} = \left\{ \begin{matrix}
    D_{5}, & i = j \\
    0, & i \neq j
    \end{matrix} \right.\$ , 知

$(A_{41} + A_{42} + A_{43}) + 2(A_{44} + A_{45}) = D_{5} = 27$ ，即 $S_{1} + 2S_{2} = 27$

又 $2(A_{41} + A_{42} + A_{43}) + (A_{44} + A_{45}) = \begin{vmatrix}
1 & 2 & 3 & 4 & 5 \\
2 & 2 & 2 & 1 & 1 \\
3 & 1 & 2 & 4 & 5 \\
2 & 2 & 2 & 1 & 1 \\
4 & 3 & 1 & 5 & 0
\end{vmatrix} = 0$ ，即 $2S_{1} + S_{2} = 0$

联立两方程得 $\left\{ \begin{matrix}
S_{1} + 2S_{2} = 27 \\
2S_{1} + S_{2} = 0
\end{matrix} \right.\$ ，解之得 $S_{1} = - 9$ ， $S_{2} = 18$ 。

## 二、解（1）当 $x > 0$ 时

$$f(x) = \frac{1}{x}\lim_{n \rightarrow \infty}\left\lbrack \left( \sum_{k = 0}^{n - 1}\cos\frac{k}{n}x \right) \cdot \frac{x}{n} \right\rbrack = \frac{1}{x}\int_{0}^{x}\cos xdx = \frac{1}{x}\sin x|_{0}^{x} = \frac{\sin x}{x}$$

而

$$f(0) = \lim_{n \rightarrow \infty}\left\lbrack 1 + \frac{1}{n!}\left( \int_{0}^{1}\sqrt{x^{5} + x^{3} + 1}dx \right)^{n} \right\rbrack$$

记 $\int_{0}^{1}\sqrt{x^{5} + x^{3} + 1}dx = a$ ，显然 $1 < a < \sqrt{3}$ 。考虑级数 $\sum_{n = 1}^{\infty}\frac{a^{n}}{n!}$ ，因为

$$\frac{b_{n + 1}}{b_{n}} = \frac{a^{n + 1}}{(n + 1)!} \cdot \frac{n!}{a^{n}} = \frac{a}{n + 1} \rightarrow 0\quad(n \rightarrow \infty)$$

这里 $b_{n} = \frac{a^{n}}{n!}$ 。据此值判别法得级数 $\sum_{n = 1}^{\infty}\frac{a^{n}}{n!}$ 收敛，由级数收敛的必要条件得

$$\lim_{n \rightarrow \infty}\frac{1}{n!}\left( \int_{0}^{1}\sqrt{x^{5} + x^{3} + 1}dx \right)^{n} = 0$$

所以 $f(0) = 1$ .

当 $x < 0$ 时， $f(x) = f( - x) = \frac{\sin( - x)}{- x} = \frac{\sin x}{x}$ .

故

$$\begin{aligned}
f'(0) & = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} = \lim_{x \rightarrow 0}\frac{\frac{\sin x}{x} - 1}{x} = \lim_{x \rightarrow 0}\frac{\sin x - x}{x^{2}} \\
 & = \lim_{x \rightarrow 0}\frac{\cos x - 1}{2x} = \lim_{x \rightarrow 0}\frac{- \sin x}{2} = 0
\end{aligned}$$

（2）由（1）知， $x = 0$ 是 $f(x)$ 的驻点.当 $0 < x \leq \pi$ 时， $f'(x) = \frac{x\cos x - \sin x}{x^{2}}.$

令 $g(x) = x\cos x - \sin x$ ，则 $g'(x) = - x\sin x \leq 0$ 且仅当 $x = \pi$ 时 $g'(x) = 0$ ，所以 $g(x)$ 严格递减，$g(x) < g(0) = 0$ ，所以 $f'(x) < 0$ ， $f(x)$ 严格递减；而 $f(x)$ 为偶函数， $- \pi \leq x < 0$ 时 $f(x)$ 严格递增。所以 $f(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上的最大值为 $f(0) = 1$ 。

## 三、解

$$\ln\varphi(x) = x\ln x + (1 - x)\ln(1 - x)$$

$$\lim_{x \rightarrow 0^{+}}\ln\varphi(x) = \lim_{x \rightarrow 0^{+}}\frac{\ln x}{\frac{1}{x}} + \lim_{x \rightarrow 0^{+}}(1 - x)\ln(1 - x) = \lim_{x \rightarrow 0^{+}}\frac{\frac{1}{x}}{- \frac{1}{x^{2}}} + 0 = 0$$

故 $\lim_{x \rightarrow 0^{+}}\varphi(x) = 1$ ；同理可求得 $\lim_{x \rightarrow 1^{-}}\varphi(x) = 1$

补充 $\varphi(x)$ 在 $x = 0$ 与 $x = 1$ 处定义，令 $\varphi(0) = \varphi(0 + 0) = 1,\varphi(1) = \varphi(1 - 0) = 1$ ，于是 $\varphi(x)$ 成为\[0,1\]上的连续函数.

在（\*）式两边求导数，得

$$\lbrack\ln\varphi(x)\rbrack' = \frac{1}{\varphi(x)}\varphi'(x) = \ln\frac{x}{1 - x} \Rightarrow \varphi'(x) = \varphi(x)\ln\frac{x}{1 - x}$$

由 $\varphi'(x) = 0$ ，得 $x = \frac{1}{2}$ ，当 0\<x\< $\frac{1}{2}$ 时， $\varphi'(x) < 0$ ；当 $\frac{1}{2} < x < 1$ 时， $\varphi'(x) > 0$ .
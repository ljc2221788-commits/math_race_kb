chars=11684 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 C 模拟试题（十套） | part=6/11
$$\text{ 原式 } = \frac{19}{3}\pi + 2\pi = \frac{25}{3}\pi$$

5.  由已知有 $AA^{T} = I,B^{T}B = I \Rightarrow |A|^{2} = 1$ . 又 $|A| + |B| = 0 \Rightarrow |B| = - |A|$

所以 $|\mathbf{A} + \mathbf{B}| = |{\mathbf{A}\mathbf{A}}^{T}(\mathbf{A} + \mathbf{B})\mathbf{B}^{T}\mathbf{B}| = |\mathbf{A}||\mathbf{A}^{T}(\mathbf{A} + \mathbf{B})\mathbf{B}^{T}||\mathbf{B}| = - |\mathbf{A}|^{2}|\mathbf{B}^{T} + \mathbf{A}^{T}| = - |(A + B)^{T}| = - |A + B|$ 由此得 $2|A + B| = 0 \Rightarrow |A + B| = 0$

二、解 （1）由题意，得 $f(x) = \min|x - 2k|,(k = 0,1,2,\cdots)$ .

首先 $f(x)$ 以 2 为周期：对 $\lbrack 0, + \infty)$ 内任意 x 有

$$f(x + 2) = \min|(x + 2) - 2k| = \min|x - 2(k - 1)| = f(x),(k = 1,2,\ldots)$$

故 $f(x)$ 是以 2 为周期的函数.

即只需证明 $f(x)$ 在一个周期区间 $\lbrack 0,2\rbrack$ 上连续.

由于

$$f(x) = \min|x - 2k| = \left\{ \begin{matrix}
x, & 0 \leq x < 1,(k = 0) \\
2 - x, & 1 \leq x \leq 2,(k = 1)
\end{matrix} \right.\ $$

$\lim_{x \rightarrow 1^{-}}f(x) = \lim_{x \rightarrow 1^{-}}x = 1,\quad\lim_{x \rightarrow 1^{+}}f(x) = \lim_{x \rightarrow 1^{-}}(2 - x) = 1$ ，即 $\lim_{x \rightarrow 1^{-}}f(x) = \lim_{x \rightarrow 1^{+}}f(x) = f(1) = 1.$

所以 $f(x)$ 在 x=1 处连续，从而在 $\lbrack 0,2)$ 内连续；

在x=2处，有

$$\lim_{x \rightarrow 2^{-}}f(x) = \lim_{x \rightarrow 2^{-}}(2 - x) = 0 = f(2),\quad\lim_{x \rightarrow 2^{+}}f(x) = \lim_{x \rightarrow 0^{+}}x = 0$$

所以 $f(x)$ 在 x=2 处连续，从而在 $\lbrack 0,2\rbrack$ 上连续。即 $f(x)$ 以 2 为周期，从而在 $\lbrack 0, + \infty)$ 内连续。

(2) 因 $f(x)$ 的周期为 2，且

$$\int_{0}^{1}f(nx)dx\overset{nx = t}{=}\frac{1}{n}\int_{0}^{n}f(t)dt$$

若 $n = 2k(k = 1,2,\cdots)$ ，有

$$\int_{0}^{1}f(nx)dx = \frac{1}{n}\int_{0}^{n}f(t)dt = \frac{1}{2k}\int_{0}^{2k}f(t)dt = \frac{k}{2k}\int_{0.}^{2}f(t)dt = \frac{1}{2}\left\lbrack \int_{0.}^{1}tdt + \int_{1.}^{2}(2 - t)dt \right\rbrack = \frac{1}{2}$$

若 $n = 2k + 1(k = 0,1,2,\cdots)$ ，有

$$\begin{aligned}
\int_{0}^{1}f(nx)dx & = \frac{1}{n}\int_{0}^{n}f(t)dt = \frac{1}{2k + 1}\int_{0}^{2k + 1}f(t)dt = \frac{1}{2k + 1}\left\lbrack \int_{0}^{2k}f(t)dt + \int_{0}^{1}f(t)dt \right\rbrack \\
 & = \frac{1}{2k + 1}\left\lbrack k\int_{0}^{2}f(t)dt + \frac{1}{2} \right\rbrack = \frac{1}{2k + 1}\left( k + \frac{1}{2} \right) = \frac{1}{2}
\end{aligned}$$

故不论 n 为奇或偶，皆有 $\int_{0}^{1}f(nx)dx = \frac{1}{2}$ .

三、解 由于在 $(0, + \infty)$ 上自然对数函数 $\ln x$ 以及二次幂函数 $x^{2}$ 都是严格单调增加的，因此比较 $(\sqrt{n})^{\sqrt{n + 1}}$ 与 $(\sqrt{n + 1})^{\sqrt{n}}$ 的大小就等价于比较 $(n + 1)\ln^{2}n$ 与 $n\ln^{2}(n + 1)$ 的大小. 将其作差得 $n\ln^{2}(n + 1) - (n + 1)\ln^{2}n = n(n + 1)\left\lbrack \frac{\ln^{2}(n + 1)}{n + 1} - \frac{\ln^{2}n}{n} \right\rbrack.$

考虑函数 $f(x) = \frac{\ln^{2}x}{x}(x \geq 9)$ ，则 $f'(x) = \frac{(2 - \ln x)\ln x}{x^{2}} < 0$ ，所以 $f(x)$ 严格单调减小.

于是

$$n\ln^{2}(n + 1) - (n + 1)\ln^{2}n < 0,\text{即}n\ln^{2}(n + 1) < (n + 1)\ln^{2}n$$

不等式两边开方得

$$\sqrt{n}\ln(n + 1) < \sqrt{n + 1}\ln n$$

两边同乘 $\frac{1}{2}$ ，并去掉对数符号得

综上所述，当 $n > 8$ 时，有

$$\begin{matrix}
(\sqrt{n + 1})^{\sqrt{n}} < (\sqrt{n})^{\sqrt{n + 1}} \\
(\sqrt{n + 1})^{\sqrt{n}} < (\sqrt{n})^{\sqrt{n + 1}}
\end{matrix}$$

四、解 若 $\max(p,q) > 1$ ，作分部积分

$$\begin{aligned}
\int_{\pi}^{+ \infty}\frac{x\cos x}{x^{p} + x^{q}}dx & = - \left. \ \frac{x\sin x}{x^{p} + x^{q}} \right|_{\pi}^{+ \infty} + \int_{\pi}^{+ \infty}\frac{(1 - p)x^{p} + (1 - q)x^{q}}{\left( x^{p} + x^{q} \right)^{2}}\sin xdx \\
 & = \int_{\pi}^{+ \infty}\frac{(1 - p)x^{p} + (1 - q)x^{q}}{\left( x^{p} + x^{q} \right)^{2}}\sin xdx
\end{aligned}$$

不妨设 $\max(p,q) = p > 1$ ，则当 $x$ 充分大时，有

$$\left| \frac{(1 - p)x^{p} + (1 - q)x^{q}}{\left( x^{p} + x^{q} \right)^{2}}\sin x \right| \leq \frac{2(p - 1)x^{p}}{\left( x^{p} \right)^{2}} = \frac{2(p - 1)}{x^{p}}$$

而 $\int_{\pi}^{+ \infty}\frac{1}{x^{p}}dx$ 收敛，所以 $\int_{\pi}^{+ \infty}\frac{(1 - p)x^{p} + (1 - q)x^{q}}{(x^{p} + x^{q})^{2}}\sin xdx$ 收敛，即 $\int_{\pi}^{+ \infty}\frac{x\cos x}{x^{p} + x^{q}}dx$ 收敛.

若 $\max(p,q) \leq 1$ ，则恒有 $\left( \frac{x}{x^{p} + x^{q}} \right)' \geq 0$ ，故函数 $\frac{x}{x^{p} + x^{q}}$ 在 $x \geq \pi$ 上是递增的.于是， $\forall$ 正整数 $n$ ，有

$$\int_{2n\pi}^{2n\pi + \frac{\pi}{4}}\frac{x\cos x}{x^{p} + x^{q}}dx > \frac{\sqrt{2}}{2}\int_{2n\pi}^{2n\pi + \frac{\pi}{4}}\frac{x}{x^{p} + x^{q}}dx > \frac{\sqrt{2}}{2} \cdot \frac{\pi}{\pi^{p} + \pi^{q}} \cdot \frac{\pi}{4} = \text{常数} > 0,$$

故不满足 Cauchy 收敛准则，因此 $\int_{\pi}^{+ \infty}\frac{x\cos x}{x^{p} + x^{q}}\, dx$ 发散.

注：当 $\max(p,q) > 1$ ，也可用狄利克雷判别法，证明如下：

当 $x$ 充分大时， $\left( \frac{x}{x^{p} + x^{q}} \right)'$ $< 0$ ，从而当 $x$ 充分大时，函数 $\frac{x}{x^{p} + x^{q}}$ 是递减的，且有 $\lim_{x \rightarrow + \infty}\frac{x}{x^{p} + x^{q}} = 0$ .又因 $\left| \int_{\pi}^{A}\cos xdx \right| = |\sin A| \leq 1$ （对任何 $A > \pi$ )，故 $\int_{\pi}^{+ \infty}\frac{x\cos x}{x^{p} + x^{q}}dx$ 收敛.

五、解 令 $y = 0$ 得曲线与 $x$ 轴的两个交点为 $O(0,0)$ ， $A(t,0)$ 。因 $y' = t - 2x$ ，故在 $A$ 点处的切线方程为 $y = - t(x - t)$ 。令 $x = 0$ 得 $y = t^{2}$ ，即 $B$ 点坐标为 $(0,t^{2})$ 。

加直线段 $L_{1}:\overline{BO},L_{2}:\overline{OA}$ ，设 $L:\overline{AB}$ ，三线段所围成的平面区域为 D，

$$I = \int_{L + L_{1} + L_{2}}^{} - \int_{L_{1}}^{} - \int_{L_{2}}^{} = \iint_{D}^{}2dxdy - \int_{t^{2}}^{0}dy - \int_{0}^{t}dx = t^{3} + t^{2} - t\quad(t > 0)$$

$I'(t) = 3t^{2} + 2t - 1 = 0$ ，解得 $t = 1/3$ ， $I''(t) = 6t + 2$ ， $I''(1/3) = 4 > 0$ 。

故当 $t = \frac{1}{3}$ 时， $I(t)$ 取极小值，因函数仅一个驻点，因此该极小值也是它的最小值.

六、解（1）通过原点的抛射线方程为 $y = x\tan\alpha - \frac{gx^{2}}{2V_{0}^{2}\cos^{2}\alpha}$

第 $k + 1$ 个抛射线是球在点 $(x_{k},0)$ 处弹射出去的轨迹，其初速度为 $V_{k}$ ，倾角为 $\alpha$ ，其运动方程是

$$y = \left( x - x_{k} \right)\tan\alpha - \frac{g\left( x - x_{k} \right)^{2}}{2V_{k}^{2}\cos^{2}\alpha}$$

球的水平射程为 $\frac{V_{k}^{2}\sin 2\alpha}{g}$ ，抛射线还与x轴交在点 $x = x_{k + 1} = x_{k} + \frac{V_{k}^{2}\sin 2\alpha}{g}$ 处.

记常数 $\frac{\sin 2\alpha}{g}$ 为 $C$ ，则

$$\begin{matrix}
x_{1} = x_{0} + CV_{0}^{2} = CV_{0}^{2} \\
x_{2} = x_{1} + CV_{1}^{2} = C(V_{0}^{2} + V_{1}^{2}) \\
 \vdots \\
x_{n} = C(V_{0}^{2} + V_{1}^{2} + V_{2}^{2} + \ldots + V_{n - 1}^{2})
\end{matrix}$$

由 $V_{k} = \sqrt{\frac{2k - 1}{2(2k + 1)}}V_{k - 1}$ ，得

$$V_{1} = \sqrt{\frac{1}{2.3}}V_{0},\quad V_{2} = \sqrt{\frac{1}{2^{2} \cdot 5}}V_{0},\quad V_{3} = \sqrt{\frac{1}{2^{3} \cdot 7}}V_{0},\ldots,V_{n - 1} = \sqrt{\frac{1}{2^{n - 1}(2n - 1)}}V_{0}$$

所以

$$x_{n} = CV_{0}^{2}\left( 1 + \frac{1}{2 \cdot 3} + \frac{1}{2^{2} \cdot 5} + \frac{1}{2^{3} \cdot 7} + \ldots + \frac{1}{2^{n - 1}(2n - 1)} \right) = CV_{0}^{2}\sum_{k = 1}^{n}\frac{1}{2^{k - 1}(2k - 1)}$$

（2）作幂级数 $\sum_{k = 1}^{\infty}\frac{x^{2k - 1}}{2k - 1}$ ，易知该级数的收敛半径为1.利用逐项微分性质

$$\left( \sum_{k = 1}^{\infty}\frac{x^{2k - 1}}{2k - 1} \right)' = \sum_{k = 1}^{\infty}\left( \frac{x^{2k - 1}}{2k - 1} \right)' = \sum_{k = 1}^{\infty}x^{2k - 2} = \frac{1}{1 - x^{2}}$$

则

$$\sum_{k = 1}^{\infty}\frac{x^{2k - 1}}{2k - 1} = \int_{0}^{x}\frac{dx}{1 - x^{2}} = \frac{1}{2}\ln\left| \frac{1 + x}{1 - x} \right|$$

$$\text{取}x = \frac{1}{\sqrt{2}},\text{得}\sum_{k = 1}^{\infty}\frac{1}{2^{k - 1}(2k - 1)} \cdot \frac{1}{\sqrt{2}} = \frac{1}{2}\ln\frac{1 + \frac{1}{\sqrt{2}}}{1 - \frac{1}{\sqrt{2}}} = \ln(\sqrt{2} + 1)$$

所以

$$\lim_{n \rightarrow \infty}x_{n} = CV_{0}^{2}\sum_{k = 1}^{\infty}\frac{1}{2^{k - 1}(2k - 1)} = \frac{\sqrt{2}V_{0}^{2}\sin 2\alpha}{g}\ln(\sqrt{2} + 1)$$

七、证明 由非齐次线性方程组解的结构知， $S = \{ x \mid Ax = b\}$ 中任一向量均可表示为

$$\mathbf{x} = \mathbf{x}_{0} + k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + \ldots + k_{n - r}\mathbf{\alpha}_{n - r}$$

其中 $x_{0}$ 是非齐次线性方程组的一个特解， $\alpha_{1},\alpha_{2},\cdots,\alpha_{n - r}$ 是 Ax=o 的一个基础解系. 这说明 S 可由向量组 $x_{0},\alpha_{1},\alpha_{2},\cdots,\alpha_{n - r}$ 线性表出，所以

$$r(\mathbf{S}) \leq n - r + 1.$$

另一方面，易知 $x_{0},x_{0} + \alpha_{1},x_{0} + \alpha_{2},\cdots,x_{0} + \alpha_{n - r}$ 是 Ax = b 的解，即它们都是 S 中的元素，下面证明它们是线性无关的.

设有

$$k_{0}\mathbf{x}_{0} + k_{1}(\mathbf{x}_{0} + \mathbf{\alpha}_{1}) + k_{2}(\mathbf{x}_{0} + \mathbf{\alpha}_{2}) + \ldots + k_{n - r}(\mathbf{x}_{0} + \mathbf{\alpha}_{n - r}) = \mathbf{o}$$

整理后得

$$(k_{0} + k_{1} + k_{2} + \ldots + k_{n - r})\mathbf{x}_{0} + k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + \ldots + k_{n - r}\mathbf{\alpha}_{n - r} = \mathbf{o}$$

等式两端左乘 $A$ ，得

$$\left( k_{0} + k_{1} + k_{2} + \ldots + k_{n - r} \right)A\mathbf{x}_{0} + k_{1}A\mathbf{\alpha}_{1} + k_{2}A\mathbf{\alpha}_{2} + \ldots + k_{n - r}A\mathbf{\alpha}_{n - r} = \mathbf{o}$$

代入 $Ax_{0} = b$ 与 $A\alpha_{i} = o(i = 1,2,\cdots,n - r)$ ，得到

由 $b \neq o$ ，知

代入②式，得

$$\begin{matrix}
(k_{0} + k_{1} + k_{2} + \ldots + k_{n - r})\mathbf{b} = \mathbf{o} \\
k_{0} + k_{1} + k_{2} + \ldots + k_{n - r} = 0 \\
k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + \ldots + k_{n - r}\mathbf{\alpha}_{n - r} = \mathbf{o}
\end{matrix}$$

由 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n - r}$ 线性无关即知 $k_{1} = k_{2} = \cdots = k_{n - r} = 0$ ，代入③式得到 $k_{0} = 0$ 。因此

$$k_{0} = k_{1} = k_{2} = \ldots = k_{n - r} = 0$$

所以 $x_{0},x_{0} + \alpha_{1},x_{0} + \alpha_{2},\cdots,x_{0} + \alpha_{n - r}$ 线性无关. 这说明 S 中能找到 $n - r + 1$ 个线性无关的向量，故

结合①式得到 $r(\mathbf{S}) = n - r + 1$ .

$$r(S) \geq n - r + 1$$

## 试题六 解答

$$\begin{aligned}
\text{一、解} & 1.\text{因为}\lim_{x \rightarrow + \infty}\lbrack(x^{5} + 7x^{4} + 3)^{a} - x\rbrack = \lim_{x \rightarrow + \infty}\left\lbrack x^{5a}\left( 1 + \frac{7}{x} + \frac{3}{x^{5}} \right)^{a} - x \right\rbrack \\
 & = \lim_{x \rightarrow + \infty}x \cdot \left\lbrack x^{5a - 1}\left( 1 + \frac{7}{x} + \frac{3}{x^{5}} \right)^{a} - 1 \right\rbrack = b \neq 0
\end{aligned}$$

所以， $5a - 1 = 0,$ 得 $a = \frac{1}{5}$ ；从而有

$$b = \lim_{x \rightarrow + \infty}x \cdot \left\lbrack \left( 1 + \frac{7}{x} + \frac{3}{x^{5}} \right)^{\frac{1}{5}} - 1 \right\rbrack = \lim_{x \rightarrow + \infty}x \cdot \frac{1}{5}\left( \frac{7}{x} + \frac{3}{x^{5}} \right) = \frac{7}{5}$$

即得： $a = \frac{1}{5}$ ， $b = \frac{7}{5}$ .

2.  由已知，得 $\int\frac{1}{y}dx = \frac{- 1}{\int ydx}$ ，等式两边对 $x$ 求导得

$$\frac{1}{y} = \left\lbrack \frac{- 1}{\int ydx} \right\rbrack' = \frac{y}{(\int ydx)^{2}} \Rightarrow \int ydx = \pm y$$

再对 $x$ 求导得， $\frac{dy}{dx} = \pm y$ ，分离变量，两边积分，再由已知条件得 $y = e^{- x}$

3.  由已知 $\lim_{\begin{matrix}
    x \rightarrow 0 \\
    y \rightarrow 0
    \end{matrix}}\frac{f(x,y) - xy^{2}}{x^{2} + y^{2}} = 1$ ，则必有 $\lim_{\begin{matrix}
    x \rightarrow 0 \\
    y \rightarrow 0
    \end{matrix}}f(x,y) = 0$ ，由于 $f(x,y)$ 在(0,0)点处连续，所以 $f(0,0) = 0$ .记 $\rho = \sqrt{x^{2} + y^{2}}$ ，则在(0,0)点充分小的邻域内，有

$$\begin{matrix}
\frac{f(x,y) - xy^{2}}{x^{2} + y^{2}} = 1 + \alpha(\rho),\quad\lim_{\rho \rightarrow 0}\alpha(\rho) = 0 \\
f(x,y) = x^{2} + (x + 1)y^{2} + o(\rho^{2}) \geq 0
\end{matrix}$$

所以 $f(x,y)$ 在点 $(0,0)$ 处取得极小值 0.

4.  令 $u = y - x,v = y + x$ ，则 $x = \frac{v - u}{2},y = \frac{v + u}{2}$ . 在该变换下直线 $x = 0,y = 0,x + y = 2$ 分别变为 $u = v,u = - v,v = 2$ . （如附图3.3所示）

记变换后的区域为 $D'$ ，则有 $D'$ ： $\left\{ \begin{aligned}
 - v & \leq u \leq v \\
0 & \leq v \leq 2
\end{aligned} \right.\$ 。又 $J = \frac{\partial(x,y)}{\partial(u,v)} = \left| \begin{matrix}
 - \frac{1}{2} & \quad\frac{1}{2} \\
\frac{1}{2} & \quad\frac{1}{2}
\end{matrix} \right| = - \frac{1}{2},$

所以

$$\iint_{D}^{}e^{\frac{y - x}{y + x}}dxdy = \iint_{D'}^{}e^{\frac{u}{v}}\left| - \frac{1}{2} \right|dudv = \frac{1}{2}\int_{0}^{2}dv\int_{- v}^{v}e^{\frac{u}{v}}du = \frac{1}{2}\int_{0}^{2}(e - e^{- 1})vdv = e - e^{- 1}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId47.jpg){width="6.0in" height="2.5480938320209976in"}

附图3.3

5.  设 $(\mathbf{\alpha}_{1},\mathbf{\alpha}_{2},\mathbf{\alpha}_{3},\mathbf{\alpha}_{4})\begin{pmatrix}
    x_{1} \\
    x_{2} \\
    x_{3} \\
    x_{4}
    \end{pmatrix} = \mathbf{\beta} = \mathbf{\alpha}_{1} + \mathbf{\alpha}_{2} + \mathbf{\alpha}_{3} + \mathbf{\alpha}_{4}$ ，即

$$x_{1}\mathbf{\alpha}_{1} + x_{2}\mathbf{\alpha}_{2} + x_{3}\mathbf{\alpha}_{3} + x_{4}\mathbf{\alpha}_{4} = \mathbf{\alpha}_{1} + \mathbf{\alpha}_{2} + \mathbf{\alpha}_{3} + \mathbf{\alpha}_{4}$$
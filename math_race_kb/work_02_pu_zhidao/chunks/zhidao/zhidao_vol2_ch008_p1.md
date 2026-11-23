chars=11615 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 非数学类模拟试题 3 参考解答 | part=1/2
<!-- src_book=《大学数学竞赛指导》 | volume=vol2 | chapter=# 非数学类模拟试题 3 参考解答 -->
# 非数学类模拟试题 3 参考解答

## 一、(每小题8分,共16分)

1.  解 将函数 $f(x)$ 展开成5阶麦克劳林公式：

$$\begin{aligned}
f(x) & = e^{\frac{x}{1 + x}} = 1 + \frac{x}{1 + x} + \frac{1}{2!}\left( \frac{x}{1 + x} \right)^{2} + \ldots + \frac{1}{5!}\left( \frac{x}{1 + x} \right)^{5} + o(x^{5}) \\
 & = 1 + x(1 - x + x^{2} - x^{3} + x^{4} + o(x^{4})) \\
 & \quad + \frac{x^{2}}{2!}(1 - x + x^{2} - x^{3} + o(x^{3}))^{2} \\
 & \quad + \frac{x^{3}}{3!}(1 - x + x^{2} + o(x^{2}))^{3} + \frac{x^{4}}{4!}(1 - x + o(x))^{4} \\
 & \quad + \frac{x^{5}}{5!}(1 + o(x))^{5} + o(x^{5}),
\end{aligned}$$

这个展开式中 $x^{5}$ 的系数为：

$$a_{5} = 1 + \frac{1}{2!} \cdot ( - 4) + \frac{1}{3!} \cdot 6 + \frac{1}{4!} \cdot ( - 4) + \frac{1}{5!} \cdot 1 = - \frac{19}{120},$$

所以，

$$a_{5} = 1 + \frac{1}{2!} \cdot ( - 4) + \frac{1}{3!} \cdot 6 + \frac{1}{4!} \cdot ( - 4) + \frac{1}{5!} \cdot 1 = - \frac{19}{120},$$

于是， $f^{(5)}(0) = 5!$ $a_{5} = - 19.$

2.  证

\$\$ \\begin{array}{r l} & {\\int\_ {0} \^ {\\sqrt {2 \\pi}} \\sin x \^ {2} \\mathrm{d} x \\xlongequal {x = t \^ {2}} \\int\_ {0} \^ {2 \\pi} \\frac {\\sin t}{2 \\sqrt {t}} \\mathrm{d} t = \\int\_ {0} \^ {\\pi} \\frac {\\sin t}{2 \\sqrt {t}} \\mathrm{d} t + \\int\_ {\\pi} \^ {2 \\pi} \\frac {\\sin t}{2 \\sqrt {t}} \\mathrm{d} t} \\\\ & {\\qquad = \\int\_ {0} \^ {\\pi} \\frac {\\sin t}{2 \\sqrt {t}} \\mathrm{d} t - \\int\_ {0} \^ {\\pi} \\frac {\\sin t}{2 \\sqrt {t + \\pi}} \\mathrm{d} t} \\\\ & {\\qquad = \\frac {1}{2} \\int\_ {0} \^ {\\pi} \\Big (\\frac {1}{\\sqrt {t}} - \\frac {1}{\\sqrt {t + \\pi}} \\Big) \\sin t \\mathrm{d} t \> 0.} \\end{array} \$\$

## 二、(每小题8分,共16分)

1.  解 立体 $\Omega = \{(x,y,z)|(x,y) \in D,0 \leq z \leq \min\{ xy,1 - x - y\}\}$ , 其中

$$D = \{(x,y) \mid x \geq 0,y \geq 0,x + y \leq 1\}.$$

则

$$V = \int_{0}^{1}dy\int_{0}^{\frac{1 - y}{1 + y}}xydx + \int_{0}^{1}dy\int_{\frac{1 - y}{1 + y}}^{1 - y}(1 - x - y)dx$$

$$= \left( 4\ln 2 - \frac{11}{4} \right) + \left( \frac{25}{6} - 6\ln 2 \right) = \frac{17}{12} - 2\ln 2.$$

## 2. 解 考虑幂级数

$$S(x) = x + \frac{x^{2}}{2} - \frac{x^{3}}{3} - \frac{x^{4}}{4} + \frac{x^{5}}{5} + \frac{x^{6}}{6} - \frac{x^{7}}{7} - \frac{x^{8}}{8} + \ldots,\quad - 1 < x < 1,$$

则

$$\begin{aligned}
S'(x) & = 1 + x - x^{2} - x^{3} + x^{4} + x^{5} - x^{6} - x^{7} + \ldots \\
 & = (1 + x)(1 - x^{2} + x^{4} - x^{6} + \ldots) = \frac{1 + x}{1 + x^{2}},\quad - 1 < x < 1.
\end{aligned}$$

因为 $S(0) = 0$ ，于是

$$S(x) = S(0) + \int_{0}^{x}\frac{1 + t}{1 + t^{2}}dt = \arctan x + \frac{1}{2}\ln(1 + x^{2}),$$

所以， $S(1) = \lim_{x \rightarrow 1^{-}}S(x) = \lim_{x \rightarrow 1^{-}}\left\lbrack \arctan x + \frac{1}{2}\ln(1 + x^{2}) \right\rbrack = \frac{\pi}{4} + \frac{1}{2}\ln 2.$

## 三、(10 分) 解 令

$$x = u + v,\quad y = u - v \Rightarrow x^{2} + xy + y^{2} = 3u^{2} + v^{2},$$

令 $u = \frac{r}{\sqrt{3}}\cos\theta,v = r\sin\theta$ 得圆的参数方程为

$$\left\{ \begin{matrix}
x = \frac{r}{\sqrt{3}}(\cos\theta - \sqrt{3}\sin\theta), & \\
y = \frac{r}{\sqrt{3}}(\cos\theta + \sqrt{3}\sin\theta), & 0 \leq \theta \leq 2\pi,
\end{matrix} \right.\ $$

于是有

$$\begin{aligned}
f(r,t) & = \int_{0}^{2\pi}\frac{2\frac{\sqrt{3}}{3}r^{2}d\theta}{\left\lbrack \frac{2r^{2}}{3}(\cos^{2}\theta + 3\sin^{2}\theta) \right\rbrack^{t}} = \sqrt{3}\left( \frac{2r^{2}}{3} \right)^{1 - t}\int_{0}^{2\pi}\frac{d\theta}{(\cos^{2}\theta + 3\sin^{2}\theta)^{t}} \\
 & = 4\sqrt{3}\left( \frac{2r^{2}}{3} \right)^{1 - t}\int_{0}^{\frac{\pi}{2}}\frac{d\tan\theta}{(1 + 3\tan^{2}\theta)^{t}} = 4\sqrt{3}\left( \frac{2r^{2}}{3} \right)^{1 - t}\int_{0}^{\infty}\frac{dx}{(1 + 3x^{2})^{t}},
\end{aligned}$$

故有

$$\lim_{r \rightarrow \infty}f(r,t) = \left\{ \begin{matrix}
0, & t > 1, \\
2\pi, & t = 1, \\
\infty, & t < 1.
\end{matrix} \right.\ $$

四、(10 分) 证 我们将区域 $\lbrack 0,1\rbrack \times \lbrack 0,1\rbrack$ 分为如下三个子区域：

$$A = \{(x,y):x + y - 3xy \leq 0,0 \leq x,y \leq 1\},$$

$$B = \{(x,y):x + y - 3xy \geq 0,2x + 2y - 3xy \geq 1,0 \leq x,y \leq 1\},$$

$$C = \{(x,y):2x + 2y - 3xy \leq 1,0 \leq x,y \leq 1\},$$

那么，在区域 $A$ 上由

$$x + y - 3xy \leq 0,$$

可得

$$\frac{2}{\sqrt{xy}} \leq \frac{1}{x} + \frac{1}{y} \leq 3,$$

因而，

$$\max\{ xy,x + y - 2xy,1 - x - y + xy\} = xy \geq \frac{4}{9}.$$

类似地，在区域 $C$ 上，

$$\max\{ xy,x + y - 2xy,1 - x - y + xy\} = 1 - x - y + xy \geq \frac{4}{9}.$$

注意到，

$$\begin{aligned}
B & = \left\{ (x,y):0 \leq x \leq \frac{1}{2},\frac{1 - 2x}{2 - 3x} \leq y \leq 1 \right\} \\
 & \cup \left\{ (x,y):\frac{1}{2} \leq x \leq 1,0 \leq y \leq \frac{x}{3x - 1} \right\},
\end{aligned}$$

于是当 $0 \leq x \leq \frac{1}{2}$ 时，

$$\begin{aligned}
 & \max\{ xy,x + y - 2xy,1 - x - y + xy\} \\
 & = x + y - 2xy = x + (1 - 2x)y \geq x + \frac{(1 - 2x)^{2}}{2 - 3x} = \frac{(1 - x)^{2}}{2 - 3x} \\
 & = \frac{1}{9}\left( 2 - 3x + \frac{1}{2 - 3x} + 2 \right) \geq \frac{4}{9}.
\end{aligned}$$

$\frac{1}{2} \leq x \leq 1$ 所对应的情形类似证明.

五、(10 分) 解 由高斯公式得

$$\begin{aligned}
0 & = \iint_{S}^{}xf(x)dydz - xyf(x)dzdx - e^{2x}zdxdy \\
 & = \pm \iiint_{\Omega}^{}\left\lbrack \frac{\partial(xf(x))}{\partial x} + \frac{\partial( - xyf(x))}{\partial y} + \frac{\partial( - e^{2x}z)}{\partial z} \right\rbrack dV,
\end{aligned}$$

其中， $\Omega$ 是由 $S$ 围成的立体，当 $S$ 为外侧时，三重积分前面取正号，否则取负号.

由于 S 是任意封闭曲面, 所以 $\Omega$ 是半空间中的任意立体, 因此在半空间

$x > 0$ 内有

$$\iiint_{\Omega}^{}\left\lbrack \frac{\partial(xf(x))}{\partial x} + \frac{\partial( - xyf(x))}{\partial y} + \frac{\partial( - e^{2x}z)}{\partial z} \right\rbrack dV = 0,$$

即

$$f'(x) + \left( \frac{1}{x} - 1 \right)f(x) = \frac{1}{x}e^{2x},$$

其通解为

$$f(x) = \frac{e^{x}}{x}(C + e^{x}).$$

再利用条件 $\lim_{x \rightarrow 0^{+}}f(x) = 1$ ，即 $\lim_{x \rightarrow 0^{+}}\frac{e^{x}}{x}(C + e^{x}) = 1$ ，于是 $\lim_{x \rightarrow 0^{+}}(C + e^{x}) = 0$ ，故 $C = - 1$

因此，所求函数为

$$f(x) = \frac{e^{x}}{x}(e^{x} - 1),\quad x > 0.$$

六、(10 分) 证

(1) 设 $A = \lbrack a_{ij}\rbrack_{n \times n}$ , $B = \lbrack b_{ij}\rbrack_{n \times n}$ 均为 Markov 矩阵，记 $C = AB = \lbrack c_{ij}\rbrack_{n \times n}$ ，则

$$c_{ij} = \sum_{k = 1}^{n}a_{ik}b_{kj}.$$

又因为 $0 \leq a_{ik},b_{kj} \leq 1, \Rightarrow c_{ij} \geq 0$ ，且 $c_{ij} \leq \sum_{k = 1}^{n}a_{ik} = 1$ . 而

$$\sum_{j = 1}^{n}c_{ij} = \sum_{j = 1}^{n}{\sum_{k = 1}^{n}a_{ik}}b_{kj} = \sum_{k = 1}^{n}a_{ik} \cdot \left( \sum_{j = 1}^{n}b_{kj} \right) = \sum_{k = 1}^{n}a_{ik} \cdot 1 = 1,\quad i = 1,2,\ldots,n.$$

所以 C 为 Markov 矩阵.

(2) 若 $Ax = \lambda x,x = (x_{1},x_{2},\cdots,x_{n})^{T}$ ，且设 $\left| x_{i_{0}} \right| = \max_{1 \leq i \leq n}\left| x_{i} \right| \neq 0$ ，则 $\sum_{j = 1}^{n}a_{i_{0}j}x_{j} = \lambda x_{i_{0}},\quad|\lambda| = \left| \sum_{j = 1}^{n}a_{i_{0}j} \cdot \frac{x_{j}}{x_{i_{0}}} \right| \leq \sum_{j = 1}^{n}a_{i_{0}j} \cdot \frac{\left| x_{j} \right|}{\left| x_{i_{0}} \right|} \leq \sum_{j = 1}^{n}a_{i_{0}j} = 1,$ 所以 $|\lambda| \leq 1.$

(3) 由 $|\lambda I - A| = \left| \begin{matrix}
    \lambda - a_{11} & - a_{12} & \cdots & - a_{1n} \\
     - a_{21} & \lambda - a_{22} & \cdots & - a_{2n} \\
     \vdots & \vdots & & \vdots \\
     - a_{n1} & - a_{n2} & \cdots & \lambda - a_{nn}
    \end{matrix} \right|$ , 将各列加到第 1 列

上，得

$$\begin{aligned}
|\lambda I - A| & = \left| \begin{matrix}
\lambda - \sum_{j = 1}^{n}a_{1j} & - a_{12} & \ldots & - a_{1n} \\
\lambda - \sum_{j = 1}^{n}a_{2j} & \lambda - a_{22} & \ldots & - a_{2n} \\
 \vdots & \vdots & & \vdots \\
\lambda - \sum_{j = 1}^{n}a_{nj} & - a_{n2} & \ldots & \lambda - a_{nn}
\end{matrix} \right| \\
 & = (\lambda - 1) \cdot \left| \begin{matrix}
1 & - a_{12} & \ldots & - a_{1n} \\
1 & \lambda - a_{22} & \ldots & - a_{2n} \\
 \vdots & \vdots & & \vdots \\
1 & - a_{n2} & \ldots & \lambda - a_{nn}
\end{matrix} \right|,
\end{aligned}$$

所以 $\lambda_{1} = 1$ 为 A 的特征值.

七、(10分)证 $x^{T}(Q + xx^{T})x = x^{T}Qx + x^{T}xx^{T}x \geq 0$ ，且等号成立的充要条件是 $\mathbf{x} = \mathbf{0}$ ，故 $Q + xx^{T}$ 正定，则 $(Q + xx^{T})^{- 1}$ 也正定，即 $x^{T}(Q + xx^{T})^{- 1}x \geq$ 0，另对任意 $\mathbf{x} \neq \mathbf{0}$

$$\mathbf{x}^{T}\left( \frac{\mathbf{Q} + {\mathbf{x}\mathbf{x}}^{T}}{\mathbf{x}^{T}\mathbf{x}} - \mathbf{E} \right)\mathbf{x} = \frac{\mathbf{x}^{T}\mathbf{Qx}}{\mathbf{x}^{T}\mathbf{x}} > 0,$$

从而 $\frac{Q + xx^{T}}{x^{T}x} - E$ 正定，因此， $(Q + xx^{T})^{- 1}\left( \frac{Q + xx^{T}}{x^{T}x} - E \right) = \frac{E}{x^{T}x} - (Q + xx^{T})^{- 1}$ 正定，故当 $x \neq 0$ 时， $x^{T}\left( \frac{E}{x^{T}x} - (Q + xx^{T})^{- 1} \right)x > 0$ ，即

$$\mathbf{x}^{T}(\mathbf{Q} + {\mathbf{x}\mathbf{x}}^{T})^{- 1}\mathbf{x} < 1.$$

八、(9 分) 解 用 A 表示红球, B 表示白球, C 表示黑球. 用 $\xi$ 表示 4 个红球都出现时的摸球次数, 则有

$$\begin{aligned}
 & P\{\xi = 4\} = P(AAAA) = \frac{4}{10} \times \frac{3}{9} \times \frac{2}{8} \times \frac{1}{7} = \frac{1}{210}, \\
 & P\{\xi = 5\} = C_{2}^{1}C_{4}^{1}P(AAABA) = C_{2}^{1}C_{4}^{1}\frac{1}{210} \times \frac{3}{6} = \frac{4}{210}, \\
 & P\{\xi = 6\} = C_{2}^{1}C_{5}^{2}P(AAABBA) + C_{5}^{1}C_{4}^{1}P(AAABCA) \\
 & \quad\quad = C_{2}^{1}C_{5}^{2}\frac{1}{210} \times \frac{3}{6} \times \frac{2}{5} + C_{5}^{1}C_{4}^{1}\frac{1}{210} \times \frac{3}{6} \times \frac{3}{5} = \frac{4}{210} + \frac{6}{210} = \frac{10}{210}, \\
 & P\{\xi = 7\} = C_{2}^{1}C_{6}^{2}C_{4}^{1}P(AAABBCA) = C_{2}^{1}C_{6}^{2}C_{4}^{1}\frac{1}{210} \times \frac{3}{6} \times \frac{2}{5} \times \frac{3}{4} = \frac{18}{210}, \\
 & P\{\xi = 8\} = C_{7}^{2}C_{5}^{2}P(AAABBCCA) = C_{7}^{2}C_{5}^{2}\frac{1}{210} \times \frac{3}{6} \times \frac{2}{5} \times \frac{3}{4} \times \frac{2}{3} = \frac{21}{210},
\end{aligned}$$

故4个红球都出现的概率为

$$\frac{1}{210} + \frac{4}{210} + \frac{10}{210} + \frac{18}{210} + \frac{21}{210} = \frac{54}{210} = \frac{9}{35},$$

因 3 个白球都出现与 3 个黑球都出现的概率相等, 其值为

$$\frac{1}{2}\left( 1 - \frac{9}{35} \right) = \frac{13}{35},$$

故 $X$ 的分布律为

$$P\{ X = 8960\} = \frac{9}{35},\quad P\{ X = 427\} = \frac{13}{35},\quad P\{ X = 3.15\} = \frac{13}{35},$$

平均获奖数为

$$E(X) = 8960 \times \frac{9}{35} + 427 \times \frac{13}{35} + 3.15 \times \frac{13}{35} = 2463.77.$$

九、(9 分) 解

(1) 似然函数为

$$L(\theta) = \left( \frac{1}{2\theta} \right)^{n} = \frac{1}{2^{n}\theta^{n}},\quad\max(|X_{1}|,|x_{2}|,\ldots,|X_{n}|) < \theta,$$

$\theta$ 的极大似然估计为 $\widehat{\theta} = \max(|X_{1}|,|x_{2}|,\cdots,|X_{n}|)$ .

(2) $\widehat{\theta}$ 的分布函数为

$$F_{\max}(x) = \left\{ \begin{matrix}
0, & x \leq 0, \\
\left( \frac{x}{\theta} \right)^{n}, & 0 < x < \theta, \\
1, & x \geq \theta.
\end{matrix} \right.\ $$

$\widehat{\theta} = \max(|X_{1}|,|X_{2}|,\cdots,|X_{n}|)$ 的密度函数为

$$f_{\max}(x) = \left\{ \begin{matrix}
n(\frac{x}{\theta})^{n - 1}\frac{1}{\theta}, & 0 < x < \theta, \\
0, & \text{其他}.
\end{matrix} \right.\ $$

因

$$E(\widehat{\theta}) = \int_{0}^{\theta}xn\left( \frac{x}{\theta} \right)^{n - 1}\frac{1}{\theta}dx = \frac{n}{n + 1}\theta,$$

故 $\widehat{\theta} = \max(|X_{1}|,|X_{2}|,\cdots,|X_{n}|)$ 不是 $\theta$ 的无偏估计，但

$${\widehat{\theta}}^{*} = \frac{n + 1}{n}\widehat{\theta} = \frac{n + 1}{n}\max(|X_{1}|,|X_{2}|,\ldots,|X_{n}|)$$

是 $\theta$ 的无偏估计.

## 数学类模拟试题1

一、(10 分) 求 $\sum_{n = 1}^{\infty}\frac{2 \cdot 4\cdots(2n)}{1 \cdot 3\cdots(2n + 1)} \cdot \frac{1}{2^{n}}$ 的值

二、(10 分) $f(r,t) = \oint_{x^{2} + xy + y^{2} = r^{2}}^{}\frac{xdx - ydy}{(x^{2} + y^{2})^{t}}$ ，求 $\lim_{r \rightarrow \infty}f(r,t)$ .

三、(10 分) 求无穷级数 $\sum_{n = 1}^{\infty}\arctan\frac{1}{n^{2} + n + 1}$ 的和.

四、(10分) 设 $f(x)$ 在 $( - \infty, + \infty)$ 上连续可导，且

$$\sup_{- \infty < x < + \infty}|e^{- x^{2}}f'(x)| < + \infty.$$

证明： $\sup_{- \infty < x < + \infty} \mid xe^{- x^{2}}f(x) \mid < + \infty.$

五、(10 分) 设

$$H(n) = 1 + \frac{1}{2} + \frac{1}{3} + \ldots + \frac{1}{n},$$

记 $\varphi(n)$ 为满足 $H(k) \geq n$ 的最小自然数，证明： $\lim_{n \rightarrow \infty}\frac{\varphi(n + 1)}{\varphi(n)} = e.$

六、（10分）计算广义积分

$$\int_{0}^{+ \infty}\frac{1}{\sqrt{t}}e^{- (t + \frac{1}{t})}dt.$$
chars=9357 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 非数学类模拟试题 3 参考解答 | part=2/2
七、(10 分) 设 $f(x)$ 是 $n$ 次首一多项式, 若以方程 $f(x) = 0$ 的每一个根减去方程 $f'(x) = 0$ 的每一个根, 求这些差的倒数之和.

八、(10分) 设 $A \in F^{n \times n}$ (其中 F 是数域)，其非常数不变因子有 k 个： $\varphi_{1}(\lambda),\varphi_{2}(\lambda),\cdots,\varphi_{k}(\lambda)$ . 设 $\varphi_{i}(\lambda) = \lambda^{n_{i}} + a_{i1}\lambda^{n_{i} - 1} + \cdots + a_{in_{i - 1}}\lambda + a_{in_{i}},i = 1,2,\cdots,k.$ 对每个 $\varphi_{i}(\lambda)$ ，令

$$\mathbf{F}_{i} = \begin{bmatrix}
0 & & & & - a_{in_{i}} \\
1 & 0 & & & - a_{in_{i - 1}} \\
 & 1 & \ddots & & \\
 & & \ddots & 0 & - a_{i2} \\
 & & & 1 & - a_{i1}
\end{bmatrix},$$

记

$$\mathbf{F} = \begin{bmatrix}
\mathbf{F}_{1} & & & \\
 & \mathbf{F}_{2} & & \\
 & & \ddots & \\
 & & & \mathbf{F}_{k}
\end{bmatrix},$$

我们称 F 为 A 的有理标准形, $F_{i}$ 为有理块.

证明：A 相似于 F.

九、(10分) 设 A, B, C 均为 n 阶方阵, $M = \begin{bmatrix}
A & A \\
C - B & C
\end{bmatrix}$ , 证明: M 可逆 $\Leftrightarrow$ A, B 可逆. 当 M 可逆时, 求其逆.

十、(10 分) 设 n 阶实对称阵 A 的 n 个特征值 $\lambda_{i}(i = 1,2,\cdots,n)$ 互异， $X_{1}$ 为 $\lambda_{1}$ 对应的单位特征向量，证明：方阵 $A - \lambda_{1}X_{1}X_{1}^{T}$ 的特征值为 $0,\lambda_{2},\cdots,\lambda_{n}$ .

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId69.jpg){width="6.0in" height="6.0960695538057745in"}

## 数学类模拟试题 1 参考解答

## 一、(10 分) 解 注意到

$$\frac{2 \cdot 4\cdots(2k)}{1 \cdot 3\cdots(2k + 1)} = \int_{0}^{\frac{\pi}{2}}\sin^{2k + 1}xdx,$$

于是

$$\begin{matrix}
\sum_{k = 1}^{n}\frac{2 \cdot 4\cdots(2k)}{1 \cdot 3\cdots(2k + 1)} \cdot \frac{1}{2^{k}} \\
 = \sum_{k = 1}^{n}{\int_{0}^{\frac{\pi}{2}}\frac{\sin^{2k + 1}x}{2^{k}}}dx = \int_{0}^{\frac{\pi}{2}}{\sum_{k = 1}^{n}\frac{\sin^{2k + 1}x}{2^{k}}}dx \\
 = \int_{0}^{\frac{\pi}{2}}\frac{\sin^{3}x - \frac{1}{2^{n}}\sin^{2n + 3}x}{1 + \cos^{2}x}dx.
\end{matrix}$$

由于

$$\frac{1}{2^{n}}\int_{0}^{\frac{\pi}{2}}\frac{\sin^{2n + 3}x}{1 + \cos^{2}x}dx \leq \frac{1}{2^{n}} \cdot \frac{\pi}{2},$$

故

$$\begin{matrix}
\sum_{n = 1}^{\infty}\frac{2 \cdot 4\cdots(2n)}{1 \cdot 3\cdots(2n + 1)} \cdot \frac{1}{2^{n}} \\
 = \int_{0}^{\frac{\pi}{2}}\frac{\sin^{3}x}{1 + \cos^{2}x}dx = \int_{0}^{\frac{\pi}{2}}\frac{- \sin^{2}x}{1 + \cos^{2}x}d\cos x \\
 = \int_{0}^{1}\frac{1 - t^{2}}{1 + t^{2}}dt = \frac{\pi}{2} - 1.
\end{matrix}$$

## 二、(10 分) 解 令

$$x = u + v,\quad y = u - v,$$

则

$$x^{2} + xy + y^{2} = 3u^{2} + v^{2}.$$

令 $u = \frac{r}{\sqrt{3}}\cos\theta,v = r\sin\theta$ ，得圆的参数方程为

$$\left\{ \begin{matrix}
x = \frac{r}{\sqrt{3}}(\cos\theta - \sqrt{3}\sin\theta), & \\
 & 0 \leq \theta \leq 2\pi, \\
y = \frac{r}{\sqrt{3}}(\cos\theta + \sqrt{3}\sin\theta), & 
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

三、(10 分) 解 设数列 $\{ a_{n}\}$ 满足

$$\tan(a_{n + 1} - a_{n}) = \frac{1}{n^{2} + n + 1},\quad n = 1,2,\ldots,$$

则有

$$\frac{\tan a_{n + 1} - \tan a_{n}}{1 + \tan a_{n}\tan a_{n + 1}} = \frac{1}{n^{2} + n + 1},\quad n = 1,2,\ldots,$$

令 $b_{n} = \tan a_{n},n = 1,2,\cdots$ ，则有

$$\frac{b_{n + 1} - b_{n}}{1 + b_{n + 1}b_{n}} = \frac{1}{n^{2} + n + 1},\quad n = 1,2,\ldots,$$

显然有 $b_{n} = n,n = 1,2,\cdots$ ，于是 $a_{n} = \arctan n,n = 1,2,\cdots$ ，且 $0 < a_{n + 1} - a_{n} < \frac{\pi}{2}$ ，故有

$$\sum_{n = 1}^{\infty}\arctan\frac{1}{n^{2} + n + 1} = \lim_{n \rightarrow \infty}\sum_{k = 1}^{n}(a_{n + 1} - a_{n}) = \frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4}.$$

四、(10分)证 因为 $xe^{- x^{2}}f(x)$ 在 $\lbrack - 1,1\rbrack$ 上连续，所以在 $\lbrack - 1,1\rbrack$ 上有界. 我们只需证明其在 $(1, + \infty)$ 和 $( - \infty, - 1)$ 上有界. 以 $(1, + \infty)$ 为例证明， $( - \infty, - 1)$ 的情形是类似的. 设 $x > 1$ ，则

$$\begin{aligned}
\left| \frac{xf(x)}{e^{x^{2}}} \right| & = \left| \frac{xf(x) - f(1)}{e^{x^{2}}} + \frac{f(1)}{e^{x^{2}}} \right| \\
 & \leq \left| \frac{xf(x) - f(1)}{e^{x^{2}} - e} \right| + \frac{|f(1)|}{e} \\
 & = \left| \frac{(xf(x))'}{(e^{x^{2}})'} \right|_{x = \xi} + \frac{|f(1)|}{e}.
\end{aligned}$$

其中

$$\left| \frac{(xf(x))'}{\left( e^{x^{2}} \right)'} \right|_{x = \xi} \leq \frac{1}{2}\left| e^{- \xi^{2}}f'(\xi) \right| + \frac{1}{2}\left| e^{- \xi^{2}}\frac{f(\xi) - f(0)}{\xi - 0} \right| + \frac{1}{2}\left| \frac{f(0)}{\xi e^{\xi^{2}}} \right|$$

$$\leq \frac{1}{2}\left| e^{- \xi^{2}}f'(\xi) \right| + \frac{1}{2}\left| e^{- \xi^{2}}f'(\eta) \right| + \frac{1}{2}\left| e^{- \xi^{2}}\frac{f(0)}{\xi} \right|$$

$$\leq \frac{1}{2}\left| e^{- \xi^{2}}f'(\xi) \right| + \frac{1}{2}\left| e^{- \xi^{2}}f'(\eta) \right| + \frac{1}{2}|f(0)|,$$

因为， $\sup_{- \infty < x < + \infty}\left| e^{- x^{2}}f'(x) \right| < + \infty$ ，由此知问题得证.

五、(10 分) 证 由 $\varphi(n)$ 的定义知

$$n \leq H(\varphi(n)) \leq n + \frac{1}{\varphi(n)}\quad\text{及}\quad\lim_{n \rightarrow \infty}\frac{1}{\varphi(n)} = 0,$$

另外，由欧拉常数的定义知

$$\lim_{n \rightarrow \infty}(H(n) - \ln n) = \gamma,$$

于是

$$\lim_{n \rightarrow \infty}(n - \ln\varphi(n)) = \gamma,$$

故

$$\lim_{n \rightarrow \infty}\ln\frac{\varphi(n + 1)}{\varphi(n)} = 1,$$

此即

$$\lim_{n \rightarrow \infty}\frac{\varphi(n + 1)}{\varphi(n)} = e.$$

六、（10分）解

$$\int_{0}^{+ \infty}\frac{1}{\sqrt{t}}e^{- (t + \frac{1}{t})}dt = 2\int_{0}^{+ \infty}e^{- (x^{2} + \frac{1}{x^{2}})}dx = 2e^{2}\int_{0}^{+ \infty}e^{- (x + \frac{1}{x})^{2}}dx,$$

令

$$u = x + \frac{1}{x},\quad u \geq 2,$$

可得

$$x = \frac{u \pm \sqrt{u^{2} - 4}}{2},$$

于是当 $x \in (0,1\rbrack$ 时，

$$x = \frac{u - \sqrt{u^{2} - 4}}{2};$$

当 $x \in \lbrack 1, + \infty)$ 时

$$x = \frac{u + \sqrt{u^{2} - 4}}{2};$$

故原积分为

$$2e^{2}\int_{0}^{+ \infty}e^{- (x + \frac{1}{x})^{2}}dx = 2e^{2}\int_{2}^{+ \infty}e^{- u^{2}}d\left( \frac{u + \sqrt{u^{2} - 4}}{2} - \frac{u - \sqrt{u^{2} - 4}}{2} \right)$$

$$= 2e^{2}\int_{2}^{+ \infty}e^{- u^{2}}d\sqrt{u^{2} - 4} = 2e^{- 2}\int_{0}^{+ \infty}e^{- v^{2}}dv = e^{- 2}\sqrt{\pi}.$$

七、(10分)解 设 $f(x) = \prod_{i = 1}^{n}(x - a_{i}),f'(x) = n\prod_{j = 1}^{n - 1}(x - b_{j})$ ，其中 $a_{i}$ 和 $b_{j}$ 分别是 $f(x) = 0$ 和 $f'(x) = 0$ 的根。微分 $f(x)$ 得 $f'(x) = f(x)\sum_{i = 1}^{n}(x - a_{i})^{- 1}$ 。

如果 $f(x) = 0$ 没有重根，那么 $f(b_{j}) \neq 0$ ，从而有 $f'(b_{j}) = f(b_{j})\sum_{i = 1}^{n}(b_{j} - a_{i})^{- 1} = 0$ ，进而有 $\sum_{i = 1}^{n}{\sum_{j = 1}^{n - 1}(}b_{j} - a_{i})^{- 1} = 0.$

如果 $f(x) = 0$ 有重根, 结果为无穷大.

八、(10 分) 证

$$\lambda\mathbf{E} - \mathbf{F}_{i} = \begin{bmatrix}
\lambda & & & & a_{in_{i}} \\
 - 1 & \lambda & & & a_{in_{i - 1}} \\
 & - 1 & \ddots & & \\
 & & \ddots & \lambda & a_{i2} \\
 & & & - 1 & \lambda + a_{i1}
\end{bmatrix}$$

存在一个 $n_{i} - 1$ 级子式

$$\left| \begin{matrix}
 - 1 & \lambda & & & \\
 & - 1 & \lambda & & \\
 & & - 1 & \ddots & \\
 & & & \ddots & \lambda \\
 & & & & - 1
\end{matrix} \right| = ( - 1)^{n - 1},$$

又

$$\left| \lambda E - F_{i} \right| = \lambda^{n_{i}} + a_{i1}\lambda^{n_{i} - 1} + \ldots + a_{in_{i - 1}}\lambda + a_{in_{i}} = \varphi_{i}(\lambda),$$

故 $\lambda E - F_{i}$ 的标准形为

$$\begin{bmatrix}
1 & & & & \\
 & 1 & & & \\
 & & \ddots & & \\
 & & & 1 & \\
 & & & & \lambda^{n_{i}} + a_{i1}\lambda^{n_{i} - 1} + \ldots + a_{in_{i - 1}}\lambda + a_{in_{i}}
\end{bmatrix},$$

因此， $F_{i}$ 的不变因子为 $\underset{n_{i} - 1}{\underbrace{1,1,\cdots,1}},\varphi_{i}(\lambda)$ . 取

$$\mathbf{F} = \begin{bmatrix}
\mathbf{F}_{1} & & & \\
 & \mathbf{F}_{2} & & \\
 & & \ddots & \\
 & & & \mathbf{F}_{k}
\end{bmatrix},$$

注意到 $\varphi_{i}(\lambda) \mid \varphi_{i + 1}(\lambda),i = 1,2,\cdots,k - 1$ ，可知 F 的不变因子为

$$\overset{n - k}{\overbrace{1,1,\cdots,1}},\quad\varphi_{1}(\lambda),\quad\varphi_{2}(\lambda),\quad\ldots,\quad\varphi_{k}(\lambda),$$

这表明 A 与 F 具有相同的不变因子, 从而 A 相似于 F.

九、(10分)证 由 $|M| = \left| \begin{matrix}
A & A \\
C - B & C
\end{matrix} \right| = \left| \begin{matrix}
A & 0 \\
C - B & B
\end{matrix} \right| = |A||B|$ ，知 $M$ 可逆的充要条件是 $A,B$ 可逆.

当 $\mathbf{M}$ 可逆时，

$$\begin{aligned}
 & \begin{bmatrix}
A & A & E_{n} & 0 \\
C - B & C & 0 & E_{n}
\end{bmatrix} \rightarrow \begin{bmatrix}
E & E & A^{- 1} & 0 \\
 - B & 0 & - CA^{- 1} & E
\end{bmatrix} \\
 & \quad\quad \rightarrow \begin{bmatrix}
E & E & A^{- 1} & 0 \\
0 & B & BA^{- 1} - CA^{- 1} & E
\end{bmatrix} \\
 & \quad\quad \rightarrow \begin{bmatrix}
E & E & A^{- 1} & 0 \\
0 & E & A^{- 1} - B^{- 1}CA^{- 1} & B^{- 1}
\end{bmatrix} \\
 & \quad\quad \rightarrow \begin{bmatrix}
E & 0 & B^{- 1}CA^{- 1} & - B^{- 1} \\
0 & E & A^{- 1} - B^{- 1}CA^{- 1} & B^{- 1}
\end{bmatrix},
\end{aligned}$$

所以， $M^{- 1} = \begin{bmatrix}
\mathbf{B}^{- 1}\mathbf{C}\mathbf{A}^{- 1} & - \mathbf{B}^{- 1} \\
\mathbf{A}^{- 1} - \mathbf{B}^{- 1}\mathbf{C}\mathbf{A}^{- 1} & \mathbf{B}^{- 1}
\end{bmatrix}.$

十、(10分)证 设 A 的特征值 $\lambda_{2},\lambda_{3},\cdots,\lambda_{n}$ 对应的特征向量为 $X_{2},X_{3},\cdots,X_{n}$ ，有 $X_{i}^{T}X_{j} = 0(i \neq j)$ 。当 $i \neq 1$ 时， $(A - \lambda_{1}X_{1}X_{1}^{T})X_{i} = AX_{i} - \lambda_{1}X_{1}X_{1}^{T}X_{i} = AX_{i} = \lambda_{i}X_{i}$ ，而 $(A - \lambda_{1}X_{1}X_{1}^{T})X_{1} = AX_{1} - \lambda_{1}X_{1} = 0 = 0 \cdot X_{1}$ ，所以 $A - \lambda_{1}X_{1}X_{1}^{T}$ 的特征值为 $0,\lambda_{2},\lambda_{3},\cdots,\lambda_{n}$ 。
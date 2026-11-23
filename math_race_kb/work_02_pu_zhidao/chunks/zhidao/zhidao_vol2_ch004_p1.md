chars=11682 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 线性空间与线性变换 | part=1/2
<!-- src_book=《大学数学竞赛指导》 | volume=vol2 | chapter=# 线性空间与线性变换 -->
# 线性空间与线性变换

第16讲

例 16.1 设 A 是有限维线性空间 V 上的线性变换， $g(\lambda)$ 是线性变换 A 的一个零化多项式 $(g(A) = 0)$ . 假设 $g(\lambda)$ 分解为两两互素多项式乘积，即 $g(\lambda) = g_{1}(\lambda)g_{2}(\lambda)\cdots g_{s}(\lambda)$ ，则 V 可以分解成不变子空间的直和 $V = V_{1}\dot{+}V_{2}\dot{+}\cdots\dot{+}V_{s}$ ，其中 $V_{i} = \{\xi \mid g_{i}(A)\xi = 0,\xi \in V\}$ .

证 令 $f_{i}(\lambda) = \frac{g(\lambda)}{g_{i}(\lambda)},U_{i} = f_{i}(\mathbf{A})V$ ，由于

$$\mathbf{A}U_{i} = \mathbf{A}f_{i}(\mathbf{A})V = f_{i}(\mathbf{A})(\mathbf{A}V) \subset f_{i}(\mathbf{A})V = U_{i},$$

因此 $U_{i}$ 是 $\mathbf{A}$ 的不变子空间. 显然

$$g_{i}(\mathbf{A})U_{i} = g_{i}(\mathbf{A})f_{i}(\mathbf{A})V = g(\mathbf{A})V = \mathbf{0}.$$

下面证明 $V = U_{1} + {\dot{U}}_{2} + \cdots + {\dot{U}}_{s}$

首先，由于 $(f_{1}(\lambda),f_{2}(\lambda),\cdots,f_{s}(\lambda)) = 1$ ，存在 $u_{1}(\lambda)$ ， $u_{2}(\lambda),\cdots,u_{s}(\lambda)$ ，使得

$$f_{1}(\lambda)u_{1}(\lambda) + f_{2}(\lambda)u_{2}(\lambda) + \ldots + f_{s}(\lambda)u_{s}(\lambda) = 1,$$

因此，对 $V$ 中每个 $\mathbf{\alpha}$ 有

$$\alpha = f_{1}(\mathbf{A})u_{1}(\mathbf{A})\alpha + f_{2}(\mathbf{A})u_{2}(\mathbf{A})\alpha + \ldots + f_{s}(\mathbf{A})u_{s}(\mathbf{A})\alpha,$$

而 $f_{i}(\mathbf{A})u_{i}(\mathbf{A})\mathbf{\alpha} \in f_{i}(\mathbf{A})V = U_{i}$ . 由此说明： $U_{1} + \cdots + U_{s} = V$ .

另外，假设 $\beta_{1} + \beta_{2} + \cdots + \beta_{s} = 0,\beta_{i} \in U_{i}$ ，于是 $f_{i}(A)\beta_{i} = 0$ ，另外，由于 $(f_{i}(\lambda),g_{i}(\lambda)) = 1$ ，存在 $u(\lambda),v(\lambda)$ 使得

$$u(\lambda)f_{i}(\lambda) + v(\lambda)g_{i}(\lambda) = 1,$$

所以

$$u(\mathbf{A})f_{i}(\mathbf{A})\mathbf{\beta}_{i} + v(\mathbf{A})\mathbf{g}_{i}(\mathbf{A})\mathbf{\beta}_{i} = \mathbf{\beta}_{i} = \mathbf{0}.$$

综合上面两点，有 $V = U_{1}\dot{+}U_{2}\dot{+}\cdots\dot{+}U_{s}$

最后证明 $V_{i} = U_{i}$ 由于 $\mathbf{g}_{i}(\mathbf{A})U_{i} = \mathbf{g}_{i}(\mathbf{A})f_{i}(\mathbf{A})V = \mathbf{g}(\mathbf{A})V =$

0, 所以有 $U_{i} \subseteq V_{i}$ . 假设 $\alpha \in V_{i}$ , 由于 $u(\lambda)f_{i}(\lambda) + v(\lambda)g_{i}(\lambda) = 1$ , 故

$$\mathbf{\alpha} = u(\mathbf{A})f_{i}(\mathbf{A})\mathbf{\alpha} + v(\mathbf{A})g_{i}(\mathbf{A})\mathbf{\alpha} = f_{i}(\mathbf{A})(u(\mathbf{A})\mathbf{\alpha}) \in U_{i}.$$

因此， $V_{i} = U_{i}$

例 16.2 设 V 是数域 F 的线性空间, T 是 V 的一个线性变换, $\lambda_{0} \in F$ , 满足 $(T - \lambda_{0}E)^{h}\alpha = 0$ 的向量 $\alpha$ 称为 T 的关于 $\lambda_{0}$ 的高为 h 的根向量. 假设 $\lambda_{1},\lambda_{2},\cdots,\lambda_{m}$ 是 T 的不同的特征值, 而 $\alpha_{i}(i = 1,2,\cdots,m)$ 是 $\lambda_{i}$ 关于 T 的高为 $h_{i}$ 的根向量, W 是对 T 不变的子空间. 证明: 如果 $\alpha_{1} + \alpha_{2} + \cdots + \alpha_{m} = \alpha \in W$ , 则 $\alpha_{i} \in W(i = 1,2,\cdots,m)$ .

证 当 $m = 1$ 时结论显然成立.

假设结论对 m-1 正确.

设 $g(\lambda) = (\lambda - \lambda_{1})^{h_{1}}(\lambda - \lambda_{2})^{h_{2}}\cdots(\lambda - \lambda_{m - 1})^{h_{m - 1}}$ ，则

$$\begin{matrix}
g(T)\mathbf{\alpha}_{1} = g(T)\mathbf{\alpha}_{2} = \ldots = g(T)\mathbf{\alpha}_{m - 1} = \mathbf{0}, \\
g(T)(\mathbf{\alpha}_{1} + \mathbf{\alpha}_{2} + \ldots + \mathbf{\alpha}_{m}) = g(T)\mathbf{\alpha}_{m} = g(T)\mathbf{\alpha}.
\end{matrix}$$

由于 $(g(\lambda),(\lambda - \lambda_{m})^{h_{m}}) = 1$ ，故存在多项式 $s(\lambda),t(\lambda)$ ，使得 $s(\lambda)g(\lambda) + t(\lambda)(\lambda - \lambda_{m})^{h_{m}} = 1$ ，因此 $\alpha_{m} = s(T)g(T)\alpha_{m} \in W$ ，进而 $\alpha_{1} + \alpha_{2} + \cdots + \alpha_{m - 1} = \alpha - \alpha_{m} \in W$ 。由归纳假设证完。

例 16.3 设 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 是 n 阶实方阵 A 的全部特征根， $- \lambda_{i}(i = 1,2,\cdots,n)$ 不是 A 的特征根。证明：变换 $\Phi:\Phi X = A^{T}X + XA(X \in \mathbb{R}^{n \times n})$ 是可逆线性变换。

证 按照定义证明 $\Phi$ 是线性的. 记方阵 A 的特征多项式为 $f(\lambda)$ .

假设 $\Phi X = A^{T}X + XA = 0$ ，则 $- A^{T}X = XA$ 。可进一步证明对于任何多项式 $g(x)$ ，有 $g( - A^{T})X = Xg(A)$ ，特别对于特征多项式有 $f( - A^{T})X = Xf(A) = 0$ 。但是 $- \lambda_{i}$ 不是 $A$ 的特征值，因此 $f( - \lambda_{i}) \neq 0$ ，从而 $f( - A^{T})$ 为可逆方阵。因此，由 $\Phi X = A^{T}X + XA = 0$ 得 $X = 0,\Phi$ 是单的。由于 $\mathbb{R}^{n \times n}$ 是有限维空间，从而单的也是满的。

例16.4 设 $V$ 是 $n$ 维欧氏空间, $n \geq 3$ , 给定非零向量 $\alpha \in V$ , 令

$$\begin{matrix}
V\overset{\phi_{\alpha}}{\rightarrow}V, \\
\beta \mapsto \beta - 2\frac{\langle\beta,\alpha\rangle}{\langle\alpha,\alpha\rangle}\alpha;
\end{matrix}$$

则(1) $\phi_{a}$ 是正交变换.

(2) 如果 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 是正交基，则存在不全为零的实数 $k_{1},k_{2},\cdots,k_{n}$ 使得

$$k_{1}\phi_{\alpha_{1}} + k_{2}\phi_{\alpha_{2}} + \ldots + k_{n}\phi_{\alpha_{n}}$$

是 V 上的恒等变换.

证（1）按照定义可验证 $\langle\phi_{\alpha}(\mathbf{\beta}_{1}),\phi_{\alpha}(\mathbf{\beta}_{2})\rangle = \langle\mathbf{\beta}_{1},\mathbf{\beta}_{2}\rangle.$

(2) 令

$$\left\{ \begin{matrix}
(k_{1}\phi_{\alpha_{1}} + k_{2}\phi_{\alpha_{2}} + \ldots + k_{n}\phi_{\alpha_{n}})(\mathbf{\alpha}_{1}) = \mathbf{\alpha}_{1}, \\
(k_{1}\phi_{\alpha_{1}} + k_{2}\phi_{\alpha_{2}} + \ldots + k_{n}\phi_{\alpha_{n}})(\mathbf{\alpha}_{2}) = \mathbf{\alpha}_{2}, \\
 \vdots \\
(k_{1}\phi_{\alpha_{1}} + k_{2}\phi_{\alpha_{2}} + \ldots + k_{n}\phi_{\alpha_{n}})(\mathbf{\alpha}_{n}) = \mathbf{\alpha}_{n}.
\end{matrix} \right.\ $$

得方程组

$$\left\{ \begin{matrix}
 - k_{1} + k_{2} + \ldots + k_{n} = 1, \\
k_{1} - k_{2} + \ldots + k_{n} = 1, \\
 \vdots \\
k_{1} + k_{2} + \ldots - k_{n} = 1.
\end{matrix} \right.\ $$

该方程组系数行列式为 $(n - 2)( - 2)^{n - 1} \neq 0$ ，有唯一解.

例 16.5 设域F上的 n 维线性空间 V 上的一个线性变换 A 在基底 $\alpha_{1}$ ， $\alpha_{2},\cdots,\alpha_{n}$ 下的矩阵为

$$\mathbf{A} = \begin{bmatrix}
 - a_{1} & 1 & 0 & \ldots & 0 & 0 \\
 - a_{2} & 0 & 1 & \ldots & 0 & 0 \\
\ldots & \ldots & \ldots & & \ldots & \ldots \\
 - a_{n - 1} & 0 & 0 & \ldots & 0 & 1 \\
 - a_{n} & 0 & 0 & \ldots & 0 & 0
\end{bmatrix}.$$

求 A 的极小多项式.

解

$$\lambda\mathbf{E} - \mathbf{A} = \begin{bmatrix}
\lambda + a_{1} & - 1 & 0 & \ldots & 0 & 0 \\
a_{2} & \lambda & - 1 & \ldots & 0 & 0 \\
\ldots & \ldots & \ldots & & \ldots & \ldots \\
a_{n - 1} & 0 & 0 & \ldots & \lambda & - 1 \\
a_{n} & 0 & 0 & \ldots & 0 & \lambda
\end{bmatrix} \rightarrow \begin{bmatrix}
1 & & & \\
 & 1 & & \\
 & & \ddots & \\
 & & & d_{n}(\lambda)
\end{bmatrix},$$

其中， $d_{n}(\lambda) = \lambda^{n} + a_{1}\lambda^{n - 1} + a_{2}\lambda^{n - 2} + \ldots + a_{n - 1}\lambda + a_{n},d_{n}(\lambda)$ 是 $\mathbf{A}$ 的极小多项式.

例 16.6 设 V 是 R 上 $n(n > 2)$ 维线性空间, W 是 V 上 $k(1 \leq k \leq n - 2)$ 维子空间, 则 V 有无数个 $k + 1$ 维子空间包含 W.

证 取 W 的基 $\alpha_{1},\alpha_{2},\cdots,\alpha_{k}$ ，扩充为 V 的基 $\alpha_{1},\alpha_{2},\cdots,\alpha_{k},\alpha_{k + 1},\cdots,\alpha_{n}$ 。令 $\beta_{t} = \alpha_{k + 1} + t\alpha_{k + 2},W_{t} = \text{span}\{\alpha_{1},\alpha_{2},\cdots,\alpha_{k},\beta_{t}\}$ 。显然 $\beta_{t} \notin \text{span}\{\alpha_{1},\alpha_{2},\cdots,\alpha_{k}\}$ ，所以 $\alpha_{1},\alpha_{2},\cdots,\alpha_{k},\beta_{t}$ 线性无关，因此 $W_{t}$ 是包含 W 的 $k + 1$ 维子空间。若 $s,t \in R,s \neq t$ ，则必有 $\beta_{t} \notin W_{s}$ ，从而 $W_{s} \neq W_{t}$ ，否则 $\alpha_{k + 1} + t\alpha_{k + 2} = \beta_{t} = \sum_{i = 1}^{k}\lambda_{i}\alpha_{i} +$

$\lambda_{k + 1}(\mathbf{\alpha}_{k + 1} + s\mathbf{\alpha}_{k + 2})$ ，比较得

$$\lambda_{i} = 0,\quad 1 < i < k,\quad\lambda_{k + 1} = 1,\quad s = t.$$

例16.7 设 $\sigma$ 是数域 $\mathbb{F}$ 上 $n$ 维线性空间 $V$ 的线性变换. 如果存在向量 $\mathbf{\eta}$ 使得 $\sigma^{n - 1}\mathbf{\eta} \neq \mathbf{0}$ , 但 $\sigma^{n}\mathbf{\eta} = \mathbf{0}$ , 证明:

(1) $\eta,\sigma\eta,\cdots,\sigma^{n - 1}\eta$ 线性无关；

(2) $\sigma$ 在某一组基下的矩阵为

$$\begin{bmatrix}
0 & 0 & \ldots & 0 & 0 \\
1 & 0 & \ldots & 0 & 0 \\
0 & 1 & \ldots & 0 & 0 \\
 \vdots & \vdots & & \vdots & \vdots \\
0 & 0 & \ldots & 1 & 0
\end{bmatrix}.$$

证 (1) 设

$$k_{0}\eta + k_{1}\sigma\eta + \ldots + k_{n - 1}\sigma^{n - 1}\eta = 0,$$

那么，在式①两边用 $\sigma^{n - 1}$ 左作用有

$$\sigma^{n - 1}\left( k_{0}\eta + k_{1}\sigma\eta + \ldots + k_{n - 1}\sigma^{n - 1}\eta \right) = k_{0}\sigma^{n - 1}\eta = 0,$$

因此， $k_{0} = 0$ .

在式①两边用 $\sigma^{n - t}$ 左作用，分别得到 $k_{t - 1} = 0$ .

(2) $\sigma$ 在基 $\eta,\sigma\eta,\cdots,\sigma^{n - 1}\eta$ 下的矩阵为

$$\begin{bmatrix}
0 & 0 & \ldots & 0 & 0 \\
1 & 0 & \ldots & 0 & 0 \\
0 & 1 & \ldots & 0 & 0 \\
 \vdots & \vdots & & \vdots & \vdots \\
0 & 0 & \ldots & 1 & 0
\end{bmatrix}.$$

例 16.8 设 $A \in R^{n \times n},r(A) = n$ ，证明：存在正交矩阵 Q 和正线（主对角线上的元素为正）上三角矩阵 R，使得 A = QR，并且这种分解是唯一的。

证 由 $r(A) = n$ ，故 A 的列向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 线性无关，对 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 实施施密特(Schmidt)正交化.

正交化

$$\begin{matrix}
\mathbf{\beta}_{1} = \mathbf{\alpha}_{1}, \\
\mathbf{\beta}_{2} = \mathbf{\alpha}_{2} - \frac{\langle\mathbf{\alpha}_{2}\mathbf{\beta}_{1}\rangle}{\langle\mathbf{\beta}_{1}\mathbf{\beta}_{1}\rangle}\mathbf{\beta}_{1}, \\
 \vdots 
\end{matrix}$$

$$\mathbf{\beta}_{n} = \mathbf{\alpha}_{n} - \frac{\langle\mathbf{\alpha}_{n}\mathbf{\beta}_{n - 1}\rangle}{\langle\mathbf{\beta}_{n - 1}\mathbf{\beta}_{n - 1}\rangle}\mathbf{\beta}_{n - 1} - \ldots - \frac{\langle\mathbf{\alpha}_{n}\mathbf{\beta}_{1}\rangle}{\langle\mathbf{\beta}_{1}\mathbf{\beta}_{1}\rangle}\mathbf{\beta}_{1}.$$

单位化

$$\mathbf{\eta}_{1} = \frac{1}{|\mathbf{\beta}_{1}|}\mathbf{\beta}_{1},\quad\mathbf{\eta}_{2} = \frac{1}{|\mathbf{\beta}_{2}|}\mathbf{\beta}_{2},\quad\ldots,\quad\mathbf{\eta}_{n} = \frac{1}{|\mathbf{\beta}_{n}|}\mathbf{\beta}_{n}.$$

则 $\eta_{1},\eta_{2},\cdots,\eta_{n}$ 为 $R^{n}$ 中一组标准正交基，并且

$\alpha_{1} = \beta_{1} = |\beta_{1}|\eta_{1} = l_{11}\eta_{1}$ ，这里 $l_{11} = |\beta_{1}|$ ，

$$\mathbf{\alpha}_{2} = \mathbf{\beta}_{2} + \frac{\left\langle \mathbf{\alpha}_{2}\mathbf{\beta}_{1} \right\rangle}{\left\langle \mathbf{\beta}_{1}\mathbf{\beta}_{1} \right\rangle}\mathbf{\beta}_{1} = |\mathbf{\beta}_{2}|\mathbf{\eta}_{2} + \frac{\left\langle \mathbf{\alpha}_{2}\mathbf{\beta}_{1} \right\rangle}{\left\langle \mathbf{\beta}_{1}\mathbf{\beta}_{1} \right\rangle}l_{11}\mathbf{\eta}_{1} = l_{22}\mathbf{\eta}_{2} + l_{21}\mathbf{\eta}_{1},$$

这里 $l_{22} = |\mathbf{\beta}_{2}|,l_{21} = \frac{\langle\mathbf{\alpha}_{2}\mathbf{\beta}_{1}\rangle}{\langle\mathbf{\beta}_{1}\mathbf{\beta}_{1}\rangle}l_{11}$ .

类似做下去可得

$$\mathbf{\alpha}_{3} = l_{33}\mathbf{\eta}_{3} + l_{32}\mathbf{\eta}_{2} + l_{31}\mathbf{\eta}_{1},\quad\ldots,\quad\mathbf{\alpha}_{n} = l_{nn}\mathbf{\eta}_{n} + l_{n(n - 1)}\mathbf{\eta}_{n - 1} + \ldots + l_{n1}\mathbf{\eta}_{1}.$$

其中， $l_{ii} = |\beta_{i}| > 0,i = 1,2,\cdots,n$ ，从而

$$\mathbf{A} = \begin{bmatrix}
\mathbf{\alpha}_{1} & \mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{n}
\end{bmatrix} = \begin{bmatrix}
\mathbf{\eta}_{1} & \mathbf{\eta}_{2}. & \ldots & \mathbf{\eta}_{n}
\end{bmatrix}\begin{bmatrix}
l_{11} & l_{21} & \ldots & l_{n1} \\
0 & l_{22} & \ldots & l_{n2} \\
 \vdots & \vdots & & \vdots \\
0 & 0 & \ldots & l_{nn}
\end{bmatrix} = \mathbf{UR},$$

其中， $U = \lbrack\eta_{1}\quad\eta_{2}\quad\cdots\quad\eta_{n}\rbrack$ 为正交矩阵， $R = \begin{bmatrix}
l_{11} & l_{21} & \cdots & l_{n1} \\
0 & l_{22} & \cdots & l_{n2} \\
 \vdots & \vdots & & \vdots \\
0 & 0 & \cdots & l_{nn}
\end{bmatrix}$ 为正线

上三角矩阵.

若 $A = QR = Q_{1}R_{1}$ ，则 $Q_{1}^{- 1}Q = R_{1}R^{- 1},Q_{1}^{- 1}Q$ 为正交矩阵， $R_{1}R^{- 1}$ 为正线上三角矩阵.假设

$$\mathbf{R}_{1}\mathbf{R}^{- 1} = \begin{bmatrix}
r_{11} & r_{12} & \ldots & r_{1n} \\
0 & r_{22} & \ldots & r_{2n} \\
 \vdots & \vdots & & \vdots \\
0 & 0 & \ldots & r_{nn}
\end{bmatrix},$$

$R_{1}R^{- 1}$ 为正交矩阵，每一行是单位向量，不同行正交。由 $r_{nn}^{2} = 1$ ，得 $r_{nn} = 1$ ，由 $R_{1}R^{- 1}$ 最后一行与其他行正交，得 $r_{n - 1,n} = 0,\cdots,r_{1n} = 0$ 。以此类推得 $R_{1}R^{- 1}$ 为单位矩阵。

例 16.9 证明： $R^{n}$ 的任何真子空间是某个齐次线性方程组的解空间.

证 设 $R^{n}$ 的任何真子空间 $W = span\{\alpha_{1},\alpha_{2},\cdots,\alpha_{s}\}$ ，其中 $\alpha_{1},\alpha_{2},\cdots,\alpha_{s}$ 线性无关。令 $A = \lbrack\alpha_{1}\quad\alpha_{2}\quad\cdots\quad\alpha_{s}\rbrack$ 。若 $A^{T}x = 0$ 的一个基础解系为 $\beta_{1},\beta_{2},\cdots,\beta_{n - s}$ ，令 $B = \lbrack\beta_{1}\quad\beta_{2}\quad\cdots\quad\beta_{n - s}\rbrack$ ，则 $W$ 是 $B^{T}x = 0$ 的解空间。
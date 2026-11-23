chars=9225 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 线性空间与线性变换 | part=2/2
例 16.10 设 $X = \lbrack x_{1},x_{2},\cdots,x_{n}\rbrack^{T},Y = \lbrack y_{1},y_{2},\cdots,y_{n}\rbrack^{T}$ 是 $R^{n}$ 中两个向量. 如果

$$x_{1}^{2} + x_{2}^{2} + \ldots + x_{n - 1}^{2} = x_{n}^{2},$$

$$y_{1}^{2} + y_{2}^{2} + \ldots + y_{n - 1}^{2} = y_{n}^{2},$$

$$x_{1}y_{1} + x_{2}y_{2} + \ldots + x_{n - 1}y_{n - 1} = x_{n}y_{n},$$

那么 X 与 Y 线性相关.

证 由柯西(Cauchy)不等式有

$$\begin{aligned}
 & \mid x_{1}y_{1} + x_{1}y_{2} + \ldots + x_{n - 1}y_{n - 1} \mid^{2} \\
 & \leq (x_{1}^{2} + x_{2}^{2} + \ldots + x_{n - 1}^{2})(y_{1}^{2} + y_{2}^{2} + \ldots + y_{n - 1}^{2}),
\end{aligned}$$

且等号成立的充分必要条件是 $\left\lbrack x_{1},x_{2},\cdots,x_{n - 1} \right\rbrack^{T}$ 与 $\left\lbrack y_{1},y_{2},\cdots,y_{n - 1} \right\rbrack^{T}$ 线性相关.由所给条件知道柯西不等式的等号成立，从而 $\left\lbrack x_{1},x_{2},\cdots,x_{n - 1} \right\rbrack^{T}$ 与 $\left\lbrack y_{1},y_{2},\cdots,y_{n - 1} \right\rbrack^{T}$ 成比例，再代入已知的三个等式中可得X与Y成比例.

. 注 柯西不等式有积分形式和离散形式等形式,用柯西不等式可以巧妙地解决一些问题.下面再给出两个例题.

(1) 证明： $\int_{0}^{\frac{\pi}{2}}\sqrt{1 + a\sin^{2}x}dx \geq \frac{\pi}{4}(1 + \sqrt{1 + a})(a > 0).$

证 事实上 $\int_{0}^{\frac{\pi}{2}}\sqrt{1 + a\sin^{2}x}dx = \int_{0}^{\frac{\pi}{2}}\sqrt{(1 + a)\sin^{2}x + \cos^{2}x}\sqrt{\sin^{2}x + \cos^{2}x}dx$ $\geq \int_{0}^{\frac{\pi}{2}}\lbrack\sqrt{1 + a}\sin^{2}x + \cos^{2}x\rbrack dx$ $= \frac{\pi}{4}(1 + \sqrt{1 + a}).$

$$\begin{aligned}
 & \text{这是由于}\sqrt{(1 + a)\sin^{2}x + \cos^{2}x}\sqrt{\sin^{2}x + \cos^{2}x} \\
 & \quad\quad = \left\lbrack (\sqrt{1 + a}\sin x)^{2} + (\cos x)^{2} \right\rbrack^{\frac{1}{2}}\left\lbrack (\sin x)^{2} + (\cos x)^{2} \right\rbrack^{\frac{1}{2}} \\
 & \quad\quad \geq \left| \sqrt{1 + a}\sin x \cdot \sin x + \cos x \cdot \cos x \right|.
\end{aligned}$$

(2) 设 $a_{1},a_{2},\cdots,a_{n}$ 是正实数，且其和为 1. 对于每个自然数 $i$ ，用 $n_{i}$ 表示满足 $2^{1 - i} \geq a_{k} \geq 2^{- i}$ 的 $a_{k}$ 的个数. 证明：不等式

$$\sum_{i = 1}^{\infty}\sqrt{\frac{n_{i}}{2^{i}}} \leq \sqrt{\log_{2}n} + \sqrt{2}.$$

证 由题目已知条件可得

$$\sum_{i = 1}^{\infty}\frac{n_{i}}{2^{i}} \leq \sum_{j = 1}^{n}a_{j} = 1,\quad\sum_{i = 1}^{\infty}n_{i} = n.$$

进一步，由柯西不等式得到

$$\begin{matrix}
\sum_{i = 1}^{\infty}\sqrt{\frac{n_{i}}{2^{i}}} = \sum_{i = 1}^{\lbrack\log_{2}n\rbrack}\sqrt{\frac{n_{i}}{2^{i}}} + \sum_{i = \lbrack\log_{2}n\rbrack + 1}^{\infty}\sqrt{\frac{n_{i}}{2^{i}}} \\
 \leq \left( \sum_{i = 1}^{\lbrack\log_{2}n\rbrack}1 \right)^{\frac{1}{2}}\left( \sum_{i = 1}^{\lbrack\log_{2}n\rbrack}\frac{n_{i}}{2^{i}} \right)^{\frac{1}{2}} + \left( \sum_{i = \lbrack\log_{2}n\rbrack + 1}^{\infty}n_{i} \right)^{\frac{1}{2}}\left( \sum_{i = \lbrack\log_{2}n\rbrack + 1}^{\infty}\frac{1}{2^{i}} \right)^{\frac{1}{2}} \\
 \leq \sqrt{\log_{2}n} + \sqrt{n}2^{- \frac{\lbrack\log_{2}n\rbrack + 1}{2}}\left( \sum_{i = 0}^{\infty}\frac{1}{2^{i}} \right)^{\frac{1}{2}} \\
 \leq \sqrt{\log_{2}n} + \sqrt{n}2^{- \frac{\lbrack\log_{2}n\rbrack + 1}{2}}\sqrt{2} \\
 = \sqrt{\log_{2}n} + \sqrt{2}.
\end{matrix}$$

例 16.11 设 A 是 n 阶方阵, 证明: $r(A^{n}) = r(A^{n + 1}) = r(A^{n + 2}) = \cdots$ .

证 先证 $A^{n}x = 0,A^{n + 1}x = 0$ 解空间一样. 显然 $A^{n}x = 0$ 的解空间包含于 $A^{n + 1}x = 0$ 的解空间之内. 另外, 假设 $A^{n + 1}X_{1} = 0$ , 且 $A^{n}X_{1} \neq 0$ . $n + 1$ 个 n 维向量 $A^{n}X_{1},A^{n - 1}X_{1},\cdots,AX_{1},X_{1}$ 线性相关, 从而有系数不全为 0 的线性表达式 $k_{n}A^{n}X_{1} + k_{n - 1}A^{n - 1}X_{1} + \cdots + k_{1}AX_{1} + k_{0}X_{1} = 0$ , 在两边依次乘以 $A^{n},A^{n - 1},\cdots$ 得表示系数为 0. 矛盾.

由此得 $\mathbf{r}(\mathbf{A}^{n}) = \mathbf{r}(\mathbf{A}^{n + 1})$ ，同理 $\mathbf{r}(\mathbf{A}^{n + 1}) = \mathbf{r}(\mathbf{A}^{n + 2}) = \mathbf{r}(\mathbf{A}^{n + 3}) = \cdots$

例 16.12 设 A 是实对称矩阵, $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 是 A 的 n 个特征值,证明:存在两两正交的单位特征向量 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ ,使得 $A = \lambda_{1}\alpha_{1}\alpha_{1}^{T} + \lambda_{2}\alpha_{2}\alpha_{2}^{T} + \cdots + \lambda_{n}\alpha_{n}\alpha_{n}^{T}$ .

证 因为 $\mathbf{A}$ 是实对称矩阵, 则一定存在实正交矩阵 $Q$ , 使得

$$\begin{aligned}
\mathbf{Q}^{T}\mathbf{A}\mathbf{Q} & = \begin{bmatrix}
\lambda_{1} & & & \\
 & \lambda_{2} & & \\
 & & \ddots & \\
 & & & \lambda_{n}
\end{bmatrix} \\
 & = \lambda_{1}\begin{bmatrix}
1 & & & \\
 & 0 & & \\
 & & \ddots & \\
 & & & 0
\end{bmatrix} + \lambda_{2}\begin{bmatrix}
0 & & & \\
 & 1 & & \\
 & & \ddots & \\
 & & & 0
\end{bmatrix} + \ldots + \lambda_{n}\begin{bmatrix}
0 & & & \\
 & 0 & & \\
 & & \ddots & \\
 & & & 1
\end{bmatrix} \\
 & = \lambda_{1}\mathbf{e}_{1}\mathbf{e}_{1}^{T} + \lambda_{2}\mathbf{e}_{2}\mathbf{e}_{2}^{T} + \ldots + \lambda_{n}\mathbf{e}_{n}\mathbf{e}_{n}^{T},
\end{aligned}$$

所以

$$\mathbf{A} = \lambda_{1}\mathbf{Q}\mathbf{e}_{1}\mathbf{e}_{1}^{T}\mathbf{Q}^{T} + \lambda_{2}\mathbf{Q}\mathbf{e}_{2}\mathbf{e}_{2}^{T}\mathbf{Q}^{T} + \ldots + \lambda_{n}\mathbf{Q}\mathbf{e}_{n}\mathbf{e}_{n}^{T}\mathbf{Q}^{T},$$

令 $\alpha_{i} = Qe_{i}(i = 1,2,\cdots,n)$ ，则 $A = \lambda_{1}\alpha_{1}\alpha_{1}^{T} + \lambda_{2}\alpha_{2}\alpha_{2}^{T} + \cdots + \lambda_{n}\alpha_{n}\alpha_{n}^{T}$ ，且

$$\langle\mathbf{\alpha}_{i},\mathbf{\alpha}_{j}\rangle = \langle{\mathbf{Q}\mathbf{e}}_{i},{\mathbf{Q}\mathbf{e}}_{j}\rangle = \mathbf{e}_{i}^{T}\mathbf{Q}^{T}{\mathbf{Q}\mathbf{e}}_{j} = \left\{ \begin{matrix}
0, & i \neq j, \\
1, & i = j.
\end{matrix} \right.\ $$

从而， $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 是两两正交的单位向量.又

$$\mathbf{A}\mathbf{\alpha}_{i} = (\lambda_{1}\mathbf{\alpha}_{1}\mathbf{\alpha}_{1}^{T} + \ldots + \lambda_{i}\mathbf{\alpha}_{i}\mathbf{\alpha}_{i}^{T} + \ldots + \lambda_{n}\mathbf{\alpha}_{n}\mathbf{\alpha}_{n}^{T})\mathbf{\alpha}_{i} = \lambda_{i}\mathbf{\alpha}_{i},$$

即 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 分别是A的特征值 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 对应的特征向量.

例 16.13 设 U, W 是 V 的子空间, 若 $\dim(U + W) = \dim(U \cap W) + 1$ , 则 $U \subset W$ 或 $W \subset U$ .

证 不妨设 $\dim U \leq \dim W$ ，有

$$\begin{aligned}
2\dim(U + W) & = \dim(U + W) + \dim(U \cap W) + 1 \\
 & = \dim U + \dim W + 1 \leq 2\dim W + 1,
\end{aligned}$$

因此， $\dim(U + W) \leq \dim W.$ 再由 $W \subset U + W$ ，得到 $W = U + W,U \subset W.$

例16.14 设 $T$ 为欧氏空间 $V$ 的一个变换，且对 $V$ 中任意向量 $\alpha,\beta$ 都有

$$\langle T_{\alpha},\beta\rangle = \langle_{\alpha},T\beta\rangle$$

证明： $T$ 为对称变换.

证 只要证明 $T$ 为线性变换. 对 $V$ 中任意向量 $\alpha,\beta$ 及 $\gamma$ 有

$$\langle T_{\mathbf{\alpha}},T\mathbf{\beta}\rangle = \langle_{\mathbf{\alpha}},T^{2}\mathbf{\beta}\rangle = \langle T^{2}\mathbf{\alpha},\mathbf{\beta}\rangle,$$

$$\begin{aligned}
 & \langle T\gamma,T(\alpha + \beta)\rangle = \langle T^{2}\gamma,\alpha + \beta\rangle = \langle T^{2}\gamma,\alpha\rangle + \langle T^{2}\gamma,\beta\rangle \\
 & \quad\quad = \langle T\gamma,T_{\alpha}\rangle + \langle T\gamma,T_{\beta}\rangle = \langle T\gamma,T_{\alpha} + T_{\beta}\rangle. \\
 & \langle T(\alpha + \beta),T(\alpha + \beta)\rangle = \langle T(\alpha + \beta),T_{\alpha} + T_{\beta}\rangle \\
 & \quad\quad = \langle T_{\alpha},T(\alpha + \beta)\rangle + \langle T_{\beta},T(\alpha + \beta)\rangle \\
 & \quad\quad = \langle T_{\alpha},T_{\alpha} + T_{\beta}\rangle + \langle T_{\beta},T_{\alpha} + T_{\beta}\rangle \\
 & \quad\quad = \langle T_{\alpha} + T_{\beta},T_{\alpha} + T_{\beta}\rangle.
\end{aligned}$$

于是得

$$\begin{aligned}
 & \langle T(\alpha + \beta) - (T_{\alpha} + T\beta),T(\alpha + \beta) - (T_{\alpha} + T\beta)\rangle \\
 & = \langle T(\alpha + \beta),T(\alpha + \beta)\rangle - 2\langle T(\alpha + \beta),T_{\alpha} + T\beta\rangle + \langle T_{\alpha} + T\beta,T_{\alpha} + T\beta\rangle \\
 & = \langle T_{\alpha} + T\beta,T_{\alpha} + T\beta\rangle - 2\langle T_{\alpha} + T\beta,T_{\alpha} + T\beta\rangle + \langle T_{\alpha} + T\beta,T_{\alpha} + T\beta\rangle \\
 & = 0,
\end{aligned}$$

从而

$$T(\alpha + \beta) - (T\alpha + T\beta) = 0,\quad T(\alpha + \beta) = T\alpha + T\beta.$$

又

$$\begin{aligned}
 & \langle T(k\alpha) - kT\alpha,T(k\alpha) - kT\alpha\rangle \\
 & = \langle T(k\alpha),T(k\alpha)\rangle - 2k\langle T(k\alpha),T\alpha\rangle + k^{2}\langle T\alpha,T\alpha\rangle \\
 & = \langle k\alpha,T^{2}(k\alpha)\rangle - 2k\langle k\alpha,T^{2}\alpha\rangle + k^{2}\langle\alpha,T^{2}\alpha\rangle \\
 & = k\langle\alpha,T^{2}(k\alpha)\rangle - 2k^{2}\langle\alpha,T^{2}\alpha\rangle + k^{2}\langle\alpha,T^{2}\alpha\rangle \\
 & = k\langle T^{2}\alpha,k\alpha\rangle - k^{2}\langle\alpha,T^{2}\alpha\rangle
\end{aligned}$$

$$= k^{2}\langle\alpha,T^{2}\alpha\rangle - k^{2}\langle\alpha,T^{2}\alpha\rangle = 0.$$

从而， $T(k\alpha) - kT\alpha = 0,T(k\alpha) = kT\alpha$

例16.15 设 $T$ 是有限维线性空间 $V$ 的一个线性变换. 如果 $T$ 在任意一组基下的矩阵都相等, 那么 $T$ 为数乘变换.

证 任取 V 的一组基 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ ，并令 T 在这组基下的矩阵为 A，即

$$T(\mathbf{\alpha}_{1},\mathbf{\alpha}_{2},\ldots,\mathbf{\alpha}_{n}) = (\mathbf{\alpha}_{1},\mathbf{\alpha}_{2},\ldots,\mathbf{\alpha}_{n})\mathbf{A}.$$

再设 Q 是任意 n 阶可逆方阵，令 $(\beta_{1},\beta_{2},\cdots,\beta_{n}) = (\alpha_{1},\alpha_{2},\cdots,\alpha_{n})Q$ ，则 Q 为基 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 到基 $\beta_{1},\beta_{2},\cdots,\beta_{n}$ 的过渡矩阵，于是 T 在基 $\beta_{1},\beta_{2},\cdots,\beta_{n}$ 下的矩阵为 $B = Q^{- 1}AQ$ ，由已知条件有 $A = Q^{- 1}AQ,AQ = QA$ ，即 A 可以和任意 n 阶可逆方阵可交换，从而为数乘矩阵，因此 T 为数乘变换。

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId21.jpg){width="6.0in" height="6.0960695538057745in"}

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId24.jpg){width="6.0in" height="6.025787401574803in"}
chars=7057 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 线性方程组 | part=1/1
<!-- src_book=《大学数学竞赛指导》 | volume=vol1 | chapter=# 线性方程组 -->
# 线性方程组

第12讲

例 12.1 已知向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{s}(s \geq 2)$ 线性无关，设 $\beta_{1} = \alpha_{1} + \alpha_{2},\beta_{2} = \alpha_{2} + \alpha_{3},\cdots,\beta_{s - 1} = \alpha_{s - 1} + \alpha_{s},\beta_{s} = \alpha_{s} + \alpha_{1}$ ，讨论 $\beta_{1},\beta_{2},\cdots,\beta_{s}$ 的线性相关性.

解 设 $k_{1}\beta_{1} + k_{2}\beta_{2} + \cdots + k_{s}\beta_{s} = 0$ ，将已知条件代入得

$$k_{1}\left( \mathbf{\alpha}_{1} + \mathbf{\alpha}_{2} \right) + k_{2}\left( \mathbf{\alpha}_{2} + \mathbf{\alpha}_{3} \right) + \ldots + k_{s}\left( \mathbf{\alpha}_{s} + \mathbf{\alpha}_{1} \right) = \mathbf{0},$$

即

$$(k_{1} + k_{s})\alpha_{1} + (k_{1} + k_{2})\alpha_{2} + \ldots + (k_{s - 1} + k_{s})\alpha_{s} = 0.$$

由于 $\alpha_{1},\alpha_{2},\cdots,\alpha_{s}$ 线性无关，上述系数全为零，即

$$\left\{ \begin{matrix}
k_{1} + k_{s} = 0, \\
k_{1} + k_{2} = 0, \\
 \vdots \\
k_{s - 1} + k_{s} = 0.
\end{matrix} \right.\ $$

得

$$\begin{bmatrix}
1 & 0 & 0 & \ldots & \ldots & 1 \\
1 & 1 & 0 & \ldots & \ldots & 0 \\
0 & 1 & 1 & \ldots & \ldots & 0 \\
 \vdots & \vdots & \vdots & & & \vdots \\
0 & 0 & 0 & \ldots & 1 & 1
\end{bmatrix}\begin{bmatrix}
k_{1} \\
k_{2} \\
 \vdots \\
 \vdots \\
k_{s}
\end{bmatrix} = \begin{bmatrix}
0 \\
0 \\
 \vdots \\
 \vdots \\
0
\end{bmatrix}.$$

系数行列式按第一行展开,等于 $1 + ( - 1)^{s + 1}$ ,故当s为奇数时,系数行列式不为零,齐次线性方程组仅有零解, $\beta_{1},\beta_{2},\cdots,\beta_{s}$ 线性无关;当s为偶数时,系数行列式为零,齐次线性方程组有非零解, $\beta_{1},\beta_{2},\cdots,\beta_{s}$ 线性相关.

例 12.2 证明：n 维列向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 线性无关的充要条件是

大学数学竞赛指导

$$\left| \begin{matrix}
\mathbf{\alpha}_{1}^{T}\mathbf{\alpha}_{1} & \mathbf{\alpha}_{1}^{T}\mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{1}^{T}\mathbf{\alpha}_{n} \\
\mathbf{\alpha}_{2}^{T}\mathbf{\alpha}_{1} & \mathbf{\alpha}_{2}^{T}\mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{2}^{T}\mathbf{\alpha}_{n} \\
 \vdots & \vdots & & \vdots \\
\mathbf{\alpha}_{n}^{T}\mathbf{\alpha}_{1} & \mathbf{\alpha}_{n}^{T}\mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{n}^{T}\mathbf{\alpha}_{n}
\end{matrix} \right| \neq 0.$$

证 记 $A = \left\lbrack \alpha_{1}\alpha_{2}\cdots\alpha_{n} \right\rbrack$ ，考虑

$$D = \left| \begin{matrix}
\mathbf{\alpha}_{1}^{T}\mathbf{\alpha}_{1} & \mathbf{\alpha}_{1}^{T}\mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{1}^{T}\mathbf{\alpha}_{n} \\
\mathbf{\alpha}_{2}^{T}\mathbf{\alpha}_{1} & \mathbf{\alpha}_{2}^{T}\mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{2}^{T}\mathbf{\alpha}_{n} \\
 \vdots & \vdots & & \vdots \\
\mathbf{\alpha}_{n}^{T}\mathbf{\alpha}_{1} & \mathbf{\alpha}_{n}^{T}\mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{n}^{T}\mathbf{\alpha}_{n}
\end{matrix} \right| = \left| \begin{matrix}
\begin{bmatrix}
\mathbf{\alpha}_{1}^{T} \\
\mathbf{\alpha}_{2}^{T} \\
 \vdots \\
\mathbf{\alpha}_{n}^{T}
\end{bmatrix} & \lbrack\mathbf{\alpha}_{1},\quad\mathbf{\alpha}_{2},\quad\ldots,\quad\mathbf{\alpha}_{n}\rbrack & = |\mathbf{A}^{T}\mathbf{A}| = |\mathbf{A}|^{2},
\end{matrix} \right.\ $$

故 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 线性无关 $\Leftrightarrow |A| \neq 0 \Leftrightarrow D \neq 0.$

例 12.3 已知 A 是三阶矩阵, $\alpha_{1} \neq 0,\alpha_{2},\alpha_{3}$ 是三维向量,满足 $A\alpha_{1} = \alpha_{1}$ , $A\alpha_{2} = \alpha_{1} + \alpha_{2},A\alpha_{3} = \alpha_{2} + \alpha_{3}$ . 证明: $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性无关.

证 用反证法,设有不全为零的数 $k_{1},k_{2},k_{3}$ ,使得

$$k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + k_{3}\mathbf{\alpha}_{3} = \mathbf{0},$$

式①左乘 A，并代入已知条件，得

$$k_{1}\alpha_{1} + k_{2}(\alpha_{1} + \alpha_{2}) + k_{3}(\alpha_{2} + \alpha_{3}) = 0.$$

式②一式①, 得

$$k_{2}\alpha_{1} + k_{3}\alpha_{2} = 0.$$

式③左乘 A，并代入已知条件得

$$k_{2}\alpha_{1} + k_{3}(\alpha_{1} + \alpha_{2}) = 0.$$

式④一式③，得

$$k_{3}\mathbf{\alpha}_{1} = \mathbf{0}.$$

因 $\mathbf{\alpha}_{1} \neq \mathbf{0}$ , 得 $k_{3} = 0$ , 代入式③, 得 $k_{2} = 0$ , 将 $k_{2} = k_{3} = 0$ 代入式①, 得 $k_{1} = 0$ . 这和假设矛盾, 故 $\mathbf{\alpha}_{1},\mathbf{\alpha}_{2},\mathbf{\alpha}_{3}$ 线性无关.

例 12.4 设 $\alpha_{i} = \lbrack a_{i1},a_{i2},\cdots,a_{in}\rbrack^{T}(i = 1,2,\cdots,r;r < n)$ 是 n 维实向量，且 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 线性无关。已知 $\beta = \lbrack b_{1},b_{2},\cdots,b_{n}\rbrack^{T}$ 是线性方程组

$$\left\{ \begin{matrix}
a_{11}x_{1} + a_{12}x_{2} + \ldots + a_{1n}x_{n} = 0, \\
a_{21}x_{1} + a_{22}x_{2} + \ldots + a_{2n}x_{n} = 0, \\
 \vdots \\
a_{r1}x_{1} + a_{r2}x_{2} + \ldots + a_{rn}x_{n} = 0
\end{matrix} \right.\ $$

的非零解向量，试判断向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r},\beta$ 的线性相关性.

证 方法 1 设有一组数 $k_{1},k_{2},\cdots,k_{r},k$ ，使得

$$k_{1}\alpha_{1} + k_{2}\alpha_{2} + \ldots + k_{r}\alpha_{r} + k\beta = 0$$

成立. 因为 $\beta = \lbrack b_{1},b_{2},\cdots,b_{n}\rbrack^{T}$ 是线性方程组

$$\left\{ \begin{matrix}
a_{11}x_{1} + a_{12}x_{2} + \ldots + a_{1n}x_{n} = 0, \\
a_{21}x_{1} + a_{22}x_{2} + \ldots + a_{2n}x_{n} = 0, \\
 \vdots \\
a_{r1}x_{1} + a_{r2}x_{2} + \ldots + a_{rn}x_{n} = 0
\end{matrix} \right.\ $$

的解，且 $\mathbf{\beta} \neq \mathbf{0}$ ，故有

$$\mathbf{\alpha}_{i}^{T}\mathbf{\beta} = 0,\quad i = 1,2,\ldots,r,$$

即

$$\mathbf{\beta}^{T}\mathbf{\alpha}_{i} = 0,\quad i = 1,2,\ldots,r,$$

于是，由

$$k_{1}\mathbf{\beta}^{T}\mathbf{\alpha}_{1} + k_{2}\mathbf{\beta}^{T}\mathbf{\alpha}_{2} + \ldots + k_{r}\mathbf{\beta}^{T}\mathbf{\alpha}_{r} + k\mathbf{\beta}^{T}\mathbf{\beta} = 0,$$

得 $k\beta^{T}\beta = 0$ ，但 $\beta^{T}\beta \neq 0$ ，故 k=0。因此，向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r},\beta$ 线性无关。

方法 2(反证法) 若 $\beta,\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 线性相关，则由 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 线性无关，知 $\beta$ 可由 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 唯一线性表示，记 $\beta = k_{1}\alpha_{1} + k_{2}\alpha_{2} + \cdots + k_{r}\alpha_{r}$ . 于是

$$(\mathbf{\beta},\mathbf{\beta}) = (\mathbf{\beta},k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + \ldots + k_{r}\mathbf{\alpha}_{r}) = \sum_{i = 1}^{r}k_{i}(\mathbf{\beta},\mathbf{\alpha}_{i}) = 0.$$

这与 $\beta \neq 0$ 矛盾，所以 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r},\beta$ 线性无关.

例12.5 已知向量组 $\mathbf{\beta}_{1} = \lbrack 0,1, - 1\rbrack^{T},\mathbf{\beta}_{2} = \lbrack a,2,1\rbrack^{T},\mathbf{\beta}_{3} = \lbrack b,1,0\rbrack^{T}$ 与向量组 $\alpha_{1} = \lbrack 1,2, - 3\rbrack^{T},\mathbf{\alpha}_{2} = \lbrack 3,0,1\rbrack^{T},\mathbf{\alpha}_{3} = \lbrack 9,6, - 7\rbrack^{T}$ 具有相同的秩，且 $\mathbf{\beta}_{3}$ 可由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示，求 $a,b$ 的值.

解 方法 1 $\alpha_{1}$ 和 $\alpha_{2}$ 线性无关，且 $\alpha_{3} = 3\alpha_{1} + 2\alpha_{2}$ ，所以向量组 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性相关，且秩为 $2,\alpha_{1},\alpha_{2}$ 是它的一个极大线性无关组。

由于向量组 $\mathbf{\beta}_{1},\mathbf{\beta}_{2},\mathbf{\beta}_{3}$ 与 $\alpha_{1},\alpha_{2},\alpha_{3}$ 具有相同的秩，故 $\mathbf{\beta}_{1},\mathbf{\beta}_{2},\mathbf{\beta}_{3}$ 线性相关，从而

$$\left| \begin{matrix}
0 & a & b \\
1 & 2 & 1 \\
 - 1 & 1 & 0
\end{matrix} \right| = 0,$$

由此解得 a=3b.

$\beta_{3}$ 可由 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性表示，从而可由 $\alpha_{1},\alpha_{2}$ 线性表示，所以 $\alpha_{1},\alpha_{2},\beta_{3}$ 线性相关.于是

$$\left| \begin{matrix}
1 & 3 & b \\
2 & 0 & 1 \\
 - 3 & 1 & 0
\end{matrix} \right| = 0,$$

解之得 2b-10=0. 联立解得 a=15, b=5.
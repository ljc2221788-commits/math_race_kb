chars=11249 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 线性代数 | part=6/7
$$\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{0} \\
\mathbf{0} & \mathbf{B} - \mathbf{E}
\end{bmatrix}\underset{c_{2} + c_{1}}{\overset{{\mathbf{A}\mathbf{r}}_{2}}{\rightarrow}}\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{A} - \mathbf{E} \\
\mathbf{0} & \mathbf{A}\mathbf{B} - \mathbf{A}
\end{bmatrix}\overset{r_{1} + r_{2}}{\rightarrow}\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{A}\mathbf{B} - \mathbf{E} \\
\mathbf{0} & \mathbf{A}\mathbf{B} - \mathbf{A}
\end{bmatrix}$$

得

$$r(\mathbf{A} - \mathbf{E}) + r(\mathbf{B} - \mathbf{E}) = r\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{0} \\
\mathbf{0} & \mathbf{B} - \mathbf{E}
\end{bmatrix} \geq r\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{A}\mathbf{B} - \mathbf{E} \\
\mathbf{0} & \mathbf{A}\mathbf{B} - \mathbf{A}
\end{bmatrix} \geq r(\mathbf{AB} - \mathbf{E}).$$

方法2 由于

$$\mathbf{AB} - \mathbf{E} = (\mathbf{A} - \mathbf{E})(\mathbf{B} - \mathbf{E}) + (\mathbf{A} - \mathbf{E}) + (\mathbf{B} - \mathbf{E}),$$

另外， $(\mathbf{A} - \mathbf{E})(\mathbf{B} - \mathbf{E})$ 的列向量可以由 $\mathbf{A} - \mathbf{E}$ 的列向量线性表示，所以

$$(\mathbf{A} - \mathbf{E})(\mathbf{B} - \mathbf{E}) + (\mathbf{A} - \mathbf{E}) + (\mathbf{B} - \mathbf{E})$$

的列向量可以由 A-E 与 B-E 的列向量线性表示.

例11.12 若 $\mathbf{A}$ 为 $m \times n$ 矩阵, $\mathbf{B}$ 为 $n \times p$ 矩阵, 则有 $r(\mathbf{AB}) \geq r(\mathbf{A}) + r(\mathbf{B}) - n$ . 特别地, 当 $\mathbf{AB} = \mathbf{0}$ 时, 有 $r(\mathbf{A}) + r(\mathbf{B}) \leq n$ .

证 注意到

$$\begin{bmatrix}
\mathbf{E}_{n} & \mathbf{0} \\
 - \mathbf{A} & \mathbf{E}_{m}
\end{bmatrix}\begin{bmatrix}
\mathbf{E}_{n} & \mathbf{B} \\
\mathbf{A} & \mathbf{0}
\end{bmatrix}\begin{bmatrix}
\mathbf{E}_{n} & - \mathbf{B} \\
\mathbf{0} & \mathbf{E}_{p}
\end{bmatrix} = \begin{bmatrix}
\mathbf{E}_{n} & \mathbf{0} \\
\mathbf{0} & - \mathbf{A}\mathbf{B}
\end{bmatrix},$$

因为

$$\begin{bmatrix}
E_{n} & 0 \\
 - A & E_{m}
\end{bmatrix}\quad\text{与}\quad\begin{bmatrix}
E_{n} & - B \\
0 & E_{p}
\end{bmatrix}$$

是可逆矩阵，所以

$$\begin{aligned}
r\begin{bmatrix}
\mathbf{E}_{n} & \mathbf{B} \\
\mathbf{A} & \mathbf{0}
\end{bmatrix} & = r\begin{bmatrix}
\mathbf{E}_{n} & \mathbf{0} \\
\mathbf{0} & - \mathbf{A}\mathbf{B}
\end{bmatrix} \\
 & = r(\mathbf{E}_{n}) + r( - \mathbf{A}\mathbf{B}) = n + r(\mathbf{A}\mathbf{B}).
\end{aligned}$$

而

$$r\begin{bmatrix}
\mathbf{E}_{n} & \mathbf{B} \\
\mathbf{A} & \mathbf{0}
\end{bmatrix} = r\begin{bmatrix}
\mathbf{B} & \mathbf{E}_{n} \\
\mathbf{0} & \mathbf{A}
\end{bmatrix},$$

当 $\mathbf{B}$ 有一个 $t_{1}$ 阶子式不为0， $\mathbf{A}$ 有一个 $t_{2}$ 阶子式不为0时， $\begin{bmatrix}
\mathbf{B} & \mathbf{E}_{n} \\
\mathbf{0} & \mathbf{A}
\end{bmatrix}$ 一定有一个 $t_{1} + t_{2}$ 阶子式不为0，因此

$$r\begin{bmatrix}
\mathbf{B} & \mathbf{E}_{n} \\
\mathbf{0} & \mathbf{A}
\end{bmatrix} \geq r(\mathbf{A}) + r(\mathbf{B}).$$

故 $r(\mathbf{AB}) \geq r(\mathbf{A}) + r(\mathbf{B}) - n.$

例11.13 证明： $\mathbf{r}(\mathbf{AB}) \leq \min\{\mathbf{r}(\mathbf{A}),\mathbf{r}(\mathbf{B})\}$

证 方法1 设 $\mathbf{r}(\mathbf{A}) = r$ ，且 $PAQ = \begin{bmatrix}
E_{r} & 0 \\
0 & 0
\end{bmatrix}$ ，于是 $A = P^{- 1}\begin{bmatrix}
E_{r} & 0 \\
0 & 0
\end{bmatrix}Q^{- 1}$ ，所以

$$\mathbf{AB} = \mathbf{P}^{- 1}\begin{bmatrix}
\mathbf{E}_{r} & \mathbf{0} \\
\mathbf{0} & \mathbf{0}
\end{bmatrix}\mathbf{Q}^{- 1}\mathbf{B} = \mathbf{P}^{- 1}\begin{bmatrix}
\mathbf{E}_{r} & \mathbf{0} \\
\mathbf{0} & \mathbf{0}
\end{bmatrix}\begin{bmatrix}
\mathbf{C}_{1} \\
\mathbf{C}_{2}
\end{bmatrix},$$

其中， $Q^{- 1}B$ 分块为 $r \times k$ 的 $\mathbf{C}_{1}$ 与 $(n - r) \times k$ 的 $\mathbf{C}_{2}$ .最终得

$$\mathbf{AB} = \mathbf{P}^{- 1}\begin{bmatrix}
\mathbf{C}_{1} \\
\mathbf{0}
\end{bmatrix},\quad r(\mathbf{AB}) = r\begin{bmatrix}
\mathbf{C}_{1} \\
\mathbf{0}
\end{bmatrix} \leq r = r(\mathbf{A}).$$

同理可证， $r(\mathbf{AB}) \leq r(\mathbf{B})$ .

方法2 设 $C_{m \times n} = A_{m \times s}B_{s \times n}$ , 即 $\lbrack\gamma_{1},\gamma_{2},\cdots,\gamma_{n}\rbrack = \lbrack\alpha_{1},\alpha_{2},\cdots,\alpha_{s}\rbrack$ $B$ . $C$ 的列向量组可以由 $A$ 的列向量组线性表示, 因此, 向量组 $\gamma_{1},\gamma_{2},\cdots,\gamma_{n}$ 的秩不大于向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{s}$ 的秩, 即 $r(AB) \leq r(A)$ . 同样, $C$ 的行向量组可以由 $B$ 的行向量组线性表示, 因此, $r(AB) \leq r(B)$ .

例11.14 设有实矩阵 $\mathbf{A}_{m \times n}$ ，试证 $\mathbf{r}(\mathbf{A}^{T}\mathbf{A}) = \mathbf{r}(\mathbf{A})$

证 先证明两个齐次线性方程组 Ax=0, $A^{T}Ax = 0$ 是同解方程组.

假设 $x_{0}$ 是 $\mathbf{Ax} = \mathbf{0}$ 的一个解，两边左乘 $\mathbf{A}^{T}$ 可得 $\mathbf{A}^{T}\mathbf{A}\mathbf{x}_{0} = \mathbf{0}$ ，因此， $x_{0}$ 也是 $\mathbf{A}^{T}\mathbf{Ax} = \mathbf{0}$ 的一个解。

假设 $x_{0}$ 是 $A^{T}Ax = 0$ 一个解，两边左乘 $x_{0}^{T}$ 得 $x_{0}^{T}A^{T}Ax_{0} = 0$ ，即 $({\mathbf{A}\mathbf{x}}_{0})^{T}({\mathbf{A}\mathbf{x}}_{0}) = \mathbf{0}$ 。记 $Ax_{0} = \left\lbrack a_{1},a_{2},\cdots,a_{m} \right\rbrack^{T}$ ，得 $({\mathbf{A}\mathbf{x}}_{0})^{T}({\mathbf{A}\mathbf{x}}_{0}) = a_{1}^{2} + a_{2}^{2} + \cdots +$ $a_{m}^{2} = 0$ ，因此， $a_{1} = a_{2} = \cdots = a_{m} = 0$ ，即Ax=0，所以， $x_{0}$ 也是Ax=0的一个解.

综合上述两个方面得 $N(\mathbf{A}^{T}\mathbf{A}) = \mathbf{N}(\mathbf{A})$ ，所以

$$\dim(N(\mathbf{A}^{T}\mathbf{A})) = \dim(N(\mathbf{A})),$$

即 $n - \mathbf{r}(\mathbf{A}^{T}\mathbf{A}) = n - \mathbf{r}(\mathbf{A})$ ，最终得 $\mathbf{r}(\mathbf{A}^{T}\mathbf{A}) = \mathbf{r}(\mathbf{A})$

注 对于复矩阵 $\mathbf{A}$ , 等式 $r(\mathbf{A}^{T}\mathbf{A}) = r(\mathbf{A})$ 不一定成立. 例如, 令 $\mathbf{A} = \begin{bmatrix}
1 & i \\
 - i & 1
\end{bmatrix}$ , 其中 $i = \sqrt{- 1}$ . $\mathbf{A}^{T}\mathbf{A} = \mathbf{0},r(\mathbf{A}) = 1$ .

例11.15 设 $n$ 阶方阵 $\mathbf{A}$ 满足 $\mathbf{A}^{2} - 3\mathbf{A} + 2\mathbf{E} = \mathbf{0}$ , 证明: $\mathbf{A}$ 相似于一个对角矩阵.

证 由 $A^{2} - 3A + 2E = 0$ 可知， $A$ 的特征值 $\lambda$ 满足 $\lambda^{2} - 3\lambda + 2 = 0$ ，求得 $A$ 特征值为 2 或 1。由 $A$ 满足 $A^{2} - 3A + 2E = (2E - A)(E - A) = 0$ ，知

$$r(2\mathbf{E} - \mathbf{A}) + r(\mathbf{E} - \mathbf{A}) \leq n.$$

另外

$$\begin{aligned}
\mathbf{r}(2E - A) + \mathbf{r}(E - A) & = \mathbf{r}(2E - A) + \mathbf{r}(A - E) \\
 & \geq \mathbf{r}(2E - A + A - E) = \mathbf{r}(E) = n,
\end{aligned}$$

于是

$$\mathbf{r}(2\mathbf{E} - \mathbf{A}) + \mathbf{r}(\mathbf{E} - \mathbf{A}) = n.$$

根据 $(2E - A)(E - A) = (E - A)(E - 2A) = 0$ 知， $E - A$ 的每列均为 $(2E - A)X = 0$ 的解，即 $(2E - A)X = 0$ 的线性无关解的个数 $r_{1} \geq r(E - A)$ ; $2E - A$ 的每一列均为 $(E - A)X = 0$ 的解，即有 $(E - A)AX = 0$ 线性无关解的个数 $r_{2} \geq r(2E - A)$ . 因此，

$$r_{1} + r_{2} \geq r(2E - A) + r(E - A) = n.$$

再由 $r_{1} + r_{2} \leq n$ 知， $r_{1} + r_{2} = n$ ，即 $\mathbf{A}$ 有 $n$ 个线性无关的特征向量，故 $\mathbf{A}$ 相似于对角矩阵.

例11.16 设 $n$ 阶方阵 $\mathbf{A}$ 满足 $\mathbf{A}^{2} = \mathbf{A}$ , 证明 $r(\mathbf{A}) = tr(\mathbf{A})$ .

证 类似于例 11.15 可证 A 相似于一个对角矩阵, 且对角阵主对角线元素有 r(A) 个 1, n-r(A) 个 0, 由于相似矩阵有相同的秩和迹, 所以 r(A)=tr(A).

注 此例可以推广为：可对角化的方阵的秩等于非零特征值的个数. 当然，对于可逆方阵来说，秩和非零特征值的个数都是 $n$ ，从而结论也是正确的. 但是对于不可逆方阵来说这个结论不一定成立. 反例： $\begin{bmatrix}
0 & 1 \\
0 & 0
\end{bmatrix}$ .

例11.17 $\mathbf{A} = \lbrack a_{ij}\rbrack \in \mathbb{R}^{n \times n}$ , 定义 $\parallel \mathbf{A} \parallel_{1} = \max_{1 \leq j \leq n}\sum_{i = 1}^{n}|a_{ij}|$ . 若可逆矩阵

$\mathbf{P}$ 满足

$$\parallel \mathbf{A} \parallel_{1} = \parallel {\mathbf{P}\mathbf{A}\mathbf{P}}^{- 1} \parallel_{1},\quad\forall\dot{\mathbf{A}} \in \mathbb{R}^{n \times n},$$

求 $\mathbf{P}$

解 令 $T = e_{ij}$ ， $\parallel T \parallel_{1} = 1.$ 令

$$\mathbf{A} = \begin{bmatrix}
a_{11} & a_{12} & \ldots & a_{1n} \\
a_{21} & a_{22} & \ldots & a_{2n} \\
 \vdots & \vdots & & \vdots \\
a_{n1} & a_{n2} & \ldots & a_{nn}
\end{bmatrix},\quad\mathbf{A}^{*} = \begin{bmatrix}
\mathbf{A}_{11} & \mathbf{A}_{21} & \ldots & \mathbf{A}_{n1} \\
\mathbf{A}_{12} & \mathbf{A}_{22} & \ldots & \mathbf{A}_{n2} \\
 \vdots & \vdots & & \vdots \\
\mathbf{A}_{1n} & \mathbf{A}_{2n} & \ldots & \mathbf{A}_{nn}
\end{bmatrix}.$$

用 $\det(A)$ 表示 A 的行列式, 则

$$\begin{aligned}
{\mathbf{A}\mathbf{e}}_{ij}\mathbf{A}^{- 1} & = \frac{1}{\det(\mathbf{A})}\begin{bmatrix}
a_{1i} \\
a_{2i} \\
 \vdots \\
a_{ni}
\end{bmatrix}\begin{bmatrix}
\mathbf{A}_{1j} & \mathbf{A}_{2j} & \ldots & \mathbf{A}_{nj}
\end{bmatrix} \\
 & = \frac{1}{\det(\mathbf{A})}\begin{bmatrix}
a_{1i}\mathbf{A}_{1j} & a_{1i}\mathbf{A}_{2j} & \ldots & a_{1i}\mathbf{A}_{nj} \\
a_{2i}\mathbf{A}_{1j} & a_{2i}\mathbf{A}_{2j} & \ldots & a_{2i}\mathbf{A}_{nj} \\
 \vdots & \vdots & & \vdots \\
a_{ni}\mathbf{A}_{1j} & a_{ni}\mathbf{A}_{2j} & \ldots & a_{ni}\mathbf{A}_{nj}
\end{bmatrix}.
\end{aligned}$$

$$\left. \parallel\mathbf{A}\mathbf{e}_{ij}\mathbf{A}^{- 1} \right.\parallel_{1} = \frac{1}{|\det(\mathbf{A})|}\sum_{k = 1}^{n}\left| a_{ki} \right|\max_{1 \leq l \leq n}\left| \mathbf{A}_{lj} \right| = 1,$$

即 $\sum_{k = 1}^{n}\left| a_{ki} \right|\max_{1 \leq l \leq n}\left| \mathbf{A}_{lj} \right| = \left| \det(\mathbf{A}) \right|$ . 由于 $i$ 与 $j$ 的任意性，有 $\max_{1 \leq l \leq n}\left| \mathbf{A}_{lj} \right|$ 与 $j$ 无关，记 $\max_{1 \leq l \leq n}\left| \mathbf{A}_{lj} \right| = b;\sum_{k = 1}^{n}\left| a_{ki} \right|$ 与 $i$ 无关，记 $\sum_{k = 1}^{n}\left| a_{ki} \right| = a.$

再令 $T = e_{ii} + e_{ji}, \parallel T \parallel_{1} = 2$ ，可得

$$\sum_{k = 1}^{n}\left| a_{ki} + a_{kj} \right| = 2a = \sum_{k = 1}^{n}\left| a_{ki} \right| + \sum_{k = 1}^{n}\left| a_{kj} \right|.$$

最后令 $\mathbf{T} = \mathbf{e}_{ii} - \mathbf{e}_{ji}$ , $\parallel \mathbf{T} \parallel_{1} = 2$ , 可得

$$\sum_{k = 1}^{n} \mid a_{ki} - a_{kj} \mid = 2a = \sum_{k = 1}^{n} \mid a_{ki} \mid + \sum_{k = 1}^{n} \mid a_{kj} \mid .$$

如果复数 $a_{ki},a_{kj}$ 都不为0，那么由三角不等式知

$$\left| a_{ki} + a_{kj} \right| = \left| a_{ki} \right| + \left| a_{kj} \right|,\quad\left| a_{ki} - a_{kj} \right| = \left| a_{ki} \right| + \left| a_{kj} \right|.$$

由第一个等式有 $\arg(a_{ki}) = \arg(a_{kj})$ ，代入第二个等式得到矛盾，故 $\mathbf{A}$ 的任意行只有一个元素不为0，且其模为 $a$ .由于 $\det(\mathbf{A}) \neq 0$ ，因此这 $n$ 个非0元素处于不同行不同列.

例11.18 设 $\mathbf{A}$ 为三阶矩阵， $\lambda_{1},\lambda_{2},\lambda_{3}$ 是 $\mathbf{A}$ 的三个不同特征值，对应的特征向量为 $\alpha_{1},\alpha_{2},\alpha_{3}$ ，令 $\beta = \alpha_{1} + \alpha_{2} + \alpha_{3}$ 。

(1) 证明： $\beta,A\beta,A^{2}\beta$ 线性无关；

(2) 若 $A^{3}\beta = A\beta$ ，求秩 $r(A - E)$ 及行列式 $|A + 2E|$ .

证 (1) 设

$$k_{1}\mathbf{\beta} + k_{2}\mathbf{A\beta} + k_{3}\mathbf{A}^{2}\mathbf{\beta} = \mathbf{0},$$

由题设 $A\alpha_{i} = \lambda_{i}\alpha_{i}(i = 1,2,3)$ ，于是

$$\mathbf{A\beta} = \mathbf{A}\mathbf{\alpha}_{1} + \mathbf{A}\mathbf{\alpha}_{2} + \mathbf{A}\mathbf{\alpha}_{3} = \lambda_{1}\mathbf{\alpha}_{1} + \lambda_{2}\mathbf{\alpha}_{2} + \lambda_{3}\mathbf{\alpha}_{3},$$

$$\mathbf{A}^{2}\mathbf{\beta} = \lambda_{1}^{2}\mathbf{\alpha}_{1} + \lambda_{2}^{2}\mathbf{\alpha}_{2} + \lambda_{3}^{2}\mathbf{\alpha}_{3},$$

代入式①整理得

$$\left( k_{1} + k_{2}\lambda_{1} + k_{3}\lambda_{1}^{2} \right)\alpha_{1} + \left( k_{1} + k_{2}\lambda_{2} + k_{3}\lambda_{2}^{2} \right)\alpha_{2} + \left( k_{1} + k_{2}\lambda_{3} + k_{3}\lambda_{3}^{2} \right)\alpha_{3} = 0.$$

因为 $\alpha_{1},\alpha_{2},\alpha_{3}$ 是三个不同特征值对应的特征向量，必线性无关，于是有

$$\left\{ \begin{matrix}
k_{1} + k_{2}\lambda_{1} + k_{3}\lambda_{1}^{2} = 0, \\
k_{1} + k_{2}\lambda_{2} + k_{3}\lambda_{2}^{2} = 0, \\
k_{1} + k_{2}\lambda_{3} + k_{3}\lambda_{3}^{2} = 0.
\end{matrix} \right.\ $$

其系数行列式 $\left| \begin{matrix}
1 & \lambda_{1} & \lambda_{1}^{2} \\
1 & \lambda_{2} & \lambda_{2}^{2} \\
1 & \lambda_{3} & \lambda_{3}^{2}
\end{matrix} \right| \neq 0$ ，必有 $k_{1} = k_{2} = k_{3} = 0$ ，故 $\beta,A\beta,A^{2}\beta$ 线性无关.

(2) 由 $A^{3}\beta = A\beta$ 有
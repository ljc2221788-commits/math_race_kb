# 卡片: zhidao_vol1_ch009_p6
来源书名: 《大学数学竞赛指导》
章节: 线性代数
卷/分册: vol1 | 片段: _p6
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{0} \\
\mathbf{0} & \mathbf{B} - \mathbf{E}
\end{bmatrix}\underset{c_{2} + c_{1}}{\overset{{\mathbf{A}\mathbf{r}}_{2}}{\rightarrow}}\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{A} - \mathbf{E} \\
\mathbf{0} & \mathbf{A}\mathbf{B} - \mathbf{A}
\end{bmatrix}\overset{r_{1} + r_{2}}{\rightarrow}\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{A}\mathbf{B} - \mathbf{E} \\
\mathbf{0} & \mathbf{A}\mathbf{B} - \mathbf{A}
\end{bmatrix}
$$
- $$
r(\mathbf{A} - \mathbf{E}) + r(\mathbf{B} - \mathbf{E}) = r\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{0} \\
\mathbf{0} & \mathbf{B} - \mathbf{E}
\end{bmatrix} \geq r\begin{bmatrix}
\mathbf{A} - \mathbf{E} & \mathbf{A}\mathbf{B} - \mathbf{E} \\
\mathbf{0} & \mathbf{A}\mathbf{B} - \mathbf{A}
\end{bmatrix} \geq r(\mathbf{AB} - \mathbf{E}).
$$
- $\mathbf{AB} - \mathbf{E} = (\mathbf{A} - \mathbf{E})(\mathbf{B} - \mathbf{E}) + (\mathbf{A} - \mathbf{E}) + (\mathbf{B} - \mathbf{E}),$
- $(\mathbf{A} - \mathbf{E})(\mathbf{B} - \mathbf{E}) + (\mathbf{A} - \mathbf{E}) + (\mathbf{B} - \mathbf{E})$
- $$
\begin{bmatrix}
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
\end{bmatrix},
$$
- $$
\begin{bmatrix}
E_{n} & 0 \\
 - A & E_{m}
\end{bmatrix}\quad\text{与}\quad\begin{bmatrix}
E_{n} & - B \\
0 & E_{p}
\end{bmatrix}
$$
- $$
\begin{aligned}
r\begin{bmatrix}
\mathbf{E}_{n} & \mathbf{B} \\
\mathbf{A} & \mathbf{0}
\end{bmatrix} & = r\begin{bmatrix}
\mathbf{E}_{n} & \mathbf{0} \\
\mathbf{0} & - \mathbf{A}\mathbf{B}
\end{bmatrix} \\
 & = r(\mathbf{E}_{n}) + r( - \mathbf{A}\mathbf{B}) = n + r(\mathbf{A}\mathbf{B}).
\end{aligned}
$$
- $$
r\begin{bmatrix}
\mathbf{E}_{n} & \mathbf{B} \\
\mathbf{A} & \mathbf{0}
\end{bmatrix} = r\begin{bmatrix}
\mathbf{B} & \mathbf{E}_{n} \\
\mathbf{0} & \mathbf{A}
\end{bmatrix},
$$
- $$
r\begin{bmatrix}
\mathbf{B} & \mathbf{E}_{n} \\
\mathbf{0} & \mathbf{A}
\end{bmatrix} \geq r(\mathbf{A}) + r(\mathbf{B}).
$$
- $$
\mathbf{AB} = \mathbf{P}^{- 1}\begin{bmatrix}
\mathbf{E}_{r} & \mathbf{0} \\
\mathbf{0} & \mathbf{0}
\end{bmatrix}\mathbf{Q}^{- 1}\mathbf{B} = \mathbf{P}^{- 1}\begin{bmatrix}
\mathbf{E}_{r} & \mathbf{0} \\
\mathbf{0} & \mathbf{0}
\end{bmatrix}\begin{bmatrix}
\mathbf{C}_{1} \\
\mathbf{C}_{2}
\end{bmatrix},
$$
- $$
\mathbf{AB} = \mathbf{P}^{- 1}\begin{bmatrix}
\mathbf{C}_{1} \\
\mathbf{0}
\end{bmatrix},\quad r(\mathbf{AB}) = r\begin{bmatrix}
\mathbf{C}_{1} \\
\mathbf{0}
\end{bmatrix} \leq r = r(\mathbf{A}).
$$
- $\dim(N(\mathbf{A}^{T}\mathbf{A})) = \dim(N(\mathbf{A})),$
- $r(2\mathbf{E} - \mathbf{A}) + r(\mathbf{E} - \mathbf{A}) \leq n.$
- $$
\begin{aligned}
\mathbf{r}(2E - A) + \mathbf{r}(E - A) & = \mathbf{r}(2E - A) + \mathbf{r}(A - E) \\
 & \geq \mathbf{r}(2E - A + A - E) = \mathbf{r}(E) = n,
\end{aligned}
$$
- $\mathbf{r}(2\mathbf{E} - \mathbf{A}) + \mathbf{r}(\mathbf{E} - \mathbf{A}) = n.$
- $r_{1} + r_{2} \geq r(2E - A) + r(E - A) = n.$
- $\parallel \mathbf{A} \parallel_{1} = \parallel {\mathbf{P}\mathbf{A}\mathbf{P}}^{- 1} \parallel_{1},\quad\forall\dot{\mathbf{A}} \in \mathbb{R}^{n \times n},$
- $$
\mathbf{A} = \begin{bmatrix}
a_{11} & a_{12} & \ldots & a_{1n} \\
a_{21} & a_{22} & \ldots & a_{2n} \\
 \vdots & \vdots & & \vdots \\
a_{n1} & a_{n2} & \ldots & a_{nn}
\end{bmatrix},\quad\mathbf{A}^{*} = \begin{bmatrix}
\mathbf{A}_{11} & \mathbf{A}_{21} & \ldots & \mathbf{A}_{n1} \\
\mathbf{A}_{12} & \mathbf{A}_{22} & \ldots & \mathbf{A}_{n2} \\
 \vdots & \vdots & & \vdots \\
\mathbf{A}_{1n} & \mathbf{A}_{2n} & \ldots & \mathbf{A}_{nn}
\end{bmatrix}.
$$
- $$
\begin{aligned}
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
\end{aligned}
$$
- $\left. \parallel\mathbf{A}\mathbf{e}_{ij}\mathbf{A}^{- 1} \right.\parallel_{1} = \frac{1}{|\det(\mathbf{A})|}\sum_{k = 1}^{n}\left| a_{ki} \right|\max_{1 \leq l \leq n}\left| \mathbf{A}_{lj} \right| = 1,$

## 二级结论与解题套路
- 证 方法1 设 $\mathbf{r}(\mathbf{A}) = r$ ，且 $PAQ = \begin{bmatrix}
- 方法2 设 $C_{m \times n} = A_{m \times s}B_{s \times n}$ , 即 $\lbrack\gamma_{1},\gamma_{2},\cdots,\gamma_{n}\rbrack = \lbrack\alpha_{1},\alpha_{2},\cdots,\alpha_{s}\rbrack$ $B$ . $C$ 的列向量组可以由 $A$ 的列向量组线性表示, 因此, 向量组 $\gamma_
- 注 对于复矩阵 $\mathbf{A}$ , 等式 $r(\mathbf{A}^{T}\mathbf{A}) = r(\mathbf{A})$ 不一定成立. 例如, 令 $\mathbf{A} = \begin{bmatrix}
- 注 此例可以推广为：可对角化的方阵的秩等于非零特征值的个数. 当然，对于可逆方阵来说，秩和非零特征值的个数都是 $n$ ，从而结论也是正确的. 但是对于不可逆方阵来说这个结论不一定成立. 反例： $\begin{bmatrix}

## 典型例题一句话思路索引 (书名 | 章节)
- 例11.12 若 $\mathbf{A}$ 为 $m \times n$ 矩阵, $\mathbf{B}$ 为 $n \times p$ 矩阵, 则有 $r(\mathbf{AB}) \geq r(\mathbf{A}) + r(\mathbf{B}) - n$ — 注意到 [《大学数学竞赛指导》 | 线性代数]
- 例11.13  — 明： $\mathbf{r}(\mathbf{AB}) \leq \min\{\mathbf{r}(\mathbf{A}),\mathbf{r}(\mathbf{B})\}$ [《大学数学竞赛指导》 | 线性代数]
- 例11.14 设有实矩阵 $\mathbf{A}_{m \times n}$ ，试证 $\mathbf{r}(\mathbf{A}^{T}\mathbf{A}) = \mathbf{r}(\mathbf{A})$ — $\mathbf{r}(\mathbf{A}^{T}\mathbf{A}) = \mathbf{r}(\mathbf{A})$ [《大学数学竞赛指导》 | 线性代数]
- 例11.15 设 $n$ 阶方阵 $\mathbf{A}$ 满足 $\mathbf{A}^{2} - 3\mathbf{A} + 2\mathbf{E} = \mathbf{0}$ — 明: $\mathbf{A}$ 相似于一个对角矩阵. [《大学数学竞赛指导》 | 线性代数]
- 例11.16 设 $n$ 阶方阵 $\mathbf{A}$ 满足 $\mathbf{A}^{2} = \mathbf{A}$ — 明 $r(\mathbf{A}) = tr(\mathbf{A})$ . [《大学数学竞赛指导》 | 线性代数]
- 例 11.15 可证 A 相似于一个对角矩阵, 且对角阵主对角线元素有 r(A) 个 1, n-r(A) 个 0, 由于相似矩阵有相同的秩和迹, 所以 r(A)=tr(A) — A 相似于一个对角矩阵, 且对角阵主对角线元素有 r(A) 个 1, n-r(A) 个 0, 由于相似矩阵有相同的秩和迹, 所以 r(A)=tr(A). [《大学数学竞赛指导》 | 线性代数]
- 例11.17 $\mathbf{A} = \lbrack a_{ij}\rbrack \in \mathbb{R}^{n \times n}$ , 定义 $\parallel \mathbf{A} \parallel_{1} = \max_{1 \leq j \leq n}\sum_{i = 1}^{n}|a_{ij}|$ — 令 $T = e_{ij}$ ， $\parallel T \parallel_{1} = 1.$ 令 [《大学数学竞赛指导》 | 线性代数]
- 例11.18 设 $\mathbf{A}$ 为三阶矩阵， $\lambda_{1},\lambda_{2},\lambda_{3}$ 是 $\mathbf{A}$ 的三个不同特征值，对应的特征向量为 $\alpha_{1},\alpha_{2},\alpha_{3}$ ，令 $\beta = \alpha_{1} + \alpha_{2} + \alpha_{3}$ — 明： $\beta,A\beta,A^{2}\beta$ 线性无关 [《大学数学竞赛指导》 | 线性代数]

---
*字符数: 11313 | 切片: zhidao_vol1_ch009_p6*
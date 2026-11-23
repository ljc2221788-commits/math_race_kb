# 卡片: zhidao_vol1_ch010
来源书名: 《大学数学竞赛指导》
章节: 线性方程组
卷/分册: vol1 | 片段: _p1
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $k_{1}\left( \mathbf{\alpha}_{1} + \mathbf{\alpha}_{2} \right) + k_{2}\left( \mathbf{\alpha}_{2} + \mathbf{\alpha}_{3} \right) + \ldots + k_{s}\left( \mathbf{\alpha}_{s} + \mathbf{\alpha}_{1} \right) = \mathbf{0},$
- $(k_{1} + k_{s})\alpha_{1} + (k_{1} + k_{2})\alpha_{2} + \ldots + (k_{s - 1} + k_{s})\alpha_{s} = 0.$
- $$
\left\{ \begin{matrix}
k_{1} + k_{s} = 0, \\
k_{1} + k_{2} = 0, \\
 \vdots \\
k_{s - 1} + k_{s} = 0.
\end{matrix} \right.\
$$
- $$
\begin{bmatrix}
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
\end{bmatrix}.
$$
- $$
\left| \begin{matrix}
\mathbf{\alpha}_{1}^{T}\mathbf{\alpha}_{1} & \mathbf{\alpha}_{1}^{T}\mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{1}^{T}\mathbf{\alpha}_{n} \\
\mathbf{\alpha}_{2}^{T}\mathbf{\alpha}_{1} & \mathbf{\alpha}_{2}^{T}\mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{2}^{T}\mathbf{\alpha}_{n} \\
 \vdots & \vdots & & \vdots \\
\mathbf{\alpha}_{n}^{T}\mathbf{\alpha}_{1} & \mathbf{\alpha}_{n}^{T}\mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{n}^{T}\mathbf{\alpha}_{n}
\end{matrix} \right| \neq 0.
$$
- $$
D = \left| \begin{matrix}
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
\end{matrix} \right.\
$$
- $k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + k_{3}\mathbf{\alpha}_{3} = \mathbf{0},$
- $k_{1}\alpha_{1} + k_{2}(\alpha_{1} + \alpha_{2}) + k_{3}(\alpha_{2} + \alpha_{3}) = 0.$
- $k_{2}\alpha_{1} + k_{3}\alpha_{2} = 0.$
- $k_{2}\alpha_{1} + k_{3}(\alpha_{1} + \alpha_{2}) = 0.$
- $k_{3}\mathbf{\alpha}_{1} = \mathbf{0}.$
- $$
\left\{ \begin{matrix}
a_{11}x_{1} + a_{12}x_{2} + \ldots + a_{1n}x_{n} = 0, \\
a_{21}x_{1} + a_{22}x_{2} + \ldots + a_{2n}x_{n} = 0, \\
 \vdots \\
a_{r1}x_{1} + a_{r2}x_{2} + \ldots + a_{rn}x_{n} = 0
\end{matrix} \right.\
$$
- $k_{1}\alpha_{1} + k_{2}\alpha_{2} + \ldots + k_{r}\alpha_{r} + k\beta = 0$
- $$
\left\{ \begin{matrix}
a_{11}x_{1} + a_{12}x_{2} + \ldots + a_{1n}x_{n} = 0, \\
a_{21}x_{1} + a_{22}x_{2} + \ldots + a_{2n}x_{n} = 0, \\
 \vdots \\
a_{r1}x_{1} + a_{r2}x_{2} + \ldots + a_{rn}x_{n} = 0
\end{matrix} \right.\
$$
- $\mathbf{\alpha}_{i}^{T}\mathbf{\beta} = 0,\quad i = 1,2,\ldots,r,$
- $\mathbf{\beta}^{T}\mathbf{\alpha}_{i} = 0,\quad i = 1,2,\ldots,r,$
- $k_{1}\mathbf{\beta}^{T}\mathbf{\alpha}_{1} + k_{2}\mathbf{\beta}^{T}\mathbf{\alpha}_{2} + \ldots + k_{r}\mathbf{\beta}^{T}\mathbf{\alpha}_{r} + k\mathbf{\beta}^{T}\mathbf{\beta} = 0,$
- $(\mathbf{\beta},\mathbf{\beta}) = (\mathbf{\beta},k_{1}\mathbf{\alpha}_{1} + k_{2}\mathbf{\alpha}_{2} + \ldots + k_{r}\mathbf{\alpha}_{r}) = \sum_{i = 1}^{r}k_{i}(\mathbf{\beta},\mathbf{\alpha}_{i}) = 0.$
- $$
\left| \begin{matrix}
0 & a & b \\
1 & 2 & 1 \\
 - 1 & 1 & 0
\end{matrix} \right| = 0,
$$
- $$
\left| \begin{matrix}
1 & 3 & b \\
2 & 0 & 1 \\
 - 3 & 1 & 0
\end{matrix} \right| = 0,
$$

## 二级结论与解题套路
- 证 方法 1 设有一组数 $k_{1},k_{2},\cdots,k_{r},k$ ，使得
- 方法 2(反证法) 若 $\beta,\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 线性相关，则由 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 线性无关，知 $\beta$ 可由 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 唯一线性表示，记 $\beta = k_{1}\alpha_{1} + k_{2}\alpha_{2
- 解 方法 1 $\alpha_{1}$ 和 $\alpha_{2}$ 线性无关，且 $\alpha_{3} = 3\alpha_{1} + 2\alpha_{2}$ ，所以向量组 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性相关，且秩为 $2,\alpha_{1},\alpha_{2}$ 是它的一个极大线性无关组。

## 典型例题一句话思路索引 (书名 | 章节)
- 例 12.1 已知向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{s}(s \geq 2)$ 线 — 设 $k_{1}\beta_{1} + k_{2}\beta_{2} + \cdots + k_{s}\beta_{s} = 0$ ，将已知条件代入得 [《大学数学竞赛指导》 | 线性方程组]
- 例 12.2  — 明：n 维列向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 线性无关的充要条件是 [《大学数学竞赛指导》 | 线性方程组]
- 例 12.3 已知 A 是三阶矩阵, $\alpha_{1} \neq 0,\alpha_{2},\alpha_{3}$ 是三维向量,满足 $A\alpha_{1} = \alpha_{1}$ , $A\alpha_{2} = \alpha_{1} + \alpha_{2},A\alpha_{3} = \alpha_{2} + \alpha_{3}$ — 明: $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性无关. [《大学数学竞赛指导》 | 线性方程组]
- 例 12.4 设 $\alpha_{i} = \lbrack a_{i1},a_{i2},\cdots,a_{in}\rbrack^{T}(i = 1,2,\cdots,r;r < n)$ 是 n 维实向量，且 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 线性无关 — 向量，试判断向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r},\beta$ 的线性相关性. [《大学数学竞赛指导》 | 线性方程组]
- 例12.5 已知向量组 $\mathbf{\beta}_{1} = \lbrack 0,1, - 1\rbrack^{T},\ma — 方法 1 $\alpha_{1}$ 和 $\alpha_{2}$ 线性无关，且 $\alpha_{3} = 3\alpha_{1} + 2\alpha_{2}$ ，所以向量组 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性相关，且秩为 $2,\alpha_{1},\alp [《大学数学竞赛指导》 | 线性方程组]

---
*字符数: 7121 | 切片: zhidao_vol1_ch010*
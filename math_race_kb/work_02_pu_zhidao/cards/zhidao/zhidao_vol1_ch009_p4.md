# 卡片: zhidao_vol1_ch009_p4
来源书名: 《大学数学竞赛指导》
章节: 线性代数
卷/分册: vol1 | 片段: _p4
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{bmatrix}
2 & - 1 & - 2 & 3 \\
 - 4 & 2 & 4 & - 6 \\
0 & 0 & 0 & 0 \\
6 & - 3 & - 6 & 9
\end{bmatrix},
$$
- $$
\begin{bmatrix}
3 & 4 & 0 & 0 \\
4 & - 3 & 0 & 0 \\
0 & 0 & - 1 & 0 \\
0 & 0 & 0 & 2
\end{bmatrix}.
$$
- $$
\begin{aligned}
\begin{bmatrix}
3 & 1 \\
0 & 3
\end{bmatrix}^{n} & = (\mathbf{A} + \mathbf{B})^{n} = \sum_{k = 0}^{n}C_{n}^{k}\mathbf{A}^{n - k}\mathbf{B}^{k} \\
 & = C_{n}^{0}\mathbf{A}^{n}\mathbf{B}^{0} + C_{n}^{1}\mathbf{A}^{n - 1}\mathbf{B} + C_{n}^{2}\mathbf{A}^{n - 2}\mathbf{B}^{2} + \ldots + C_{n}^{n}\mathbf{B}^{n}.
\end{aligned}
$$
- $$
\begin{aligned}
 & \begin{bmatrix}
3 & 1 \\
0 & 3
\end{bmatrix}^{n} = \mathbf{A}^{n} + n\mathbf{A}^{n - 1}\begin{bmatrix}
0 & 1 \\
0 & 0
\end{bmatrix} \\
 & \quad\quad = \begin{bmatrix}
3^{n} & 0 \\
0 & 3^{n}
\end{bmatrix} + \begin{bmatrix}
n3^{n - 1} & 0 \\
0 & n3^{n - 1}
\end{bmatrix}\begin{bmatrix}
0 & 1 \\
0 & 0
\end{bmatrix} \\
 & \quad\quad = \begin{bmatrix}
3^{n} & 0 \\
0 & 3^{n}
\end{bmatrix} + \begin{bmatrix}
0 & n3^{n - 1} \\
0 & 0
\end{bmatrix} = \begin{bmatrix}
3^{n} & n3^{n - 1} \\
0 & 3^{n}
\end{bmatrix}.
\end{aligned}
$$
- $$
\mathbf{A} = \begin{bmatrix}
2 & 0 & 0 \\
 - 3 & 2 & 0 \\
4 & 1 & 2
\end{bmatrix},\mathbf{B} = \begin{bmatrix}
0 & 0 & 0 \\
 - 3 & 0 & 0 \\
4 & 1 & 0
\end{bmatrix},
$$
- $$
\mathbf{A} = \mathbf{B} + 2\mathbf{E},\quad\mathbf{B}^{2} = \begin{bmatrix}
0 & 0 & 0 \\
0 & 0 & 0 \\
 - 3 & 0 & 0
\end{bmatrix},\quad\mathbf{B}^{3} = \mathbf{0}.
$$
- $$
\begin{aligned}
 & \mathbf{A}^{n} = (\mathbf{B} + 2\mathbf{E})^{n} = \sum_{k = 0}^{n}C_{n}^{k}\mathbf{B}^{k}(2\mathbf{E})^{n - k} \\
 & \quad = C_{n}^{0}\mathbf{B}^{0}(2\mathbf{E})^{n} + C_{n}^{1}\mathbf{B}^{1}(2\mathbf{E})^{n - 1} + C_{n}^{2}\mathbf{B}^{2}(2\mathbf{E})^{n - 2} \\
 & \quad = \begin{bmatrix}
2^{n} & 0 & 0 \\
 - 3n \cdot 2^{n - 1} & 2^{n} & 0 \\
n(19 - 3n) \cdot 2^{n - 3} & n \cdot 2^{n - 1} & 2^{n}
\end{bmatrix}.
\end{aligned}
$$
- $$
\begin{aligned}
 & \begin{bmatrix}
2 & - 1 & - 2 & 3 \\
 - 4 & 2 & 4 & - 6 \\
0 & 0 & 0 & 0 \\
6 & - 3 & - 6 & 9
\end{bmatrix}^{n} = \left( \begin{bmatrix}
1 \\
 - 2 \\
0 \\
3
\end{bmatrix}\lbrack 2, - 1, - 2,3\rbrack \right)^{n} \\
 & \quad\quad = \left( \lbrack 2, - 1, - 2,3\rbrack\begin{bmatrix}
1 \\
 - 2 \\
0 \\
3
\end{bmatrix} \right)^{n - 1}\begin{bmatrix}
1 \\
 - 2 \\
0 \\
3
\end{bmatrix}\lbrack 2, - 1, - 2,3\rbrack
\end{aligned}
$$
- $$
= 13^{n - 1}\begin{bmatrix}
2 & - 1 & - 2 & 3 \\
 - 4 & 2 & 4 & - 6 \\
0 & 0 & 0 & 0 \\
6 & - 3 & - 6 & 9
\end{bmatrix}.
$$
- $$
\mathbf{A}^{n} = \begin{bmatrix}
\begin{bmatrix}
3 & 4 \\
4 & - 3
\end{bmatrix}^{n} & 0 & 0 \\
0 & 0 \\
0 & 0
\end{bmatrix}\begin{bmatrix}
 - 1 & 0 \\
0 & 2
\end{bmatrix}^{n}
$$
- $$
= \left\{ \begin{matrix}
\begin{bmatrix}
5^{n} & 0 & 0 & 0 \\
0 & 5^{n} & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 2^{n}
\end{bmatrix}, & n = 2k, \\
\begin{bmatrix}
3 \times 5^{n - 1} & 4 \times 5^{n - 1} & 0 & 0 \\
4 \times 5^{n - 1} & - 3 \times 5^{n - 1} & 0 & 0 \\
0 & 0 & - 1 & 0 \\
0 & 0 & 0 & 2^{n}
\end{bmatrix}, & n = 2k + 1.
\end{matrix} \right.\
$$
- $$
\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix},\quad\mathbf{A} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix}\mathbf{P}^{- 1}.
$$
- $$
\begin{aligned}
 & \mathbf{A}^{n} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix}^{n}\mathbf{P}^{- 1} \\
 & \quad\quad = \frac{1}{9}\begin{bmatrix}
1 + 2^{n + 2} + 4 \times 3^{n} & 2 - 2^{n + 2} + 2 \times 3^{n} & 2 + 2^{n + 1} - 4 \times 3^{n} \\
2 - 2^{n + 2} + 2 \times 3^{n} & 4 + 2^{n + 2} + 3^{n} & 4 - 2^{n + 1} - 2 \times 3^{n} \\
2 + 2^{n + 1} - 4 \times 3^{n} & 4 - 2^{n + 1} - 2 \times 3^{n} & 4 + 2^{n} + 4 \times 3^{n}
\end{bmatrix}.
\end{aligned}
$$
- $$
\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
1 & & \\
 & 1 & \\
 & & - 1
\end{bmatrix},\quad\mathbf{A} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 1 & \\
 & & - 1
\end{bmatrix}\mathbf{P}^{- 1}.
$$
- $$
\mathbf{A}^{n} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 1 & \\
 & & - 1
\end{bmatrix}^{n}\mathbf{P}^{- 1} = \begin{bmatrix}
1 & 0 & 0 \\
0 & \frac{1}{2} + \frac{1}{2}( - 1)^{n} & - \frac{1}{2} + \frac{1}{2}( - 1)^{n} \\
0 & - \frac{1}{2} + \frac{1}{2}( - 1)^{n} & \frac{1}{2} + \frac{1}{2}( - 1)^{n}
\end{bmatrix}.
$$
- $$
\begin{matrix}
\mathbf{P}^{- 1}\mathbf{A}\mathbf{P} = \begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix},\quad\mathbf{A} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix}\mathbf{P}^{- 1}. \\
\mathbf{A}^{n} = \frac{1}{6}\begin{bmatrix}
2 + 2^{n} + 3^{n + 1} & 2 - 2^{n + 1} & - 2 - 2^{n} + 3^{n + 1} \\
2 - 2^{n + 1} & 2 + 2^{n + 2} & - 2 + 2^{n + 1} \\
 - 2 - 2^{n} + 3^{n + 1} & - 2 + 2^{n + 1} & 2 + 2^{n} + 3^{n + 1}
\end{bmatrix}.
\end{matrix}
$$
- $$
\begin{matrix}
 \mid \lambda E - A \mid = (\lambda - \lambda_{1})^{t_{1}}(\lambda - \lambda_{2})^{t_{2}}\ldots(\lambda - \lambda_{s})^{t_{s}}, \\
\lambda_{i} \neq \lambda_{j}(i \neq j),t_{1} + t_{2} + \ldots + t_{s} = n.
\end{matrix}
$$
- $$
\mathbf{P} = \begin{bmatrix}
\mathbf{\alpha}_{11} & \ldots & \mathbf{\alpha}_{1t_{1}} & \mathbf{\alpha}_{21} & \ldots & \mathbf{\alpha}_{2t_{2}} & \ldots & \mathbf{\alpha}_{s1} & \ldots & \mathbf{\alpha}_{st_{s}}
\end{bmatrix},
$$
- $$
\begin{aligned}
 & \mathbf{A} = \mathbf{P}\begin{bmatrix}
\lambda_{1} & & & & & & & & \\
 & \ddots & & & & & & & \\
 & & \lambda_{1} & & & & & & \\
 & & & \lambda_{2} & & & & & \\
 & & & & \ddots & & & & \\
 & & & & & \lambda_{2} & & & \\
 & & & & & \ddots & & \\
 & & & & & & \lambda_{s} & \\
 & & & & & & \ddots \\
 & & & & & & & \lambda_{s}
\end{bmatrix}\mathbf{P}^{- 1} \\
 & = \mathbf{P}\begin{bmatrix}
\lambda_{1}\mathbf{E}_{t_{1}} & & & \\
 & \lambda_{2}\mathbf{E}_{t_{2}} & \\
 & & \ddots \\
 & & \lambda_{s}\mathbf{E}_{t_{s}}
\end{bmatrix}\mathbf{P}^{- 1}.
\end{aligned}
$$
- $$
\mathbf{P} = \mathbf{Q}\begin{bmatrix}
\mathbf{C}_{1} & & & \\
 & \mathbf{C}_{2} & & \\
 & & \ddots & \\
 & & & \mathbf{C}_{s}
\end{bmatrix}.
$$

## 二级结论与解题套路
- 例10.11 $\mathbf{A}$ 为 $n(n \geq 3)$ 阶非零实矩阵， $A_{ij}$ 为 $\mathbf{A}$ 中元素 $a_{ij}$ 的代数余子式，则有下列结论：
- 注 在这个例题中, 特征向量可以取不同的, 但 $\mathbf{A}$ 是唯一的. 一般地, 设 $n$ 阶方阵 $\mathbf{A}$ 是可以对角化的, 且

## 典型例题一句话思路索引 (书名 | 章节)
- 例10.11 $\mathbf{A}$ 为 $n(n \geq 3)$ 阶非零实矩阵， $A_{ij}$ 为 $\mathbf{A}$ 中元素 $a_{ij}$ 的代数余子式，则有下列结论 — (1) 当 $a_{ij} = A_{ij}$ 时, 有 $\mathbf{A}^{T} = \mathbf{A}^{*}$ , 则 ${\mathbf{A}\mathbf{A}}^{T} = {\mathbf{A}\mathbf{A}}^{*} = |\mathbf{A}|\mathbf{E}$ [《大学数学竞赛指导》 | 线性代数]
- 例11.1 求下列方阵的 $n$ 次幂 — （1）归纳法， $\begin{bmatrix} [《大学数学竞赛指导》 | 线性代数]
- 例11.2 求下列各题中方阵 $\mathbf{A}$ 的 $n$ 次幂 — （1）令 $P = \left\lbrack \alpha_{1}\quad\alpha_{2}\quad\alpha_{3} \right\rbrack = \begin{bmatrix} [《大学数学竞赛指导》 | 线性代数]
- 例11.3 已知 $\mathbf{A} = \begin{bmatrix} — (思路待提炼) [《大学数学竞赛指导》 | 线性代数]

---
*字符数: 11713 | 切片: zhidao_vol1_ch009_p4*
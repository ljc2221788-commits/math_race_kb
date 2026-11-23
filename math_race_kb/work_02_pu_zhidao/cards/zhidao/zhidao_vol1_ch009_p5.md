# 卡片: zhidao_vol1_ch009_p5
来源书名: 《大学数学竞赛指导》
章节: 线性代数
卷/分册: vol1 | 片段: _p5
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $(\mathbf{A} + \mathbf{E})^{2}(\mathbf{A} - 2\mathbf{E}) = \mathbf{0}.$
- $r(\lambda) = 60\lambda^{2} + 83\lambda + 26,$
- $$
\begin{aligned}
\varphi(\mathbf{A}) & = r(\mathbf{A}) = 60\mathbf{A}^{2} + 83\mathbf{A} + 26\mathbf{E} \\
 & = 60\begin{bmatrix}
0 & 0 & 1 \\
2 & 3 & 0 \\
0 & 2 & 3
\end{bmatrix} + 83\begin{bmatrix}
0 & 1 & 0 \\
0 & 0 & 1 \\
2 & 3 & 0
\end{bmatrix} + 26\begin{bmatrix}
1 & 0 & 0 \\
0 & 1 & 0 \\
0 & 0 & 1
\end{bmatrix} \\
 & = \begin{bmatrix}
26 & 83 & 60 \\
120 & 206 & 83 \\
166 & 369 & 206
\end{bmatrix}.
\end{aligned}
$$
- $$
|\lambda E - A| = \left| \begin{matrix}
\lambda - 0.6 & - 0.5 \\
k & \lambda - 1.2
\end{matrix} \right| = \lambda^{2} - 1.8\lambda + (0.72 + 0.5k),
$$
- $\lambda_{1} = \frac{1.8 + \sqrt{0.36 - 2k}}{2},\quad\lambda_{2} = \frac{1.8 - \sqrt{0.36 - 2k}}{2}.$
- $$
\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
0.9 & 0 \\
1 & 0.9
\end{bmatrix},
$$
- $$
\begin{aligned}
\mathbf{x}_{i} & = \begin{bmatrix}
\mathbf{F}_{i} \\
C_{i}
\end{bmatrix} = \mathbf{A}^{i}\mathbf{x}_{0} = \mathbf{P}\begin{bmatrix}
0.9 & 0 \\
1 & 0.9
\end{bmatrix}^{i}\mathbf{P}^{- 1}\mathbf{x}_{0} \\
 & = \mathbf{P}\begin{bmatrix}
0.9^{i} & 0 \\
i0.9^{i - 1} & 0.9^{i}
\end{bmatrix}\mathbf{P}^{- 1}\mathbf{x}_{0} \rightarrow \mathbf{0},\quad i \rightarrow \infty.
\end{aligned}
$$
- $$
\mathbf{x}_{i} = \begin{bmatrix}
F_{i} \\
C_{i}
\end{bmatrix} = \mathbf{A}^{i}\mathbf{x}_{0} = \mathbf{P}\begin{bmatrix}
\lambda_{1} & 0 \\
0 & \lambda_{2}
\end{bmatrix}^{i}\mathbf{P}^{- 1}\mathbf{x}_{0} = \mathbf{P}\begin{bmatrix}
\lambda_{1}^{i} & 0 \\
0 & \lambda_{2}^{i}
\end{bmatrix}\mathbf{P}^{- 1}\mathbf{x}_{0} \rightarrow \mathbf{0},i \rightarrow \infty.
$$
- $$
\mathbf{x}_{i} = \begin{bmatrix}
F_{i} \\
C_{i}
\end{bmatrix} = \mathbf{A}^{i}\mathbf{x}_{0} = \mathbf{P}\begin{bmatrix}
\lambda_{1} & 0 \\
0 & \lambda_{2}
\end{bmatrix}^{i}\mathbf{P}^{- 1}\mathbf{x}_{0} = \mathbf{P}\begin{bmatrix}
\lambda_{1}^{i} & 0 \\
0 & \lambda_{2}^{i}
\end{bmatrix}\mathbf{P}^{- 1}\mathbf{x}_{0} \approx \mathbf{P}\begin{bmatrix}
\lambda_{1}^{i} & 0 \\
0 & 0
\end{bmatrix}\mathbf{P}^{- 1}\mathbf{x}_{0}.
$$
- $$
\mathbf{P} = \begin{bmatrix}
1 & 1 \\
0.6 + 2l & 0.6 - 2l
\end{bmatrix},\quad\mathbf{P}^{- 1} = - \frac{1}{4l}\begin{bmatrix}
0.6 - 2l & - 1 \\
 - 0.6 - 2l & 1
\end{bmatrix},
$$
- $$
\begin{aligned}
\mathbf{x}_{i} & \approx - \frac{1}{4l}\begin{bmatrix}
1 & 1 \\
0.6 + 2l & 0.6 - 2l
\end{bmatrix}\begin{bmatrix}
\lambda_{1}^{i} & 0 \\
0 & 0
\end{bmatrix}\begin{bmatrix}
0.6 - 2l & - 1 \\
 - 0.6 - 2l & 1
\end{bmatrix}\begin{bmatrix}
F_{0} \\
C_{0}
\end{bmatrix} \\
 & \approx \frac{\lambda_{1}^{i}}{4l}\begin{bmatrix}
200l + 940 \\
(0.6 - 2l)(940 - 200l)
\end{bmatrix}.
\end{aligned}
$$
- $\lambda^{n}\det(\lambda E_{m} - AB) = \lambda^{m}\det(\lambda E_{n} - BA).$
- $$
\begin{bmatrix}
\mathbf{E}_{m} & - \mathbf{A} \\
\mathbf{0} & \mathbf{E}_{n}
\end{bmatrix}\begin{bmatrix}
\mathbf{A}\mathbf{B} & \mathbf{0} \\
\mathbf{B} & \mathbf{0}
\end{bmatrix} = \begin{bmatrix}
\mathbf{0} & \mathbf{0} \\
\mathbf{B} & \mathbf{B}\mathbf{A}
\end{bmatrix}\begin{bmatrix}
\mathbf{E}_{m} & - \mathbf{A} \\
\mathbf{0} & \mathbf{E}_{n}
\end{bmatrix},
$$
- $$
\begin{aligned}
\det\left( \lambda E_{m + n} - \begin{bmatrix}
AB & 0 \\
B & 0
\end{bmatrix} \right) & = \det\left( \lambda E_{m + n} - \begin{bmatrix}
E_{m} & - A \\
0 & E_{n}
\end{bmatrix}^{- 1}\begin{bmatrix}
0 & 0 \\
B & BA
\end{bmatrix}\begin{bmatrix}
E_{m} & - A \\
0 & E_{n}
\end{bmatrix} \right) \\
 & = \det\left( \lambda E_{m + n} - \begin{bmatrix}
0 & 0 \\
B & BA
\end{bmatrix} \right),
\end{aligned}
$$
- $$
\det\left( \begin{bmatrix}
\lambda E_{m} - AB & 0 \\
 - B & \lambda E_{n}
\end{bmatrix} \right) = \det\left( \begin{bmatrix}
\lambda E_{m} & 0 \\
 - B & \lambda E_{n} - BA
\end{bmatrix} \right),
$$
- $\lambda^{n}\det(\lambda E_{m} - AB) = \lambda^{m}\det(\lambda E_{n} - BA).$
- $\lambda = \frac{1}{b - a},\quad\mu = \frac{1}{(a - b)\lbrack(n - 1)a + b\rbrack},$
- $$
\mathbf{A}^{- 1} = \mu\begin{bmatrix}
(2 - n)a - b & a & \ldots & a \\
a & (2 - n)a - b & \ldots & a \\
 \vdots & \vdots & & \vdots \\
a & a & a & (2 - n)a - b
\end{bmatrix}.
$$
- $x_{1} + x_{2} + \ldots + x_{n} = 0,\quad\alpha_{1} = \lbrack - 1,1,0,\ldots,0\rbrack^{T},$
- $\mathbf{\alpha}_{2} = \lbrack - 1,0,1,\ldots,0\rbrack^{T},\quad\ldots,\quad\mathbf{\alpha}_{n - 1} = \lbrack - 1,0,\ldots,0,1\rbrack^{T};$

## 二级结论与解题套路
- 凯莱(Hamilton-Cayley)定理有
- 注 这个结论说明 AB 与 BA 有相同的非零特征值. 当然, 如果只要证明 AB 与 BA 有相同的非零特征值, 可以采用定义方法证明.
- 证 必要性 用Hamilton-Cayley定理. 充分性 利用常数项不为0, 移项变形.
- 例11.10 设 $\mathbf{A} \in \mathbb{R}^{m \times n},r(\mathbf{A}) = r$ . 任取 $\mathbf{A}$ 的 $k(k \leq r)$ 个线性无关行和 $k$ ( $k \leq r$ ) 个线性无关列, 它们交叉处的元素构成的 $k$ 阶子式是否一定不为 0? $k = r$ 时结论如何, 并证明你的结论.
- 证 方法1 由

## 典型例题一句话思路索引 (书名 | 章节)
- 例11.4 设 $\mathbf{A}$ 是 $n$ 阶方阵， $\lambda_{1},\lambda_{2}$ 是 $\mat — 明： $\mathbf{\xi}_{1},\mathbf{\xi}_{2},\mathbf{\eta}_{1},\mathbf{\eta}_{2}$ 线性无关 [《大学数学竞赛指导》 | 线性代数]
- 例11.5 设 $\mathbf{A}$ 为 $n$ 阶实矩阵， ${\mathbf{A}\mathbf{A}}^{T} = \mathbf{E},|\mathbf{A}| < 0$ ，试求 $(\mathbf{A}^{- 1})^{*}$ 的一个特征值 — 由于 $(\mathbf{A}^{- 1})^{*} = (\mathbf{A}^{*})^{- 1}$ , 故可先算 $\mathbf{A}^{*}$ 的特征值, 而这又只需算出 $\mathbf{A}$ 的特征值及 $|\mathbf{A}|$ . 因为 ${\mathbf{A}\mathbf{ [《大学数学竞赛指导》 | 线性代数]
- 例11.6 令 $F_{i}$ 是在时刻 $i$ 某地区狐狸的数目， $C_{i}$ 是同一地区鸡的数目 — 令 $x_{i} = \begin{bmatrix} [《大学数学竞赛指导》 | 线性代数]
- 例11.7 设 $\mathbf{A} \in \mathbb{R}^{m \times n},\mathbf{B} \in \mathbb{R}^{n \times m}$ , 试证 — $$\lambda^{n}\det(\lambda E_{m} - AB) = \lambda^{m}\det(\lambda E_{n} - BA).$$ [《大学数学竞赛指导》 | 线性代数]
- 例11.8 设 $\mathbf{A}$ 是 $n$ 阶方阵, $\mathbf{A}$ 可逆的充分必要条件是存在常数项不为 — 必要性 用Hamilton-Cayley定理. 充分性 利用常数项不为0, 移项变形. [《大学数学竞赛指导》 | 线性代数]
- 例11.9 设 $\mathbf{A} = \begin{bmatrix} — （1）利用初等行变换 [《大学数学竞赛指导》 | 线性代数]
- 例11.10 设 $\mathbf{A} \in \mathbb{R}^{m \times n},r(\mathbf{A}) = r$ — 明你的结论. [《大学数学竞赛指导》 | 线性代数]
- 例11.11 若 $\mathbf{A},\mathbf{B}$ 为同阶方阵，则 $r(\mathbf{AB} - \mathbf{E}) \leq r(\mathbf{A} - \mathbf{E}) + r(\mathbf{B} - \mathbf{E}) — 方法1 由 [《大学数学竞赛指导》 | 线性代数]

---
*字符数: 11738 | 切片: zhidao_vol1_ch009_p5*
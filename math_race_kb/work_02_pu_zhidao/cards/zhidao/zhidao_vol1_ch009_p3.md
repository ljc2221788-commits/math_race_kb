# 卡片: zhidao_vol1_ch009_p3
来源书名: 《大学数学竞赛指导》
章节: 线性代数
卷/分册: vol1 | 片段: _p3
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
\left| \begin{matrix}
\mathbf{A} & \mathbf{\beta} \\
\mathbf{\alpha}^{T} & a
\end{matrix} \right| & = \left| \begin{bmatrix}
\mathbf{E} & \mathbf{0} \\
 - \mathbf{\alpha}^{T}\mathbf{A}^{- 1} & \mathbf{E}
\end{bmatrix}\begin{bmatrix}
\mathbf{A} & \mathbf{\beta} \\
\mathbf{\alpha}^{T} & a
\end{bmatrix} = \begin{bmatrix}
\mathbf{A} & \mathbf{\beta} \\
\mathbf{\alpha}^{T} & a - \mathbf{\alpha}^{T}\mathbf{A}^{- 1}\mathbf{\beta}
\end{bmatrix} \right| \\
 & = a|\mathbf{A}| - \mathbf{\alpha}^{T}\mathbf{A}^{*}\mathbf{\beta}.
\end{aligned}
$$
- $$
\mathbf{A} = \begin{bmatrix}
d & b & b & \ldots & b \\
c & x - a & 0 & \ldots & 0 \\
c & 0 & x - a & \ldots & 0 \\
 \vdots & \vdots & \vdots & & \vdots \\
c & 0 & 0 & \ldots & x - a
\end{bmatrix},\quad\mathbf{\alpha} = \begin{bmatrix}
0 \\
1 \\
 \vdots \\
1
\end{bmatrix},\quad\mathbf{\beta} = \begin{bmatrix}
0 \\
a \\
 \vdots \\
a
\end{bmatrix}.
$$
- $$
T_{n} = \left| \begin{matrix}
d & b & b & \ldots & b \\
c & x & a & \ldots & a \\
c & a & x & \ldots & a \\
 \vdots & \vdots & \vdots & & \vdots \\
c & a & a & \ldots & a
\end{matrix} \right|.
$$
- $T_{n} = (ad - bc)(x - a)^{n - 2},\quad n \geq 2,$
- $$
\begin{aligned}
D_{n} & = \left| \begin{matrix}
d & b & b & \ldots & b \\
c & x & a & \ldots & a \\
c & a & x & \ldots & a \\
 \vdots & \vdots & \vdots & & \vdots \\
c & a & a & \ldots & x
\end{matrix} \right| = \left| \begin{matrix}
d & b & b & \ldots & b + 0 \\
c & x & a & \ldots & a + 0 \\
c & a & x & \ldots & a + 0 \\
 \vdots & \vdots & \vdots & & \vdots \\
c & a & a & \ldots & a + (x - a)
\end{matrix} \right| \\
 & = (x - a)D_{n - 1} + T_{n}.
\end{aligned}
$$
- $D_{n} = (x - a)^{n - 2}\left\lbrack dx - bc + (n - 2)(ad - bc) \right\rbrack,\quad n \geq 2,$
- $D_{n} = (x - a)^{n - 2}\left\lbrack dx + (n - 2)ad - (n - 1)bc \right\rbrack,\quad n \geq 2.$
- $$
f(y_{1},y_{2},\ldots,y_{n}) = \left| \begin{matrix}
a_{11} & a_{12} & \ldots & a_{1n} & y_{1} \\
a_{21} & a_{22} & \ldots & a_{2n} & y_{2} \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n1} & a_{n2} & \ldots & a_{nn} & y_{n} \\
y_{1} & y_{2} & \ldots & y_{n} & 0
\end{matrix} \right|
$$
- $$
\begin{aligned}
f(y_{1},y_{2},\ldots,y_{n}) & = \left| \begin{matrix}
a_{11} & a_{12} & \ldots & a_{1n} & y_{1} \\
a_{21} & a_{22} & \ldots & a_{2n} & y_{2} \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n1} & a_{n2} & \ldots & a_{nn} & y_{n} \\
y_{1} & y_{2} & \ldots & y_{n} & 0
\end{matrix} \right| \\
 & = \left| \begin{matrix}
A & Y \\
Y^{T} & 0
\end{matrix} \right| = \left| \begin{matrix}
A & Y \\
Y^{T} & 0
\end{matrix} \right|\left| \begin{matrix}
E & - A^{- 1}Y \\
0 & 1
\end{matrix} \right| \\
 & = \left| \begin{matrix}
A & 0 \\
Y^{T} & - Y^{T}A^{- 1}Y
\end{matrix} \right| = - (Y^{T}A^{- 1}Y)|A| < 0.
\end{aligned}
$$
- $$
\mathbf{A}_{n - 1} = \begin{bmatrix}
a_{11} & a_{12} & \ldots & a_{1,n - 1} \\
a_{21} & a_{22} & \ldots & a_{2,n - 1} \\
 \vdots & \vdots & & \vdots \\
a_{n - 1,1} & a_{n - 1,2} & \ldots & a_{n - 1,n - 1}
\end{bmatrix}
$$
- $$
f_{n - 1}\left( y_{1},y_{2},\ldots,y_{n - 1} \right) = \left| \begin{matrix}
a_{11} & \ldots & a_{1,n - 1} & y_{1} \\
 \vdots & & \vdots & \vdots \\
a_{n - 1,1} & \ldots & a_{n - 1,n - 1} & y_{n - 1} \\
y_{1} & \ldots & y_{n - 1} & 0
\end{matrix} \right|
$$
- $$
\begin{aligned}
\left| \mathbf{A} \right| & = \left| \begin{matrix}
a_{11} & \ldots & a_{1,n - 1} & a_{1n} \\
 \vdots & & \vdots & \vdots \\
a_{n - 1,1} & \ldots & a_{n - 1,n - 1} & a_{n - 1,n} \\
a_{n1} & \ldots & a_{n,n - 1} & 0
\end{matrix} \right| + \left| \begin{matrix}
a_{11} & \ldots & a_{1,n - 1} & 0 \\
 \vdots & & \vdots & \vdots \\
a_{n - 1,1} & \ldots & a_{n - 1,n - 1} & 0 \\
a_{n1} & \ldots & a_{n,n - 1} & a_{nn}
\end{matrix} \right| \\
 & = f_{n - 1}(a_{1n},a_{2n},\ldots,a_{n - 1,n}) + a_{nn}\left| \mathbf{A}_{n - 1} \right|,
\end{aligned}
$$
- $\left| \mathbf{A} \right| \leq a_{nn}\left| \mathbf{A}_{n - 1} \right| \leq a_{nn}a_{n - 1,n - 1}\left| \mathbf{A}_{n - 2} \right| \leq \ldots \leq a_{nn}a_{n - 1,n - 1}\ldots a_{22}a_{11}.$
- $\mid \text{B} \mid^{2} \leq \prod_{i = 1}^{n}(b_{1i}^{2} + b_{2i}^{2} + \ldots + b_{ni}^{2}).$
- $\mid \text{B} \mid^{2} \leq \prod_{j = 1}^{n}(b_{j1}^{2} + b_{j2}^{2} + \ldots + b_{jn}^{2}).$
- $|\det A| \leq \sum_{\lbrack i_{1}i_{2}\ldots i_{n}\rbrack}^{}|a_{1i_{1}}||a_{2i_{2}}|\ldots|a_{ni_{n}}| \leq \prod_{i = 1}^{n}{\sum_{j = 1}^{n}|}a_{ij}| < 1.$
- $A\xi = \lambda\xi,$
- $$
\begin{bmatrix}
a_{11} & a_{12} & \ldots & a_{1n} \\
a_{21} & a_{22} & \ldots & a_{2n} \\
 \vdots & \vdots & & \vdots \\
a_{n1} & a_{n2} & \ldots & a_{nn}
\end{bmatrix}\begin{bmatrix}
x_{1} \\
x_{2} \\
 \vdots \\
x_{n}
\end{bmatrix} = \lambda\begin{bmatrix}
x_{1} \\
x_{2} \\
 \vdots \\
x_{n}
\end{bmatrix},
$$
- $$
\left\{ \begin{matrix}
a_{11}x_{1} + a_{12}x_{2} + \ldots + a_{1n}x_{n} = \lambda x_{1}, \\
a_{21}x_{1} + a_{22}x_{2} + \ldots + a_{2n}x_{n} = \lambda x_{2}, \\
 \vdots \\
a_{n1}x_{1} + a_{n2}x_{2} + \ldots + a_{nn}x_{n} = \lambda x_{n}.
\end{matrix} \right.\
$$
- $|\lambda| = \left| \lambda\frac{x_{k}}{x_{k}} \right| = \left| \frac{\sum_{j = 1}^{n}a_{kj}x_{j}}{x_{k}} \right| \leq \sum_{j = 1}^{n}|a_{kj}|\frac{|x_{j}|}{|x_{k}|} \leq \sum_{j = 1}^{n}|a_{kj}|.$

## 二级结论与解题套路
- (3) 方法 1 $D_{n} = |A + \alpha\beta^{T}|$ . 其中
- 方法2 记 $T_{n}$ 为 $D_{n}$ 中把第 $n$ 行 $n$ 列元素 $x$ 换为 $a$ 所得的行列式，即
- 方法3 $D_{n}$ 中第 $i(2 \leq i \leq n - 1)$ 行减去第 $i + 1$ 行，第 $i(2 \leq i \leq n - 1)$ 行提出 $(x - a)$ ，再按照第1列展开.
- 注 阿达马(Hadamard)不等式：设 $\mathbf{B} = \lbrack b_{ij}\rbrack$ 为 $n$ 阶实可逆矩阵，则
- 证 方法1 由于 $|\mathbf{A}| = \sum_{\lbrack i_{1}i_{2}\cdots i_{n}\rbrack}^{}( - 1)^{\tau\lbrack i_{1}i_{2}\cdots i_{n}\rbrack}a_{1i_{1}}a_{2i_{2}}\cdots a_{ni_{n}}$ ，所以
- 方法 2 设 $\lambda$ 是 A 的任意一个特征值, 其对应的特征向量为 $\mathbf{\xi} = (x_{1},x_{2},\cdots,x_{n})^{T}$ , 则
- 方法3 由 $\sum_{j = 1}^{n}|a_{ij}| < 1$ ，可得 $\sum_{j = 1}^{n}|a_{ij}|^{2} < 1$ ，利用阿达马不等式即得结论.
- 故 $f(x) = |\mathbf{B}| \neq 0(0 \leq x \leq 1)$ . 由于 $f(0) > 0$ , 若 $f(1) = |\mathbf{A}| < 0$ , 由连续函数界值定理得矛盾. 问题得证.
- 假设 $|\mathbf{A} + \mathbf{D}| < 0$ ，因为 $f(0) = |\mathbf{D}| > 0,f(1) = |\mathbf{A} + \mathbf{D}| < 0$ ，由介值定理可知，存在 $x_{0} \in (0,1)$ ，使得 $f(x_{0}) = |x_{0}\mathbf{A} + \mathbf{D}| = 0.$ 但是，
- $X^{T}(A^{T}A + B)X = X^{T}A^{T}AX + X^{T}BX = (AX)^{T}(AX) + 0 = (AX)^{T}(AX) > 0.$ 假设 $\lambda$ 是 $A^{T}A + B$ 的一个实特征值， $\alpha$ 是其对应的实特征向量，则由已经证明的结论有 $\alpha^{T}(A^{T}A + B)\alpha > 0$ ，即 $\lambda\alpha^{T}\alpha > 0$
- 进一步，由行列式展开定理得 $|\mathbf{A}| = \sum_{i = 1}^{n}a_{ij}A_{ij}$ . 当 $a_{ij} = A_{ij}$ 时，有 $|\mathbf{A}| = \sum_{i = 1}^{n}a_{ij}^{2}$ .

## 典型例题一句话思路索引 (书名 | 章节)
- 例10.5 设 $\mathbf{A}$ 是正定矩阵，则 — 先证若二次型 $\sum_{i = 1}^{n}{\sum_{i = 1}^{n}a_{ij}}x_{i}x_{j} = X^{T}AX$ 是正定二次型, 则 [《大学数学竞赛指导》 | 线性代数]
- 例 10.6 设 n 阶实矩阵 $A = \lbrack a_{ij}\rbrack$ ，若 $\sum_{j = 1}^{n}|a_{ij}| < 1,i = 1,2,\cdots,n$ ，则 $|\det A| < 1$ — 方法1 由于 $|\mathbf{A}| = \sum_{\lbrack i_{1}i_{2}\cdots i_{n}\rbrack}^{}( - 1)^{\tau\lbrack i_{1}i_{2}\cdots i_{n}\rbrack}a_{1i_{1}}a_{2i_{2}}\cdots a_{ [《大学数学竞赛指导》 | 线性代数]
- 例 10.7 设 $A = \lbrack a_{ij}\rbrack \in R^{n \times n}$ ，如果 A 的元素满足： $|a_{ii}| > \sum_{\substack{j = 1 \\ j \neq i}}^{n}|a_{ij}|(i = 1,2,\cdots,n)$ ，则 A 可逆 — 反证法, 若 $\mathbf{A}$ 不是可逆矩阵, 则存在非零列向量 $x = \lbrack x_{1},x_{2},\cdots,x_{n}\rbrack^{T}$ , 使得 $Ax = 0$ . 取 $|x_{i}| = \max\{|x_{1}|,|x_{2}|,\cdots,|x_{n [《大学数学竞赛指导》 | 线性代数]
- 例10.8 设 $\mathbf{A}$ 为(实)反对称阵， $\mathbf{D}$ 为对角元全大于0的对角阵，则 $|\mathbf{A} + \mathbf{D}| \neq 0$ ，且还有 $|\mathbf{A} + \mathbf{D}| > 0$ — （1）反证，若 $|A + D| = 0$ ，则 $(A + D)X = 0$ 有非零解，设 $X_{1}$ 是其一个非零解 [《大学数学竞赛指导》 | 线性代数]
- 例 10.9 (1) 设 A 是 n 阶实矩阵, 试证: A 对称当且仅当 $AA^{T} = A^{2}$ — A 对称当且仅当 $AA^{T} = A^{2}$ . [《大学数学竞赛指导》 | 线性代数]
- 例 10.10 设 A, B 均为 n 阶方阵, $A_{ij}$ 为 A 中元素 $a_{ij}$ 的代数余子式, 且 $\mathbf{AB} = (\mathbf{B} - \mathbf{A}^{*})\mathbf{A}$ — 明: $|A| = 0$ ; 当 $a_{ij} = A_{ij}$ 时, 如果 A 为实矩阵, 则 A = 0. [《大学数学竞赛指导》 | 线性代数]

---
*字符数: 11744 | 切片: zhidao_vol1_ch009_p3*
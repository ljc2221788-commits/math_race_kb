# 卡片: zhidao_vol2_ch003_p2
来源书名: 《大学数学竞赛指导》
章节: 若尔当标准形
卷/分册: vol2 | 片段: _p2
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
2 & & \\
 & 2 & \\
 & & 6
\end{bmatrix}.
$$
- $$
\mathbf{J} = \begin{bmatrix}
\lambda_{1} & & & & \\
\varepsilon_{1} & \lambda_{2} & & & \\
 & \varepsilon_{2} & \lambda_{3} & & \\
 & & \ddots & \ddots & \\
 & & & \varepsilon_{n - 1} & \lambda_{n}
\end{bmatrix},
$$
- $$
\mathbf{D} = \begin{bmatrix}
a_{1} & a_{2} & a_{3} & \ldots & a_{n - 1} & a_{n} \\
a_{n} & a_{1} & a_{2} & \ldots & a_{n - 2} & a_{n - 1} \\
a_{n - 1} & a_{n} & a_{1} & \ldots & a_{n - 3} & a_{n - 2} \\
 \vdots & \vdots & \vdots & & \vdots & \vdots \\
a_{3} & a_{4} & a_{5} & \ldots & a_{1} & a_{2} \\
a_{2} & a_{3} & a_{4} & \ldots & a_{n} & a_{1}
\end{bmatrix}
$$
- $$
\Delta = \begin{bmatrix}
1 & 1 & 1 & \ldots & 1 \\
1 & \varepsilon & \varepsilon^{2} & \ldots & \varepsilon^{n - 1} \\
1 & \varepsilon^{2} & \varepsilon^{4} & \ldots & \varepsilon^{2(n - 1)} \\
 \vdots & \vdots & \vdots & & \vdots \\
1 & \varepsilon^{n - 1} & \varepsilon^{2(n - 1)} & \ldots & \varepsilon^{(n - 1)(n - 1)}
\end{bmatrix},
$$
- $$
\mathbf{D}\Delta = \begin{bmatrix}
f(1) & f(\varepsilon) & f\left( \varepsilon^{2} \right) & \ldots & f\left( \varepsilon^{n - 1} \right) \\
f(1) & \varepsilon f(\varepsilon) & \varepsilon^{2}f\left( \varepsilon^{2} \right) & \ldots & \varepsilon^{n - 1}f\left( \varepsilon^{n - 1} \right) \\
f(1) & \varepsilon^{2}f(\varepsilon) & \varepsilon^{4}f\left( \varepsilon^{2} \right) & \ldots & \varepsilon^{2(n - 1)}f\left( \varepsilon^{n - 1} \right) \\
 \vdots & \vdots & \vdots & & \vdots \\
f(1) & \varepsilon^{n - 1}f(\varepsilon) & \varepsilon^{2(n - 1)}f\left( \varepsilon^{2} \right) & \ldots & \varepsilon^{(n - 1)(n - 1)}f\left( \varepsilon^{n - 1} \right)
\end{bmatrix}.
$$
- $$
= \Delta\begin{bmatrix}
f(\varepsilon_{0}) & & & \\
 & f(\varepsilon_{1}) & & \\
 & & \ddots & \\
 & & & f(\varepsilon_{n - 1})
\end{bmatrix}.
$$
- $$
\mathbf{C}^{- 1}\mathbf{AC} = \begin{bmatrix}
\lambda_{1} & & & \\
 & \lambda_{2} & & \\
 & & \ddots & \\
 & & & \lambda_{n}
\end{bmatrix}.
$$
- $f(\varepsilon_{i}) = \lambda_{i},\quad i = 1,2,\ldots,n.$
- $$
\mathbf{D} = \begin{bmatrix}
a_{1} & a_{2} & a_{3} & \ldots & a_{n - 1} & a_{n} \\
a_{n} & a_{1} & a_{2} & \ldots & a_{n - 2} & a_{n - 1} \\
a_{n - 1} & a_{n} & a_{1} & \ldots & a_{n - 3} & a_{n - 2} \\
 \vdots & \vdots & \vdots & & \vdots & \vdots \\
a_{3} & a_{4} & a_{5} & \ldots & a_{1} & a_{2} \\
a_{2} & a_{3} & a_{4} & \ldots & a_{n} & a_{1}
\end{bmatrix},
$$
- $$
\mathbf{\Delta}^{- 1}\mathbf{D\Delta} = \begin{bmatrix}
f(\varepsilon_{0}) & & & \\
 & f(\varepsilon_{1}) & & \\
 & & \ddots & \\
 & & & f(\varepsilon_{n - 1})
\end{bmatrix} = \begin{bmatrix}
\lambda_{1} & & & \\
 & \lambda_{2} & & \\
 & & \ddots & \\
 & & & \lambda_{n}
\end{bmatrix} = \mathbf{C}^{- 1}\mathbf{AC}.
$$
- $$
\mathbf{A} = \begin{bmatrix}
a_{1} + b_{1} & a_{1} + b_{2} & \ldots & a_{1} + b_{n} \\
a_{2} + b_{1} & a_{2} + b_{2} & \ldots & a_{2} + b_{n} \\
 \vdots & \vdots & & \vdots \\
a_{n} + b_{1} & a_{n} + b_{2} & \ldots & a_{n} + b_{n}
\end{bmatrix}
$$
- $$
\mathbf{B} = \begin{bmatrix}
a_{1} & 1 \\
 \vdots & \vdots \\
a_{n} & 1
\end{bmatrix},\quad\mathbf{C} = \begin{bmatrix}
1 & \ldots & 1 \\
b_{1} & \ldots & b_{n}
\end{bmatrix},
$$
- $$
\begin{aligned}
 \mid \lambda E_{n} - BC \mid = & \lambda^{n - 2} \mid \lambda E_{2} - CB \mid = \lambda^{n - 2}\left| \begin{matrix}
\lambda - \sum_{i = 1}^{n}a_{i} & - 1 \\
0 & \lambda - \sum_{i = 1}^{n}b_{i}
\end{matrix} \right| \\
 = & \lambda^{n - 2}\left( \lambda - \sum_{i = 1}^{n}a_{i} \right)\left( \lambda - \sum_{i = 1}^{n}b_{i} \right).
\end{aligned}
$$
- $\left| \lambda\mathbf{E} - \mathbf{P}_{1}^{T}\mathbf{B}\mathbf{P}_{1} \right| = \left| \lambda\mathbf{P}_{1}^{T}\mathbf{A}\mathbf{P} - \mathbf{P}_{1}^{T}\mathbf{B}\mathbf{P}_{1} \right| = \left| \mathbf{P}_{1} \right|^{T}\left| \lambda\mathbf{A} - \mathbf{B} \right|\left| \mathbf{P}_{1} \right|,$
- $\mathbf{Q}^{T}\left( \mathbf{P}_{1}^{T}\mathbf{B}\mathbf{P}_{1} \right)\mathbf{Q} = diag\left( \lambda_{1},\lambda_{2},\ldots,\lambda_{n} \right),$
- $0 < \mathbf{x}^{T}(\mathbf{Q} + {\mathbf{x}\mathbf{x}}^{T})^{- 1}\mathbf{x} < 1.$
- $\mathbf{x}^{T}\left( \frac{\mathbf{Q} + {\mathbf{x}\mathbf{x}}^{T}}{\mathbf{x}^{T}\mathbf{x}} - \mathbf{E} \right)\mathbf{x} = \frac{\mathbf{x}^{T}\mathbf{Qx}}{\mathbf{x}^{T}\mathbf{x}} > 0,$
- $\mathbf{P}^{T}\mathbf{AP} = \mathbf{E}.$
- $\mathbf{Q}^{T}\left\lbrack \mathbf{P}^{T}(\mathbf{A}\mathbf{B})\mathbf{P} \right\rbrack\mathbf{Q} = \mathbf{D} = diag\left( \mu_{1},\ldots,\mu_{i},\ldots,\mu_{n} \right),$
- $\left( \mathbf{Q}^{T}\mathbf{P}^{T}\mathbf{A} \right)\mathbf{B}(\mathbf{PQ}) = \mathbf{D} = diag\left( \mu_{1},\ldots,\mu_{i},\ldots,\mu_{n} \right),$

## 二级结论与解题套路
- 注 如果方阵可逆,那么非0特征值的个数和秩都是n;如果方阵可以对角化,那么非0特征值的个数和秩相等.
- 注 下面是与该题相关的题.
- 注1 若 $A,B$ 是正定矩阵, $AB$ 不一定是正定矩阵, 因为 $AB$ 不一定是对称矩阵.
- 注2 设 $n$ 阶实对称阵 $\mathbf{A},\mathbf{B}$ 的特征值全大于 0, $\mathbf{A}$ 的特征向量都是 $\mathbf{B}$ 的特征向量, 则 $\mathbf{AB}$ 正定.
- 注3 $\mathbf{A},\mathbf{B}$ 为 $n$ 阶正定矩阵，则 $\mathbf{AB}$ 也为 $n$ 阶正定矩阵的充分必要条件是： $\mathbf{AB} = \mathbf{BA}$ ，即 $\mathbf{A}$ 与 $\mathbf{B}$ 可交换.
- 证 方法1 必要性 由于 $\mathbf{A},\mathbf{B},\mathbf{AB}$ 都是正定矩阵，所以知它们都是对称矩阵，因此有
- 方法 2 必要性同方法一,以下证明充分性.
- 注4 设 $\mathbf{A},\mathbf{B}$ 为实对称矩阵，且 $\mathbf{A}$ 为正定矩阵，证明：AB的特征值全是实数.
- 注5 设 $\mathbf{A}$ 是正定矩阵, $\mathbf{B}$ 是实反对称矩阵, 则 $\mathbf{AB}$ 的特征值的实部为零.

## 典型例题一句话思路索引 (书名 | 章节)
- 例15.12  — 明：复数方阵非0特征值的个数不大于其秩. [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.13 称形如 — 明: 方阵 $\mathbf{A}$ 在复数域上可以对角化的充分必要条件是 $\mathbf{A}$ 与某个循环矩阵相似. [《大学数学竞赛指导》 | 若尔当标准形]
- 例 15.14 设 $\alpha = \lbrack a_{1},a_{2},\cdots,a_{n}\rbrack^{T}$ 与 $\beta = \lbrack b_{1},b_{2},\cdots,b_{n}\rbrack^{T}$ 正交，求矩阵 — 令 [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.15 设 $\mathbf{A}$ 与 $\mathbf{B}$ 均为 $n$ 阶正定矩阵， — 明： $|x\mathbf{A} - \mathbf{B}| = 0$ 的根全大于0. [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.16 若 $Q$ 为 $n$ 阶正定矩阵， $x$ 为 $n$ 维非零列向量， — 明： [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.17 若 $\mathbf{A}$ 是正定矩阵， $\mathbf{AB}$ 是实对称矩阵，则 $\mathbf{AB}$ 是正定矩阵的充分必要条件是 $\mathbf{B}$ 的特征值全大于零 — 先证必要性. [《大学数学竞赛指导》 | 若尔当标准形]

---
*字符数: 11518 | 切片: zhidao_vol2_ch003_p2*
# 卡片: zhidao_vol2_ch003_p1
来源书名: 《大学数学竞赛指导》
章节: 若尔当标准形
卷/分册: vol2 | 片段: _p1
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $( - 1)^{k}a_{k} = \sum_{1 \leq i_{1} < \ldots < i_{k} \leq n}^{}\lambda_{i_{1}}\lambda_{i_{2}}\ldots\lambda_{i_{k}}.$
- $$
\begin{aligned}
|\lambda E - A| = & \left| \begin{matrix}
\lambda - a_{11} & - a_{12} & \ldots & - a_{1n} \\
 - a_{21} & \lambda - a_{22} & \ldots & - a_{2n} \\
 \vdots & \vdots & & \vdots \\
 - a_{n1} & - a_{n2} & \ldots & \lambda - a_{nn}
\end{matrix} \right| \\
 = & \left| \begin{matrix}
\lambda - a_{11} & 0 - a_{12} & \ldots & 0 - a_{1n} \\
0 - a_{21} & \lambda - a_{22} & \ldots & 0 - a_{2n} \\
 \vdots & \vdots & & \vdots \\
0 - a_{n1} & 0 - a_{n2} & \ldots & \lambda - a_{nn}
\end{matrix} \right|.
\end{aligned}
$$
- $a^{2} - 3b = \frac{1}{2}\lbrack(x_{1} - x_{2})^{2} + (x_{2} - x_{3})^{2} + (x_{1} - x_{3})^{2}\rbrack \geq 0.$
- $$
\mathbf{J} = \begin{bmatrix}
0 & & & & \\
\varepsilon_{1} & 0 & & & \\
 & \varepsilon_{2} & 0 & & \\
 & & \ddots & \ddots & \\
 & & & \varepsilon_{n - 1} & 0
\end{bmatrix},
$$
- $$
\begin{bmatrix}
0 & & & & \\
1 & 0 & & & \\
 & 1 & 0 & & \\
 & & \ddots & \ddots & \\
 & & & 1 & 0
\end{bmatrix}_{r \times r}^{r + 1} = \mathbf{0},
$$
- $\det(\mathbf{E} + \mathbf{A}) = \det(\mathbf{E} + \mathbf{J}) = 1.$
- $\mathbf{A}^{3} - t\mathbf{A}^{2} + t\mathbf{A} - \mathbf{E} = \mathbf{0}.$
- $$
\begin{aligned}
f(\lambda) & = (\lambda - \lambda_{1})(\lambda - \lambda_{2})(\lambda - \lambda_{3}) \\
 & = \lambda^{3} - (\lambda_{1} + \lambda_{2} + \lambda_{3})\lambda^{2} + (\lambda_{1}\lambda_{2} + \lambda_{2}\lambda_{3} + \lambda_{1}\lambda_{3})\lambda - \lambda_{1}\lambda_{2}\lambda_{3}.
\end{aligned}
$$
- $$
\begin{aligned}
\lambda_{1} + \lambda_{2} + \lambda_{3} & = 1 + \lambda_{2} + \lambda_{3},\lambda_{1}\lambda_{2} + \lambda_{2}\lambda_{3} + \lambda_{1}\lambda_{3} \\
 & = \lambda_{2}\lambda_{3} + \lambda_{1}(\lambda_{2} + \lambda_{3}) = 1 + \lambda_{2} + \lambda_{3},
\end{aligned}
$$
- $- (|\lambda_{2}| + |\lambda_{3}|) \leq \lambda_{2} + \lambda_{3} \leq |\lambda_{2}| + |\lambda_{3}|,$
- $- 2 \leq \lambda_{2} + \lambda_{3} \leq 2, - 1 \leq 1 + \lambda_{2} + \lambda_{3} \leq 3.$
- $$
\begin{aligned}
 & \mathbf{r}(\mathbf{A} + \mathbf{E}) + \mathbf{r}(\mathbf{A} - \mathbf{E}) \\
 & = \sum_{i}^{}\left\lbrack \mathbf{r}(\mathbf{J}_{i} + \mathbf{E}) + \mathbf{r}(\mathbf{J}_{i} - \mathbf{E}) \right\rbrack \\
 & = \sum_{\lambda_{i} = 1}^{}(n_{i} + n_{i} - 1) + \sum_{\lambda_{i} = - 1}^{}(n_{i} - 1 + n_{i}) + \sum_{\lambda_{i} \neq \pm 1}^{}2n_{i} \\
 & = 2n - (\lambda_{i}\text{取}1, - 1\text{的次数}) \geq n.
\end{aligned}
$$
- $$
\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
\mathbf{J}_{1} & & & \\
 & \mathbf{J}_{2} & & \\
 & & \ddots & \\
 & & & \mathbf{J}_{s}
\end{bmatrix},
$$
- $$
\mathbf{J}_{1} = \begin{bmatrix}
\lambda_{1} & & & & \\
\varepsilon_{1} & \lambda_{2} & & & \\
 & \varepsilon_{2} & \lambda_{3} & & \\
 & & \ddots & \ddots & \\
 & & & \varepsilon_{s - 1} & \lambda_{s}
\end{bmatrix},\quad\mathbf{J}_{2} = \begin{bmatrix}
\mu_{1} & & & & \\
\delta_{1} & \mu_{2} & & & \\
 & \delta_{2} & \mu_{3} & & \\
 & & \ddots & \ddots & \\
 & & & \delta_{n - s - 1} & \mu_{n - s}
\end{bmatrix},
$$
- $$
\lim_{k \rightarrow + \infty}J^{k} = \begin{bmatrix}
\lim_{k \rightarrow + \infty}J_{1}^{k} & \mathbf{0} \\
\mathbf{0} & \lim_{k \rightarrow + \infty}J_{2}^{k}
\end{bmatrix} = \begin{bmatrix}
\lim_{k \rightarrow + \infty}J_{1}^{k} & \mathbf{0} \\
\mathbf{0} & \mathbf{0}
\end{bmatrix},
$$
- $$
\mathbf{M} = \begin{bmatrix}
1 & & & \\
1 & 1 & & \\
 & \ddots & \ddots & \\
 & & 1 & 1
\end{bmatrix}_{t \times t},\quad t > 1,
$$
- $$
\begin{bmatrix}
a & & & \\
1 & a & & \\
 & \ddots & \ddots & \\
 & & 1 & a
\end{bmatrix}_{n \times n}
$$
- $\mathbf{0} = d_{n}(\mathbf{A}) = \left( \mathbf{J}^{2} - a^{2}\mathbf{E} \right)^{k} = (\mathbf{J} - aE)^{k}(\mathbf{J} + a\mathbf{E})^{k},$
- $diag(J(0,n - k),J(0,k)).$
- $$
\begin{aligned}
 \mid \lambda E - A \mid & = \left| \begin{matrix}
\lambda - a_{1}b_{1} & - a_{1}b_{2} & \ldots & - a_{1}b_{n} \\
 - a_{2}b_{1} & \lambda - a_{2}b_{2} & \ldots & - a_{2}b_{n} \\
 \vdots & \vdots & & \vdots \\
 - a_{n}b_{1} & - a_{n}b_{2} & \ldots & \lambda - a_{n}b_{n}
\end{matrix} \right| \\
 & = \left| \begin{matrix}
\lambda - a_{1}b_{1} & 0 - a_{1}b_{2} & \ldots & 0 - a_{1}b_{n} \\
0 - a_{2}b_{1} & \lambda - a_{2}b_{2} & \ldots & 0 - a_{2}b_{n} \\
 \vdots & \vdots & & \vdots \\
0 - a_{n}b_{1} & 0 - a_{n}b_{2} & \ldots & \lambda - a_{n}b_{n}
\end{matrix} \right|,
\end{aligned}
$$

## 二级结论与解题套路
- 令 $t = 1 + \lambda_{2} + \lambda_{3}$ ，由哈密顿-凯莱(Hamilton-Cayley)定理即得结论.
- 注 关于正交矩阵有下面一些结论：

## 典型例题一句话思路索引 (书名 | 章节)
- 例 15.1 设 n 阶方阵 $A = \lbrack a_{ij}\rbrack \in C^{n \times n}$ ，其特征多项式为 $\lambda^{n} + a_{1}\lambda^{n - 1} + \cdots + a_{n}$ ，其全部特征值为 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ — 明： [《大学数学竞赛指导》 | 若尔当标准形]
- 例 15.2 设 A 是三阶实对称矩阵， $|\lambda E - A| = \lambda^{3} + a\lambda^{2} + b\lambda + c$ ， — 明： [《大学数学竞赛指导》 | 若尔当标准形]
- 例 15.3 设 A 为 n 阶幂零矩阵(有正整数 k 使得 $A^{k} = 0$ ) — 由于 $A^{k} = 0,A$ 特征值 $\lambda$ 满足 $\lambda^{k} = 0$ , 故 $\lambda = 0$ . 考虑 $A$ 的若尔当 (Jordan) 标准形 [《大学数学竞赛指导》 | 若尔当标准形]
- 例 15.4 设 A 为三阶正交阵, 且 $|A| = 1$ — 明: 存在实数 $t( - 1 \leq t \leq 3)$ , 使得 [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.5 设 $\mathbf{A} \in \mathbb{C}^{n \times n}$ , 则 $r(\mathbf{A} + \mathbf{E}) + r(\mathbf{A} - \mathbf{E}) \geq$ , 且仅当 $\mathbf{A}^{2} = \mathbf{E}$ 时等号成立 — 不妨设 $A = diag(J_{1},J_{2},\cdots,J_{k}),J_{i} = J(\lambda_{i},n_{i}),J(\lambda_{i},n_{i})$ 为若尔当块，则 [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.6 设 $\mathbf{A}$ 为 $n$ 阶复矩阵, 若存在正整数 $m$ 使得 $\mathbf{A}^{m} = \mathbf{0}$ , 则称 $\mathbf{A}$ 为幂零矩阵 — (1) A 为幂零矩阵的充要条件是 A 的特征值全为零 [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.7 设 $\mathbf{A} \in \mathbb{R}^{n \times n}$ 是上三角矩阵, 则 $\mathbf{A}$ 是幂零矩阵 $\Leftrightarrow$ 对角线元素全为 $0 \Leftrightarrow \mathbf{A}^{n} = \mathbf{0}$ — 直接计算或者利用若尔当标准形. [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.8 设 $\mathbf{A} \in \mathbb{R}^{n \times n}$ 且 $\mathbf{A}$ 的特征值的模都不大于1 — 明：若 $\lim_{k \rightarrow + \infty}a_{ij}^{(k)}$ 都存在，记 $\lim_{k \rightarrow + \infty}a_{ij}^{(k)} = b_{ij}(1 \leq i,j \leq n),B = \lbrack b_{ij}\rbrack [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.9 记若尔当标准形 — 当 $a \neq 0$ 时，由于 $|\lambda E - A| = (\lambda - a^{2})^{n}$ ，因此， $\mathbf{A}$ 的最后一个不变因子是 $d_{n}(\lambda) = (\lambda - a^{2})^{k},k \leq n.$ 由 [《大学数学竞赛指导》 | 若尔当标准形]
- 例 15.10 设 $\alpha = \lbrack a_{1},a_{2},\cdots,a_{n}\rbrack^{T}$ , $\beta = \lbrack b_{1},b_{2},\cdots,b_{n}\rbrack^{T} \in R^{n}$ , $\alpha \neq 0$ , $\beta \neq 0$ , $A = \alpha\beta^{T}$ — (1) 记 $\mathbf{\beta}^{T}\mathbf{\alpha} = \sum_{i = 1}^{n}a_{i}b_{i} = a,\mathbf{A}^{k} = a^{k - 1}\mathbf{A}$ . [《大学数学竞赛指导》 | 若尔当标准形]
- 例15.11 设矩阵 $\mathbf{A} = \begin{bmatrix} — 由题意 $\mathbf{r}(2\mathbf{E} - \mathbf{A}) = 1.$ 而 [《大学数学竞赛指导》 | 若尔当标准形]

---
*字符数: 11499 | 切片: zhidao_vol2_ch003_p1*
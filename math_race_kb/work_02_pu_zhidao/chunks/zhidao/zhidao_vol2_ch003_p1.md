chars=11433 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 若尔当标准形 | part=1/3
<!-- src_book=《大学数学竞赛指导》 | volume=vol2 | chapter=# 若尔当标准形 -->
# 若尔当标准形

第15讲

例 15.1 设 n 阶方阵 $A = \lbrack a_{ij}\rbrack \in C^{n \times n}$ ，其特征多项式为 $\lambda^{n} + a_{1}\lambda^{n - 1} + \cdots + a_{n}$ ，其全部特征值为 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 。证明：

$( - 1)^{k}a_{k} = \sum_{1 \leq i_{1} < \ldots < i_{k} \leq n}^{}\lambda_{i_{1}}\lambda_{i_{2}}\ldots\lambda_{i_{k}} = \sum(\mathbf{A}$ 的 $k$ 阶主子式).

证 由于 $\lambda^{n} + a_{1}\lambda^{n - 1} + \cdots + a_{n} = (\lambda - \lambda_{1})(\lambda - \lambda_{2})\cdots(\lambda - \lambda_{n})$ , 把该等式右边展开即得

$$( - 1)^{k}a_{k} = \sum_{1 \leq i_{1} < \ldots < i_{k} \leq n}^{}\lambda_{i_{1}}\lambda_{i_{2}}\ldots\lambda_{i_{k}}.$$

考虑

$$\begin{aligned}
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
\end{aligned}$$

利用分拆法， $\lambda^{n - k}$ 必须取 $n - k$ 个第一子列，再取 $k$ 个第二子列，展开作和即得

$a_{k} = ( - 1)^{k}\sum(\mathbf{A}$ 的 $\mathbf{k}$ 阶主子式).

例 15.2 设 A 是三阶实对称矩阵， $|\lambda E - A| = \lambda^{3} + a\lambda^{2} + b\lambda + c$ ，证明：

(1) $(tr\mathbf{A})^{2} \geq 3b$ ;

大学数学竞赛指导

(2) A 至少有一个特征值 $\leq - \frac{a}{3}$ .

证 令 $f(\lambda) = \lambda^{3} + a\lambda^{2} + b\lambda + c$ ，设其根为 $x_{1},x_{2},x_{3}$ ，它们都是实数.

(1) $trA = - a,x_{1} + x_{2} + x_{3} = - a,x_{1}x_{2} + x_{1}x_{3} + x_{2}x_{3} = b,$

$$a^{2} - 3b = \frac{1}{2}\lbrack(x_{1} - x_{2})^{2} + (x_{2} - x_{3})^{2} + (x_{1} - x_{3})^{2}\rbrack \geq 0.$$

(2) $- \frac{a}{3} = \frac{x_{1} + x_{2} + x_{3}}{3} \geq \min\{ x_{1},x_{2},x_{3}\}$ .

例 15.3 设 A 为 n 阶幂零矩阵(有正整数 k 使得 $A^{k} = 0$ ).

(1) 求 A 的全部特征值.

(2) 设 $r(A) = r$ ，则 $A^{r + 1} = 0$ .

(3) 求 $\det(\mathbf{E} + \mathbf{A})$ .

解 由于 $A^{k} = 0,A$ 特征值 $\lambda$ 满足 $\lambda^{k} = 0$ , 故 $\lambda = 0$ . 考虑 $A$ 的若尔当 (Jordan) 标准形

$$\mathbf{J} = \begin{bmatrix}
0 & & & & \\
\varepsilon_{1} & 0 & & & \\
 & \varepsilon_{2} & 0 & & \\
 & & \ddots & \ddots & \\
 & & & \varepsilon_{n - 1} & 0
\end{bmatrix},$$

其中 $\varepsilon_{i} = 0$ 或1.由于 $\mathbf{r}(\mathbf{A}) = r$ ，从而 $\varepsilon_{i}$ 中最多 $r$ 个1.由于

$$\begin{bmatrix}
0 & & & & \\
1 & 0 & & & \\
 & 1 & 0 & & \\
 & & \ddots & \ddots & \\
 & & & 1 & 0
\end{bmatrix}_{r \times r}^{r + 1} = \mathbf{0},$$

因此， $J$ 中每个若尔当块的 $r + 1$ 次幂为0，所以 $\mathbf{A}^{r + 1} = \mathbf{0}$ 进而得

$$\det(\mathbf{E} + \mathbf{A}) = \det(\mathbf{E} + \mathbf{J}) = 1.$$

例 15.4 设 A 为三阶正交阵, 且 $|A| = 1$ . 证明: 存在实数 $t( - 1 \leq t \leq 3)$ , 使得

$$\mathbf{A}^{3} - t\mathbf{A}^{2} + t\mathbf{A} - \mathbf{E} = \mathbf{0}.$$

证 设 $\mathbf{A}$ 的特征值为 $\lambda_{1} = 1,\lambda_{2},\lambda_{3}$ ，则 $\lambda_{1}\lambda_{2}\lambda_{3} = |\mathbf{A}| = 1,\lambda_{2}\lambda_{3} = 1$ 。进一步有，

$$\begin{aligned}
f(\lambda) & = (\lambda - \lambda_{1})(\lambda - \lambda_{2})(\lambda - \lambda_{3}) \\
 & = \lambda^{3} - (\lambda_{1} + \lambda_{2} + \lambda_{3})\lambda^{2} + (\lambda_{1}\lambda_{2} + \lambda_{2}\lambda_{3} + \lambda_{1}\lambda_{3})\lambda - \lambda_{1}\lambda_{2}\lambda_{3}.
\end{aligned}$$

$$\begin{aligned}
\lambda_{1} + \lambda_{2} + \lambda_{3} & = 1 + \lambda_{2} + \lambda_{3},\lambda_{1}\lambda_{2} + \lambda_{2}\lambda_{3} + \lambda_{1}\lambda_{3} \\
 & = \lambda_{2}\lambda_{3} + \lambda_{1}(\lambda_{2} + \lambda_{3}) = 1 + \lambda_{2} + \lambda_{3},
\end{aligned}$$

$$- (|\lambda_{2}| + |\lambda_{3}|) \leq \lambda_{2} + \lambda_{3} \leq |\lambda_{2}| + |\lambda_{3}|,$$

$$- 2 \leq \lambda_{2} + \lambda_{3} \leq 2, - 1 \leq 1 + \lambda_{2} + \lambda_{3} \leq 3.$$

令 $t = 1 + \lambda_{2} + \lambda_{3}$ ，由哈密顿-凯莱(Hamilton-Cayley)定理即得结论.

注 关于正交矩阵有下面一些结论：

(1) 正交矩阵的行(列)向量组是标准正交基.

(2) 正交矩阵的特征值的模为 1.

(3) 行列式为 1 的奇数阶正交矩阵必有特征值 1.

例15.5 设 $\mathbf{A} \in \mathbb{C}^{n \times n}$ , 则 $r(\mathbf{A} + \mathbf{E}) + r(\mathbf{A} - \mathbf{E}) \geq$ , 且仅当 $\mathbf{A}^{2} = \mathbf{E}$ 时等号成立.

证 不妨设 $A = diag(J_{1},J_{2},\cdots,J_{k}),J_{i} = J(\lambda_{i},n_{i}),J(\lambda_{i},n_{i})$ 为若尔当块，则

$$\begin{aligned}
 & \mathbf{r}(\mathbf{A} + \mathbf{E}) + \mathbf{r}(\mathbf{A} - \mathbf{E}) \\
 & = \sum_{i}^{}\left\lbrack \mathbf{r}(\mathbf{J}_{i} + \mathbf{E}) + \mathbf{r}(\mathbf{J}_{i} - \mathbf{E}) \right\rbrack \\
 & = \sum_{\lambda_{i} = 1}^{}(n_{i} + n_{i} - 1) + \sum_{\lambda_{i} = - 1}^{}(n_{i} - 1 + n_{i}) + \sum_{\lambda_{i} \neq \pm 1}^{}2n_{i} \\
 & = 2n - (\lambda_{i}\text{取}1, - 1\text{的次数}) \geq n.
\end{aligned}$$

等号成立 $\Leftrightarrow$ 每个 $\lambda_{i} = \pm 1$ 且 $n_{i} = 1(i = 1,2,\ldots,k)$ .

例15.6 设 $\mathbf{A}$ 为 $n$ 阶复矩阵, 若存在正整数 $m$ 使得 $\mathbf{A}^{m} = \mathbf{0}$ , 则称 $\mathbf{A}$ 为幂零矩阵. 求证:

(1) A 为幂零矩阵的充要条件是 A 的特征值全为零；

(2) 设 A 不可逆, 也不是幂零矩阵, 那么, 存在 n 阶可逆矩阵 P, 使得 $P^{- 1}AP = \begin{bmatrix}
    B & 0 \\
    0 & C
    \end{bmatrix}$ , 其中 B 是幂零矩阵, C 是可逆矩阵.

证（1）若 $\mathbf{A}$ 为幂零矩阵，设 $\mathbf{\alpha}$ 是其对应于特征值 $\lambda$ 的特征向量，则 $\lambda^{m} = 0,\lambda = 0$ .

反之，若 $\mathbf{A}$ 的所有特征值为0，那么存在 $n$ 阶可逆矩阵 $\mathbf{P}$ ，使得

$$\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
\mathbf{J}_{1} & & & \\
 & \mathbf{J}_{2} & & \\
 & & \ddots & \\
 & & & \mathbf{J}_{s}
\end{bmatrix},$$

其中 $J_{i}$ 为 $n_{i}$ 阶的若尔当块. 由于 $J_{i}^{n_{i}} = 0$ , 取 $m = \max\{ n_{1},n_{2},\cdots,n_{s}\}$ , 则 $A^{m} = 0$ .

(2) 设 A 不可逆, 也不是幂零矩阵, 说明 A 有零特征值和非零特征值. 把零特征值对应的所有若尔当块形成的准对角矩阵记作 B, 把非零特征值对应的所有若尔当块形成的准对角矩阵记作 C, $\begin{bmatrix}
    B & 0 \\
    0 & C
    \end{bmatrix}$ 即为所求.

例15.7 设 $\mathbf{A} \in \mathbb{R}^{n \times n}$ 是上三角矩阵, 则 $\mathbf{A}$ 是幂零矩阵 $\Leftrightarrow$ 对角线元素全为 $0 \Leftrightarrow \mathbf{A}^{n} = \mathbf{0}$ .

解 直接计算或者利用若尔当标准形.

例15.8 设 $\mathbf{A} \in \mathbb{R}^{n \times n}$ 且 $\mathbf{A}$ 的特征值的模都不大于1. 假设 $A^{k} = \lbrack a_{ij}^{(k)}\rbrack_{n \times n}$ . 证明：若 $\lim_{k \rightarrow + \infty}a_{ij}^{(k)}$ 都存在，记 $\lim_{k \rightarrow + \infty}a_{ij}^{(k)} = b_{ij}(1 \leq i,j \leq n),B = \lbrack b_{ij}\rbrack_{n \times n}$ ，则 $\mathbf{B}$ 的若尔当标准形必形如 $\begin{bmatrix}
E & 0 \\
0 & 0
\end{bmatrix}$ .

证 设 A 的若尔当标准形为 $J = \begin{bmatrix}
J_{1} & 0 \\
0 & J_{2}
\end{bmatrix}$ ，即存在可逆矩阵 P，使得 $P^{- 1}AP = J$ 。其中

$$\mathbf{J}_{1} = \begin{bmatrix}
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
\end{bmatrix},$$

其中， $|\lambda_{i}| = 1(i = 1,2,\ldots,s),\varepsilon_{i} = 0$ 或 $1(i = 1,2,\ldots,s - 1),|\mu_{j}| < 1(j = 1,$ $2,\ldots,n - s),\delta_{j} = 0$ 或 $1(j = 1,2,\ldots,n - s - 1).$

由于 $\lim_{k \rightarrow + \infty}A^{k} = \lim_{k \rightarrow + \infty}PJ^{k}P^{- 1} = P(\lim_{k \rightarrow + \infty}J^{k})P^{- 1}$

$$\lim_{k \rightarrow + \infty}J^{k} = \begin{bmatrix}
\lim_{k \rightarrow + \infty}J_{1}^{k} & \mathbf{0} \\
\mathbf{0} & \lim_{k \rightarrow + \infty}J_{2}^{k}
\end{bmatrix} = \begin{bmatrix}
\lim_{k \rightarrow + \infty}J_{1}^{k} & \mathbf{0} \\
\mathbf{0} & \mathbf{0}
\end{bmatrix},$$

下面考虑 $\lim_{k \rightarrow + \infty}J_{1}^{k}$

首先，若 $\lambda_{i} = - 1(i = 1,2,\cdots,s)$ ，则 $\lim_{k \rightarrow + \infty}\lambda_{i}^{k}$ 不存在.

其次，特征值1对应的每个若尔当块都应该是1阶的，即 $\varepsilon_{i} = 0(i = 1,2,\ldots,s - 1)$ ，否则令

$$\mathbf{M} = \begin{bmatrix}
1 & & & \\
1 & 1 & & \\
 & \ddots & \ddots & \\
 & & 1 & 1
\end{bmatrix}_{t \times t},\quad t > 1,$$

则 $M^{k} = \begin{bmatrix}
1 & & & & \\
1 & 1 & & & \\
 & \ddots & \ddots & & \\
 & & 1 & 1
\end{bmatrix}^{k} = \begin{bmatrix}
1 & & & & \\
C_{k}^{1} & 1 & & & \\
C_{k}^{2} & C_{k}^{1} & \ddots & & \\
 \vdots & \ddots & \ddots & \ddots & \\
 & \cdots & C_{k}^{2} & C_{k}^{1} & 1
\end{bmatrix}$ 不收敛.

## 例15.9 记若尔当标准形

$$\begin{bmatrix}
a & & & \\
1 & a & & \\
 & \ddots & \ddots & \\
 & & 1 & a
\end{bmatrix}_{n \times n}$$

为 $J(a,n)$ ，求 $\mathbf{A} = (J(a,n))^{2}$ 的若尔当标准形.

解 当 $a \neq 0$ 时，由于 $|\lambda E - A| = (\lambda - a^{2})^{n}$ ，因此， $\mathbf{A}$ 的最后一个不变因子是 $d_{n}(\lambda) = (\lambda - a^{2})^{k},k \leq n.$ 由

$$\mathbf{0} = d_{n}(\mathbf{A}) = \left( \mathbf{J}^{2} - a^{2}\mathbf{E} \right)^{k} = (\mathbf{J} - aE)^{k}(\mathbf{J} + a\mathbf{E})^{k},$$

及 $J + aE$ 可逆，故 $(J - aE)^{k} = 0$ ，即 $k = n,(\lambda - a^{2})^{n}$ 为 $\mathbf{A}$ 的唯一初等因子， $\mathbf{A}$ 的若尔当标准形为 $J(a^{2},n)$ .

当 $a = 0$ 时， $\mathbf{A}$ 的最后一个不变因子是 $d_{n}(\lambda) = \lambda^{k}$ . $\mathbf{A}^{k} = (\mathbf{J}(0,n))^{2k} = \mathbf{0}$ ，有 $2k \geq n$ ，而 $\lambda^{k}$ 是最小多项式，故 $k = \left\lbrack \frac{n + 1}{2} \right\rbrack$ （取整）. 其次， $\lambda E - A$ 的左下角的 $n - 2$ 阶子式为 $( - 1)^{n - 2}$ ，因此， $\mathbf{A}$ 的非常数不变因子为 $\lambda^{n - k},\lambda^{k}$ ，此即为仅有的初等因子． $\mathbf{A}$ 的若尔当标准形为

$$diag(J(0,n - k),J(0,k)).$$

例 15.10 设 $\alpha = \lbrack a_{1},a_{2},\cdots,a_{n}\rbrack^{T}$ , $\beta = \lbrack b_{1},b_{2},\cdots,b_{n}\rbrack^{T} \in R^{n}$ , $\alpha \neq 0$ , $\beta \neq 0$ , $A = \alpha\beta^{T}$ .

(1) 求 $A^{k}$ ;

(2) 求 A 的秩；

(3) 求 A 可对角化的条件. 在可对角化的情况下, 求可逆矩阵 P 及对角矩阵 $\Lambda$ , 使得 $P^{- 1}AP = \Lambda$ .

解 (1) 记 $\mathbf{\beta}^{T}\mathbf{\alpha} = \sum_{i = 1}^{n}a_{i}b_{i} = a,\mathbf{A}^{k} = a^{k - 1}\mathbf{A}$ .

(2) 由于 $\mathbf{A}$ 的各列成比例, 或者 $1 \leq r(A) \leq \min\{ r(\alpha),r(\beta)\} = 1$ , 得 $r(A) = 1$ .

(3) 由于

$$\begin{aligned}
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
\end{aligned}$$

得 $|\lambda E - A| = \lambda^{n - 1}(\lambda - a)$

当 $a = 0$ 时，即 $\mathbf{\alpha},\mathbf{\beta}$ 正交，0是 $n$ 重特征值，而 $\mathbf{r}(0\mathbf{E} - \mathbf{A}) = \mathbf{r}(\mathbf{A}) = 1$ ，此时0的代数重数为 $n$ ，几何重数为 $n - 1$ ，因此不可对角化.

当 $a \neq 0$ 时, 特征值 0 的代数重数和几何重数都是 $n - 1$ , 此时可以对角化.

当 A 可以对角化时，不妨设 $b_{1} \neq 0$ . (0E-A)x = 0，即为 $b_{1}x_{1} + b_{2}x_{2} + \cdots + b_{n}x_{n} = 0$ ，其一组基础解系为 $\gamma_{1} = \lbrack - b_{2},b_{1},0,\cdots,0\rbrack^{T}$ , $\gamma_{2} = \lbrack - b_{3},0,b_{1},\cdots,0\rbrack^{T}$ , $\cdots$ , $\gamma_{n - 1} = \lbrack - b_{n},0,\cdots,b_{1}\rbrack^{T}$ . 另外，由 $A\alpha = \alpha\beta^{T}\alpha = a\alpha$ ，因此 $\alpha$ 是对应特征值 a 的一个非零特征向量. 最后，可以求得

$$\mathbf{P} = \begin{bmatrix}
\mathbf{\gamma}_{1} & \mathbf{\gamma}_{2} & \ldots & \mathbf{\gamma}_{n - 1}\mathbf{\alpha}
\end{bmatrix}.$$

例15.11 设矩阵 $\mathbf{A} = \begin{bmatrix}
1 & - 1 & 1 \\
x & 4 & y \\
 - 3 & - 3 & 5
\end{bmatrix}$ , 已知 $\mathbf{A}$ 有三个线性无关的特征向量, $\lambda = 2$ 是 $\mathbf{A}$ 的二重特征值, 试求 $x,y$ 的值及可逆阵 $\mathbf{P}$ , 使 $\mathbf{P}^{- 1}\mathbf{AP}$ 为对角形矩阵.

解 由题意 $\mathbf{r}(2\mathbf{E} - \mathbf{A}) = 1.$ 而

$$2\mathbf{E} - \mathbf{A} = \begin{bmatrix}
1 & 1 & - 1 \\
 - x & - 2 & - y \\
3 & 3 & - 3
\end{bmatrix} \rightarrow \begin{bmatrix}
1 & 1 & - 1 \\
0 & x - 2 & - x - y \\
0 & 0 & 0
\end{bmatrix},$$
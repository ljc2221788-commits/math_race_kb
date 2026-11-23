chars=11452 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 若尔当标准形 | part=2/3
于是有 $x = 2,y = - 2$ . 这样， $|\lambda E - A| = (\lambda - 2)^{2}(\lambda - 6)$ . 对应于 $\lambda_{1} = \lambda_{2} = 2$ 的两个线性无关的特征向量为 $\mathbf{\xi}_{1} = \lbrack 1, - 1,0\rbrack^{T},\mathbf{\xi}_{2} = \lbrack 1,0,1\rbrack^{T}$ . 对应于 $\lambda_{3} = 6$ 的特征向量为 $\mathbf{\xi}_{3} = \lbrack 1, - 2,3\rbrack^{T}$ .

令 $P = \begin{bmatrix}
\mathbf{\xi}_{1} & \mathbf{\xi}_{2} & \mathbf{\xi}_{3}
\end{bmatrix}$ ，则

$$\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
2 & & \\
 & 2 & \\
 & & 6
\end{bmatrix}.$$

例15.12 证明：复数方阵非0特征值的个数不大于其秩.

证 考虑 $\mathbf{A}$ 的若尔当标准形

$$\mathbf{J} = \begin{bmatrix}
\lambda_{1} & & & & \\
\varepsilon_{1} & \lambda_{2} & & & \\
 & \varepsilon_{2} & \lambda_{3} & & \\
 & & \ddots & \ddots & \\
 & & & \varepsilon_{n - 1} & \lambda_{n}
\end{bmatrix},$$

其中 $\varepsilon_{i} = 0$ 或1.假设 $\mathbf{A}$ 有 $s$ 个特征值不为0，则 $\mathbf{J}$ 至少有一个 $s$ 阶子式不为0，从而 $\mathbf{r}(\mathbf{A}) \geq s.$

注 如果方阵可逆,那么非0特征值的个数和秩都是n;如果方阵可以对角化,那么非0特征值的个数和秩相等.

例15.13 称形如

$$\mathbf{D} = \begin{bmatrix}
a_{1} & a_{2} & a_{3} & \ldots & a_{n - 1} & a_{n} \\
a_{n} & a_{1} & a_{2} & \ldots & a_{n - 2} & a_{n - 1} \\
a_{n - 1} & a_{n} & a_{1} & \ldots & a_{n - 3} & a_{n - 2} \\
 \vdots & \vdots & \vdots & & \vdots & \vdots \\
a_{3} & a_{4} & a_{5} & \ldots & a_{1} & a_{2} \\
a_{2} & a_{3} & a_{4} & \ldots & a_{n} & a_{1}
\end{bmatrix}$$

的方阵为循环矩阵. 证明: 方阵 $\mathbf{A}$ 在复数域上可以对角化的充分必要条件是 $\mathbf{A}$ 与某个循环矩阵相似.

证 充分性 即证明循环矩阵在复数域上可以对角化.

令 $f(x) = a_{1} + a_{2}x + a_{3}x^{2} + \cdots + a_{n}x^{n - 1},\varepsilon_{0},\varepsilon_{1},\cdots,\varepsilon_{n - 1}$ 为 1 的全部 n 次单位根， $\varepsilon = e^{\frac{2\pi}{n}}$ ，则 $\varepsilon_{k} = \varepsilon^{k}$ ，记

$$\Delta = \begin{bmatrix}
1 & 1 & 1 & \ldots & 1 \\
1 & \varepsilon & \varepsilon^{2} & \ldots & \varepsilon^{n - 1} \\
1 & \varepsilon^{2} & \varepsilon^{4} & \ldots & \varepsilon^{2(n - 1)} \\
 \vdots & \vdots & \vdots & & \vdots \\
1 & \varepsilon^{n - 1} & \varepsilon^{2(n - 1)} & \ldots & \varepsilon^{(n - 1)(n - 1)}
\end{bmatrix},$$

则 $\Delta$ 为可逆矩阵. 考虑

$$\mathbf{D}\Delta = \begin{bmatrix}
f(1) & f(\varepsilon) & f\left( \varepsilon^{2} \right) & \ldots & f\left( \varepsilon^{n - 1} \right) \\
f(1) & \varepsilon f(\varepsilon) & \varepsilon^{2}f\left( \varepsilon^{2} \right) & \ldots & \varepsilon^{n - 1}f\left( \varepsilon^{n - 1} \right) \\
f(1) & \varepsilon^{2}f(\varepsilon) & \varepsilon^{4}f\left( \varepsilon^{2} \right) & \ldots & \varepsilon^{2(n - 1)}f\left( \varepsilon^{n - 1} \right) \\
 \vdots & \vdots & \vdots & & \vdots \\
f(1) & \varepsilon^{n - 1}f(\varepsilon) & \varepsilon^{2(n - 1)}f\left( \varepsilon^{2} \right) & \ldots & \varepsilon^{(n - 1)(n - 1)}f\left( \varepsilon^{n - 1} \right)
\end{bmatrix}.$$

$$= \Delta\begin{bmatrix}
f(\varepsilon_{0}) & & & \\
 & f(\varepsilon_{1}) & & \\
 & & \ddots & \\
 & & & f(\varepsilon_{n - 1})
\end{bmatrix}.$$

必要性

设

$$\mathbf{C}^{- 1}\mathbf{AC} = \begin{bmatrix}
\lambda_{1} & & & \\
 & \lambda_{2} & & \\
 & & \ddots & \\
 & & & \lambda_{n}
\end{bmatrix}.$$

设 $(a_{1},a_{2},\cdots,a_{n})^{T}$ 是线性方程组 $\Delta^{T}x = (\lambda_{1},\lambda_{2},\cdots,\lambda_{n})^{T}$ 的唯一解，那么

$$f(\varepsilon_{i}) = \lambda_{i},\quad i = 1,2,\ldots,n.$$

令

$$\mathbf{D} = \begin{bmatrix}
a_{1} & a_{2} & a_{3} & \ldots & a_{n - 1} & a_{n} \\
a_{n} & a_{1} & a_{2} & \ldots & a_{n - 2} & a_{n - 1} \\
a_{n - 1} & a_{n} & a_{1} & \ldots & a_{n - 3} & a_{n - 2} \\
 \vdots & \vdots & \vdots & & \vdots & \vdots \\
a_{3} & a_{4} & a_{5} & \ldots & a_{1} & a_{2} \\
a_{2} & a_{3} & a_{4} & \ldots & a_{n} & a_{1}
\end{bmatrix},$$

则

$$\mathbf{\Delta}^{- 1}\mathbf{D\Delta} = \begin{bmatrix}
f(\varepsilon_{0}) & & & \\
 & f(\varepsilon_{1}) & & \\
 & & \ddots & \\
 & & & f(\varepsilon_{n - 1})
\end{bmatrix} = \begin{bmatrix}
\lambda_{1} & & & \\
 & \lambda_{2} & & \\
 & & \ddots & \\
 & & & \lambda_{n}
\end{bmatrix} = \mathbf{C}^{- 1}\mathbf{AC}.$$

例 15.14 设 $\alpha = \lbrack a_{1},a_{2},\cdots,a_{n}\rbrack^{T}$ 与 $\beta = \lbrack b_{1},b_{2},\cdots,b_{n}\rbrack^{T}$ 正交，求矩阵

$$\mathbf{A} = \begin{bmatrix}
a_{1} + b_{1} & a_{1} + b_{2} & \ldots & a_{1} + b_{n} \\
a_{2} + b_{1} & a_{2} + b_{2} & \ldots & a_{2} + b_{n} \\
 \vdots & \vdots & & \vdots \\
a_{n} + b_{1} & a_{n} + b_{2} & \ldots & a_{n} + b_{n}
\end{bmatrix}$$

的 n 个特征值.

证令

$$\mathbf{B} = \begin{bmatrix}
a_{1} & 1 \\
 \vdots & \vdots \\
a_{n} & 1
\end{bmatrix},\quad\mathbf{C} = \begin{bmatrix}
1 & \ldots & 1 \\
b_{1} & \ldots & b_{n}
\end{bmatrix},$$

则

$\mathbf{A} = \mathbf{BC},$

$$\begin{aligned}
 \mid \lambda E_{n} - BC \mid = & \lambda^{n - 2} \mid \lambda E_{2} - CB \mid = \lambda^{n - 2}\left| \begin{matrix}
\lambda - \sum_{i = 1}^{n}a_{i} & - 1 \\
0 & \lambda - \sum_{i = 1}^{n}b_{i}
\end{matrix} \right| \\
 = & \lambda^{n - 2}\left( \lambda - \sum_{i = 1}^{n}a_{i} \right)\left( \lambda - \sum_{i = 1}^{n}b_{i} \right).
\end{aligned}$$

所以， $\mathbf{A}$ 的 $n$ 个特征值为 $0(n - 2$ 重）， $\sum_{i = 1}^{n}a_{i},\sum_{i = 1}^{n}b_{i}.$

例15.15 设 $\mathbf{A}$ 与 $\mathbf{B}$ 均为 $n$ 阶正定矩阵，证明： $|x\mathbf{A} - \mathbf{B}| = 0$ 的根全大于0.

证 设 $A = P^{T}P$ ，则 $\left| P^{T}xP - B \right| = \left| P^{T} \right|\left| xE - (P^{- 1})^{T}BP^{- 1} \right||P| = 0$ . $(P^{- 1})^{T}BP^{- 1}$ 是正定矩阵，所以由 $\left| xE - (P^{- 1})^{T}BP^{- 1} \right| = 0$ 知，其特征值全大于 0.

注 下面是与该题相关的题.

设 A, B 为 n 阶实正定矩阵. 证明: 存在可逆阵 P, 使 $P^{T}AP = E$ 且 $P^{T}BP = diag(\lambda_{1},\lambda_{2},\cdots,\lambda_{n})$ , 其中 $\lambda_{1} \geq \lambda_{2} \geq \cdots \geq \lambda_{n} > 0$ 为 $|\lambda A - B| = 0$ 的 n 个实根.

证 因 A 正定, 故存在可逆矩阵 $P_{1}$ , 使 $P_{1}^{T}AP_{1} = E$ . 因 B 正定, 故存在可逆矩阵 $P_{2}$ , 使 $B = P_{2}^{T}P_{2}$ , 于是 $P_{1}^{T}BP_{1} = P_{1}^{T}P_{2}^{T}P_{2}P_{1} = (P_{2}P_{1})^{T}(P_{2}P_{1})$ . 易见 $P_{1}^{T}BP_{1}$ 为正定矩阵, 不妨设它的特征值 $\lambda_{1} \geq \lambda_{2} \geq \cdots \geq \lambda_{n} > 0$ , 则

$$\left| \lambda\mathbf{E} - \mathbf{P}_{1}^{T}\mathbf{B}\mathbf{P}_{1} \right| = \left| \lambda\mathbf{P}_{1}^{T}\mathbf{A}\mathbf{P} - \mathbf{P}_{1}^{T}\mathbf{B}\mathbf{P}_{1} \right| = \left| \mathbf{P}_{1} \right|^{T}\left| \lambda\mathbf{A} - \mathbf{B} \right|\left| \mathbf{P}_{1} \right|,$$

故 $|\lambda E - P_{1}^{T}BP_{1}| = 0 \Leftrightarrow |\lambda A - B| = 0$ ，即 $\lambda_{1} \geq \lambda_{2} \geq \ldots \geq \lambda_{n} > 0$ 为 $|\lambda A - B| = 0$ 的实根.

由 $P_{1}^{T}BP_{1}$ 为正定阵，知其为实对称矩阵，所以存在正交矩阵 Q，使

$$\mathbf{Q}^{T}\left( \mathbf{P}_{1}^{T}\mathbf{B}\mathbf{P}_{1} \right)\mathbf{Q} = diag\left( \lambda_{1},\lambda_{2},\ldots,\lambda_{n} \right),$$

令 $P = P_{1}Q$ ，则 $P^{T}AP = E,P^{T}BP = diag(\lambda_{1},\lambda_{2},\cdots,\lambda_{n})$ .

例15.16 若 $Q$ 为 $n$ 阶正定矩阵， $x$ 为 $n$ 维非零列向量，证明：

$$0 < \mathbf{x}^{T}(\mathbf{Q} + {\mathbf{x}\mathbf{x}}^{T})^{- 1}\mathbf{x} < 1.$$

证 $x^{T}(Q + xx^{T})x = x^{T}Qx + x^{T}xx^{T}x \geq 0$ ，且等号成立的充要条件是 $\mathbf{x} = \mathbf{0}$ 故 $Q + xx^{T}$ 正定，从而 $(Q + xx^{T})^{- 1}$ 也正定，即 $x^{T}(Q + xx^{T})^{- 1}x \geq 0.$ 另，对任意 $x \neq 0$

$$\mathbf{x}^{T}\left( \frac{\mathbf{Q} + {\mathbf{x}\mathbf{x}}^{T}}{\mathbf{x}^{T}\mathbf{x}} - \mathbf{E} \right)\mathbf{x} = \frac{\mathbf{x}^{T}\mathbf{Qx}}{\mathbf{x}^{T}\mathbf{x}} > 0,$$

故 $\frac{Q + xx^{T}}{x^{T}x} - E$ 正定，因此 $(Q + xx^{T})^{- 1}\left( \frac{Q + xx^{T}}{x^{T}x} - E \right) = \frac{E}{x^{T}x} - (Q + xx^{T})^{- 1}$ 正定.当 $x \neq 0$ 时， $x^{T}\left( \frac{E}{x^{T}x} - (Q + xx^{T})^{- 1} \right)x > 0$ ，即 $x^{T}(Q + xx^{T})^{- 1}x < 1.$

例15.17 若 $\mathbf{A}$ 是正定矩阵， $\mathbf{AB}$ 是实对称矩阵，则 $\mathbf{AB}$ 是正定矩阵的充分必要条件是 $\mathbf{B}$ 的特征值全大于零.

证 先证必要性.

设 $\lambda$ 为 $B$ 的特征值，对应的特征向量为 $X$ ，则 $X \neq 0$ ，且有 $BX = \lambda X$ ，用 $X^{T}A$ 左乘有 $X^{T}(AB)X = \lambda X^{T}AX.$ 因为 $AB,A$ 都是正定矩阵，故 $X^{T}(AB)X > 0$ ， $X^{T}AX > 0$ ，于是 $\lambda > 0$ ，即 $B$ 的特征值全大于零.

再证充分性.

因为 A 是正定矩阵, 所以 A 合同于单位矩阵, 故存在可逆矩阵 P, 使

$$\mathbf{P}^{T}\mathbf{AP} = \mathbf{E}.$$

由 $\mathbf{AB}$ 是对称矩阵，知 $P^{T}(AB)P$ 也是实对称矩阵，因此存在正交矩阵 $Q$ ，使

$$\mathbf{Q}^{T}\left\lbrack \mathbf{P}^{T}(\mathbf{A}\mathbf{B})\mathbf{P} \right\rbrack\mathbf{Q} = \mathbf{D} = diag\left( \mu_{1},\ldots,\mu_{i},\ldots,\mu_{n} \right),$$

即有

$$\left( \mathbf{Q}^{T}\mathbf{P}^{T}\mathbf{A} \right)\mathbf{B}(\mathbf{PQ}) = \mathbf{D} = diag\left( \mu_{1},\ldots,\mu_{i},\ldots,\mu_{n} \right),$$

其中， $\mu_{1},\cdots,\mu_{i},\cdots,\mu_{n}$ 是 $P^{T}(AB)P$ 的特征值.

在式①的两端左乘 $Q^{T}$ ，右乘Q有

$$\mathbf{Q}^{T}(\mathbf{P}^{T}\mathbf{AP})\mathbf{Q} = \mathbf{E}\quad\text{即}\quad(\mathbf{Q}^{T}\mathbf{P}^{T}\mathbf{A})(\mathbf{PQ}) = \mathbf{E}.$$

这说明 $(\mathbf{Q}^{T}\mathbf{P}^{T}\mathbf{A})$ 与 $(\mathbf{PQ})$ 互逆，也就是说

$$\left( \mathbf{Q}^{T}\mathbf{P}^{T}\mathbf{A} \right) = (\mathbf{PQ})^{- 1}.$$

将上式代入式③,说明矩阵 B 与对角阵 D 相似,故它们的特征值相等;由条件知 B 的特征值全大于零,因此对角阵 D 的特征值也全大于零.由式②知 AB 与 D 合同,因此 AB 的特征值全大于零.

注1 若 $A,B$ 是正定矩阵, $AB$ 不一定是正定矩阵, 因为 $AB$ 不一定是对称矩阵.

注2 设 $n$ 阶实对称阵 $\mathbf{A},\mathbf{B}$ 的特征值全大于 0, $\mathbf{A}$ 的特征向量都是 $\mathbf{B}$ 的特征向量, 则 $\mathbf{AB}$ 正定.

证 设 A, B 的特征值分别为 $\lambda_{i},u_{i}(i = 1,2,\cdots,n)$ . 由题设知 $\lambda_{i} > 0,\mu_{i} > 0$ . 因为 A 是实对称矩阵，所以存在正交矩阵 $P = (P_{1},\cdots,P_{i},\cdots,P_{n})$ ，使 $P^{T}AP = \text{diag}(\lambda_{1},\cdots,\lambda_{i},\cdots,\lambda_{n})$ . 即 $AP_{i} = \lambda_{i}P_{i},P_{i}$ 为 A 的特征向量， $i = 1,2,\cdots,n$ . 由已知条件， $P_{i}$ 也是 B 的特征向量，故

$$\mathbf{B}\mathbf{P}_{i} = \mu_{i}\mathbf{P}_{i},\quad i = 1,\ldots,i,\ldots,n,$$

因此， $ABP_{i} = A\mu_{i}P_{i} = (\lambda_{i}\mu_{i})P_{i}$ ，这说明 $\lambda_{i}\mu_{i}$ 是 AB 的特征值，且 $\lambda_{i}\mu_{i} > 0,i = 1,2,\cdots,n.$ 又因为 $ABP = Pdiag(\lambda_{1}\mu_{1},\cdots,\lambda_{i}\mu_{i},\cdots,\lambda_{n}\mu_{n}),AB = Pdiag(\lambda_{1}\mu_{1},\cdots,\lambda_{i}\mu_{i},\cdots,\lambda_{n}\mu_{n})P^{T}$ ，显然 AB 为实对称阵，因此 AB 为正定矩阵。

注3 $\mathbf{A},\mathbf{B}$ 为 $n$ 阶正定矩阵，则 $\mathbf{AB}$ 也为 $n$ 阶正定矩阵的充分必要条件是： $\mathbf{AB} = \mathbf{BA}$ ，即 $\mathbf{A}$ 与 $\mathbf{B}$ 可交换.

证 方法1 必要性 由于 $\mathbf{A},\mathbf{B},\mathbf{AB}$ 都是正定矩阵，所以知它们都是对称矩阵，因此有

$$\mathbf{A}^{T} = \mathbf{A},\quad\mathbf{B}^{T} = \mathbf{B},\quad(\mathbf{AB})^{T} = \mathbf{AB},$$

于是 $\mathbf{AB} = (\mathbf{AB})^{T} = \mathbf{B}^{T}\mathbf{A}^{T} = \mathbf{BA}$ ，即 A 与 B 可交换.

充分性 由条件 AB = BA 得 $(AB)^{T} = (BA)^{T} = A^{T}B^{T} = AB$ ，因此 AB 是对称矩阵.

因为 A, B 是正定矩阵, 故它们皆为实对称矩阵, 且有可逆矩阵 P, Q, 使

$$\mathbf{A} = \mathbf{P}^{T}\mathbf{P},\quad\mathbf{B} = \mathbf{Q}^{T}\mathbf{Q}.$$

于是 $AB = P^{T}PQ^{T}Q,Q(AB)Q^{- 1} = QP^{T}PQ^{T} = (PQ^{T})^{T}(PQ^{T})$ . 这说明 $AB$ 与对称矩阵 $(PQ^{T})^{T}(PQ^{T})$ 相似；因为 $PQ^{T}$ 是可逆矩阵，故矩阵 $(PQ^{T})^{T}(PQ^{T})$ 是正定矩阵，故它的特征值全大于零，所以 $AB$ 的特征值也全大于零.

方法 2 必要性同方法一,以下证明充分性.

由条件 AB=BA 得 $(AB)^{T} = (BA)^{T} = A^{T}B^{T} = AB$ ，因此 AB 是对称矩阵.

由于 A 正定, 所以存在可逆矩阵 Q, 使 $A = Q^{T}Q$ , 于是

$$\begin{aligned}
|\lambda E - AB| = & |\lambda E - Q^{T}QB| = |\lambda E - Q^{T}QBQ^{T}(Q^{T})^{- 1}| \\
 = & |\lambda Q^{T}E(Q^{T})^{- 1} - Q^{T}(QBQ^{T})(Q^{T})^{- 1}| \\
 = & |Q^{T}||\lambda E - QBQ^{T}||(Q^{T})^{- 1}| \\
 = & |\lambda E - QBQ^{T}|.
\end{aligned}$$

这说明 AB 与 $QBQ^{T}$ 有相同的特征值. 因为 B 是正定矩阵, 易见 $QBQ^{T}$ 也是正定矩阵, 故它的特征值全大于零, 所以 AB 的特征值也全大于零.

注4 设 $\mathbf{A},\mathbf{B}$ 为实对称矩阵，且 $\mathbf{A}$ 为正定矩阵，证明：AB的特征值全是实数.

证 因为 $\mathbf{A}$ 是正定矩阵，故存在可逆矩阵 $Q$ ，使 $A = Q^{T}Q$ ，于是有

$$\begin{aligned}
 \mid \lambda E - AB \mid = & \mid \lambda E - Q^{T}QB \mid = \mid \lambda E - Q^{T}(QBQ^{T})(Q^{T})^{- 1} \mid \\
 = & \mid Q^{T} \mid \mid \lambda E - QBQ^{T} \mid \mid (Q^{T})^{- 1} \mid = \mid \lambda E - QBQ^{T} \mid .
\end{aligned}$$

因为 B 是实对称矩阵, 所以 $QBQ^{T}$ 也是实对称矩阵, 因此它的特征值都是实数, 故 AB 的特征值也都是实数.

注5 设 $\mathbf{A}$ 是正定矩阵, $\mathbf{B}$ 是实反对称矩阵, 则 $\mathbf{AB}$ 的特征值的实部为零.

证 因为 A 是正定矩阵, 故存在可逆矩阵 Q, 使 $A = Q^{T}Q$ ,
chars=11674 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 线性代数 | part=5/7
解 $f(\lambda) = |\lambda E - A| = \left| \begin{matrix}
\lambda & - 1 & 0 \\
0 & \lambda & - 1 \\
 - 2 & - 3 & \lambda
\end{matrix} \right| = (\lambda + 1)^{2}(\lambda - 2).$ 由哈密顿-

凯莱(Hamilton-Cayley)定理有

$$(\mathbf{A} + \mathbf{E})^{2}(\mathbf{A} - 2\mathbf{E}) = \mathbf{0}.$$

令 $\varphi(\lambda) = 2\lambda^{8} - 3\lambda^{5} + \lambda^{4} + \lambda^{2} - 4$ ，用 $f(\lambda)$ 除 $\varphi(\lambda)$ 得余式

$$r(\lambda) = 60\lambda^{2} + 83\lambda + 26,$$

从而

$$\begin{aligned}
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
\end{aligned}$$

例11.4 设 $\mathbf{A}$ 是 $n$ 阶方阵， $\lambda_{1},\lambda_{2}$ 是 $\mathbf{A}$ 的两个不同的特征值， $\mathbf{\xi}_{1},\mathbf{\xi}_{2}$ 是 $\mathbf{A}$ 的对应于 $\lambda_{1}$ 的线性无关的特征向量， $\mathbf{\eta}_{1},\mathbf{\eta}_{2}$ 是 $\mathbf{A}$ 的对应于 $\lambda_{2}$ 的线性无关的特征向量。证明： $\mathbf{\xi}_{1},\mathbf{\xi}_{2},\mathbf{\eta}_{1},\mathbf{\eta}_{2}$ 线性无关； $\mathbf{\xi}_{1} + \mathbf{\xi}_{2} + \mathbf{\eta}_{1} + \mathbf{\eta}_{2}$ 不是 $\mathbf{A}$ 的特征向量。

解 假设 $k_{1}\mathbf{\xi}_{1} + k_{2}\mathbf{\xi}_{2} + l_{1}\mathbf{\eta}_{1} + l_{2}\mathbf{\eta}_{2} = 0$ . 如果 $k_{1}\mathbf{\xi}_{1} + k_{2}\mathbf{\xi}_{2} \neq 0$ , 则 $k_{1}\mathbf{\xi}_{1} + k_{2}\mathbf{\xi}_{2}$ 是 $\lambda_{1}$ 的特征向量, 此时一定有 $l_{1}\mathbf{\eta}_{1} + l_{2}\mathbf{\eta}_{2} \neq 0$ , 且 $l_{1}\mathbf{\eta}_{1} + l_{2}\mathbf{\eta}_{2}$ 是 $\lambda_{2}$ 的特征向量. 由于 $\lambda_{1} \neq \lambda_{2}$ , 因此 $k_{1}\mathbf{\xi}_{1} + k_{2}\mathbf{\xi}_{2}$ 与 $l_{1}\mathbf{\eta}_{1} + l_{2}\mathbf{\eta}_{2}$ 线性无关, 由此产生矛盾. 因此, $k_{1}\mathbf{\xi}_{1} + k_{2}\mathbf{\xi}_{2} = 0,l_{1}\mathbf{\eta}_{1} + l_{2}\mathbf{\eta}_{2} = 0$ . 再由于 $\mathbf{\xi}_{1},\mathbf{\xi}_{2}$ 是 $\mathbf{A}$ 的对应于 $\lambda_{1}$ 的线性无关的特征向量, $\mathbf{\eta}_{1},\mathbf{\eta}_{2}$ 是 $\mathbf{A}$ 的对应于 $\lambda_{2}$ 的线性无关的特征向量, 因此, $k_{1} = 0,k_{2} = 0,l_{1} = 0,l_{2} = 0$ , 从而 $\mathbf{\xi}_{1},\mathbf{\xi}_{2},\mathbf{\eta}_{1},\mathbf{\eta}_{2}$ 线性无关.

假设 $A(\xi_{1} + \xi_{2} + \eta_{1} + \eta_{2}) = \lambda(\xi_{1} + \xi_{2} + \eta_{1} + \eta_{2})$ ，则

$A(\mathbf{\xi}_{1} + \mathbf{\xi}_{2} + \mathbf{\eta}_{1} + \mathbf{\eta}_{2}) = A\mathbf{\xi}_{1} + A\mathbf{\xi}_{2} + A\mathbf{\eta}_{1} + A\mathbf{\eta}_{2} = \lambda\mathbf{\xi}_{1} + \lambda\mathbf{\xi}_{2} + \lambda\mathbf{\eta}_{1} + \lambda\mathbf{\eta}_{2},$ 即 $(\lambda_{1} - \lambda)(\mathbf{\xi}_{1} + \mathbf{\xi}_{2}) + (\lambda_{2} - \lambda)(\mathbf{\eta}_{1} + \mathbf{\eta}_{2}) = 0,$ 由于 $\mathbf{\xi}_{1} + \mathbf{\xi}_{2}$ 与 $\mathbf{\eta}_{1} + \mathbf{\eta}_{2}$ 线性无关，因此， $\lambda_{1} = \lambda_{2} = \lambda$ ，矛盾.

例11.5 设 $\mathbf{A}$ 为 $n$ 阶实矩阵， ${\mathbf{A}\mathbf{A}}^{T} = \mathbf{E},|\mathbf{A}| < 0$ ，试求 $(\mathbf{A}^{- 1})^{*}$ 的一个特征值.

解 由于 $(\mathbf{A}^{- 1})^{*} = (\mathbf{A}^{*})^{- 1}$ , 故可先算 $\mathbf{A}^{*}$ 的特征值, 而这又只需算出 $\mathbf{A}$ 的特征值及 $|\mathbf{A}|$ . 因为 ${\mathbf{A}\mathbf{A}}^{T} = \mathbf{E}$ , 所以 $|\mathbf{A}|^{2} = 1$ , 即 $|\mathbf{A}| = \pm 1$ , 又 $|\mathbf{A}| < 0$ , 所以 $|\mathbf{A}| = - 1$ . 而 $|\mathbf{A} + \mathbf{E}| = |\mathbf{A} + \mathbf{A}\mathbf{A}^{T}| = |\mathbf{A}||\mathbf{A}^{T} + \mathbf{E}| = - |\mathbf{A} + \mathbf{E}|$ , 故 $|\mathbf{A} + \mathbf{E}| = 0$ , 即 $\lambda = - 1$ 是 $\mathbf{A}$ 的一个特征值. 于是可得 $\mathbf{A}^{*}$ 的一个特征值 $\frac{|\mathbf{A}|}{\lambda}$ , 即为 1. 所以, $(\mathbf{A}^{- 1})^{*}$ 的一个特征值为 1.

例11.6 令 $F_{i}$ 是在时刻 $i$ 某地区狐狸的数目， $C_{i}$ 是同一地区鸡的数目。假设在没有狐狸骚扰的情况下，鸡的出生率高于死亡率，使得 $C_{i + 1} = 1.2C_{i}$ 。而在没有鸡供狐狸食用的情况下，狐狸的死亡率超过出生率，使得 $F_{i + 1} = 0.6F_{i}$ 。实际情况下狐狸总是要抓鸡的，因而，鸡的数目对狐狸群体是有影响的. 我们假定对 $i = 1,2,\ldots,F_{i} = 0.6F_{i - 1} + 0.5C_{i - 1}$ . 另一方面, 由于狐狸的侵袭, 鸡的群体必有损耗, 假定狐狸对鸡的捕杀率为 $k(0 < k \leq 0.18)$ , 于是 $C_{i} = 1.2C_{i - 1} - kF_{i - 1}$ . 假定 $F_{0} = 100,C_{0} = 1000$ . 试确定 $k$ 的取值范围使得: (1) 鸡和狐狸可以在一定时候达到共生存的发展; (2) 鸡和狐狸可以在一定时候都被消灭.

解 令 $x_{i} = \begin{bmatrix}
F_{i} \\
C_{i}
\end{bmatrix},\mathbf{A} = \begin{bmatrix}
0.6 & 0.5 \\
 - k & 1.2
\end{bmatrix}$ ，从而 $x_{i} = Ax_{i - 1} = A^{i}x_{0}(i = 1,2,\ldots)$ $x_{0} = \begin{bmatrix}
F_{0} \\
C_{0}
\end{bmatrix}$ 为开始观察时狐狸和鸡的数目.

$$|\lambda E - A| = \left| \begin{matrix}
\lambda - 0.6 & - 0.5 \\
k & \lambda - 1.2
\end{matrix} \right| = \lambda^{2} - 1.8\lambda + (0.72 + 0.5k),$$

$$\lambda_{1} = \frac{1.8 + \sqrt{0.36 - 2k}}{2},\quad\lambda_{2} = \frac{1.8 - \sqrt{0.36 - 2k}}{2}.$$

情况1

当 $k = 0.18$ 时，则 $\lambda_{1} = \lambda_{2} = 0.9$ ，由于 $\nu(0.9E - A) = 1$ ，因此 $\mathbf{A}$ 不可对角化，存在可逆矩阵 $\mathbf{P}$ ，使得

$$\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
0.9 & 0 \\
1 & 0.9
\end{bmatrix},$$

故

$$\begin{aligned}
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
\end{aligned}$$

从而到一定时候鸡和狐狸都被消灭.

情况2

当 $0.16 < k < 0.18$ 时， $\lambda_{1} \neq \lambda_{2}$ ，因此 $\mathbf{A}$ 可对角化，存在 $\mathbf{P}$ ，使得 $\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
\lambda_{1} & 0 \\
0 & \lambda_{2}
\end{bmatrix}$ .

此时，显然 $0 < \lambda_{2} < 1$ ，而 $0 < \lambda_{1} = \frac{1.8 + \sqrt{0.36 - 2k}}{2} < \frac{1.8 + \sqrt{0.36 - 0.32}}{2} =$

1,因此

$$\mathbf{x}_{i} = \begin{bmatrix}
F_{i} \\
C_{i}
\end{bmatrix} = \mathbf{A}^{i}\mathbf{x}_{0} = \mathbf{P}\begin{bmatrix}
\lambda_{1} & 0 \\
0 & \lambda_{2}
\end{bmatrix}^{i}\mathbf{P}^{- 1}\mathbf{x}_{0} = \mathbf{P}\begin{bmatrix}
\lambda_{1}^{i} & 0 \\
0 & \lambda_{2}^{i}
\end{bmatrix}\mathbf{P}^{- 1}\mathbf{x}_{0} \rightarrow \mathbf{0},i \rightarrow \infty.$$

从而到一定时候鸡和狐狸都被消灭.

情况3

当 $0 < k < 0.16$ 时， $\lambda_{1} \neq \lambda_{2}$ ，因此 $\mathbf{A}$ 可对角化，存在 $\mathbf{P}$ ，使得 $\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
\lambda_{1} & 0 \\
0 & \lambda_{2}
\end{bmatrix}$ .

此时， $0 < \lambda_{2} < 1$ ，而 $\lambda_{1} > 1$ ，故当 $i$ 比较大时，

$$\mathbf{x}_{i} = \begin{bmatrix}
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
\end{bmatrix}\mathbf{P}^{- 1}\mathbf{x}_{0}.$$

令 $\lambda_{1} = 0.9 + l,\lambda_{2} = 0.9 - l$ ，其中 $l = \sqrt{0.09 - 0.5k}$ ，解得

$$\mathbf{P} = \begin{bmatrix}
1 & 1 \\
0.6 + 2l & 0.6 - 2l
\end{bmatrix},\quad\mathbf{P}^{- 1} = - \frac{1}{4l}\begin{bmatrix}
0.6 - 2l & - 1 \\
 - 0.6 - 2l & 1
\end{bmatrix},$$

$$\begin{aligned}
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
\end{aligned}$$

因此， $F_{i} \rightarrow \infty,C_{i} \rightarrow \infty(i \rightarrow \infty)$ .

情况4

当 $k = 0.16$ 时， $\lambda_{1} = 1,\lambda_{2} = 0.8,l = 0.1,x_{i} \approx \begin{bmatrix}
2400 \\
690
\end{bmatrix}.$

例11.7 设 $\mathbf{A} \in \mathbb{R}^{m \times n},\mathbf{B} \in \mathbb{R}^{n \times m}$ , 试证

$$\lambda^{n}\det(\lambda E_{m} - AB) = \lambda^{m}\det(\lambda E_{n} - BA).$$

证 容易验证

$$\begin{bmatrix}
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
\end{bmatrix},$$

因此，

$$\begin{aligned}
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
\end{aligned}$$

即

$$\det\left( \begin{bmatrix}
\lambda E_{m} - AB & 0 \\
 - B & \lambda E_{n}
\end{bmatrix} \right) = \det\left( \begin{bmatrix}
\lambda E_{m} & 0 \\
 - B & \lambda E_{n} - BA
\end{bmatrix} \right),$$

从而

$$\lambda^{n}\det(\lambda E_{m} - AB) = \lambda^{m}\det(\lambda E_{n} - BA).$$

注 这个结论说明 AB 与 BA 有相同的非零特征值. 当然, 如果只要证明 AB 与 BA 有相同的非零特征值, 可以采用定义方法证明.

若 $\lambda$ 是 $AB$ 的一个非零特征值，且 $\mathbf{\xi}$ 是其对应的一个特征向量，即 $(AB)\mathbf{\xi} = \lambda\mathbf{\xi}$ ，因此有 $(BA)(B\xi) = \lambda(B\xi)$ . 由于 $\lambda \neq 0,\mathbf{\xi} \neq 0$ ，所以 $B\xi \neq 0$ ，这说明 $B\xi$ 是 $BA$ 对应于非零特征值 $\lambda$ 的一个特征向量.

例11.8 设 $\mathbf{A}$ 是 $n$ 阶方阵, $\mathbf{A}$ 可逆的充分必要条件是存在常数项不为 .0 的多项式 $f(x)$ , 使得 $f(\mathbf{A}) = \mathbf{0}$ , 且 $\mathbf{A}^{- 1},\mathbf{A}^{*}$ 是 $\mathbf{A}$ 的多项式.

证 必要性 用Hamilton-Cayley定理. 充分性 利用常数项不为0, 移项变形.

例11.9 设 $\mathbf{A} = \begin{bmatrix}
b & a & \cdots & a \\
a & b & \cdots & a \\
 \vdots & \vdots & & \vdots \\
a & a & \cdots & b
\end{bmatrix} \in \mathbb{R}^{n \times n}$ .

(1) 求 A 的秩.

(2) 若 A 可逆, 求其逆.

(3) 求可逆矩阵 P 及对角矩阵 $\Lambda$ ，使得 $P^{- 1}AP = \Lambda$ .

解（1）利用初等行变换

若 $a = b = 0$ ，则 $\mathbf{r}(\mathbf{A}) = 0$

若 $a = b \neq 0$ ，则 $\mathbf{r}(\mathbf{A}) = 1$ ；

若 $b + (n - 1)a = 0$ 且 $a,b$ 不同为0，则 $\mathbf{r}(\mathbf{A}) = n - 1$ ；

若 $a \neq b$ 且 $b + (n - 1)a \neq 0$ , 则 $\mathbf{r}(\mathbf{A}) = n$ .

(2) $A = (b - a)E + B,B^{2} = anB.$ 猜想 $A^{- 1} = \lambda E + \mu B$ ，求出

$$\lambda = \frac{1}{b - a},\quad\mu = \frac{1}{(a - b)\lbrack(n - 1)a + b\rbrack},$$

$$\mathbf{A}^{- 1} = \mu\begin{bmatrix}
(2 - n)a - b & a & \ldots & a \\
a & (2 - n)a - b & \ldots & a \\
 \vdots & \vdots & & \vdots \\
a & a & a & (2 - n)a - b
\end{bmatrix}.$$

（3）利用拆分法可以得到 $|\lambda E - A| = (\lambda - b + a)^{n - 1}(\lambda - b + a - na)$ . A 为实对称矩阵，可以对角化.

当 $\lambda = b - a$ 时，

$$x_{1} + x_{2} + \ldots + x_{n} = 0,\quad\alpha_{1} = \lbrack - 1,1,0,\ldots,0\rbrack^{T},$$

$$\mathbf{\alpha}_{2} = \lbrack - 1,0,1,\ldots,0\rbrack^{T},\quad\ldots,\quad\mathbf{\alpha}_{n - 1} = \lbrack - 1,0,\ldots,0,1\rbrack^{T};$$

当 $\lambda = b + (n - 1)a$ 时， $\alpha_{n} = \lbrack 1,1,\cdots,1\rbrack^{T}$ .

$$\mathbf{P} = \begin{bmatrix}
\mathbf{\alpha}_{1} & \mathbf{\alpha}_{2} & \ldots & \mathbf{\alpha}_{n}
\end{bmatrix}.$$

例11.10 设 $\mathbf{A} \in \mathbb{R}^{m \times n},r(\mathbf{A}) = r$ . 任取 $\mathbf{A}$ 的 $k(k \leq r)$ 个线性无关行和 $k$ ( $k \leq r$ ) 个线性无关列, 它们交叉处的元素构成的 $k$ 阶子式是否一定不为 0? $k = r$ 时结论如何, 并证明你的结论.

解 任取 $\mathbf{A}$ 的 $k(k < r)$ 个线性无关行和 $k(k < r)$ 个线性无关列，它们交叉处的元素构成的 $k$ 阶子式可能为0，也可能不为0.例如，

$$\mathbf{A} = \begin{bmatrix}
1 & 1 & 0 \\
2 & 2 & 0 \\
1 & 3 & 1
\end{bmatrix},$$

$r(A) = 2$ ，取第一行第三列交叉处为0；取第三行第一列交叉处为1.

任取 $\mathbf{A}$ 的 $r$ 个线性无关行和 $r$ 个线性无关列，它们交叉处的元素构成的 $r$ 阶子式一定不为0.不妨设 $\mathbf{A}$ 的满足条件的 $r$ 阶子式在 $\mathbf{A}$ 的左上角， $\mathbf{A} = \begin{bmatrix}
\mathbf{B} & \mathbf{C} \\
\mathbf{D} & \mathbf{G}
\end{bmatrix}$ ， $\mathbf{B} \in \mathbb{R}^{r \times r},\mathbf{C}$ 的各列可以由 $\mathbf{B}$ 的各列线性表示，且 $r(\lbrack\mathbf{B} - \mathbf{C}\rbrack) = r$ ，因此 $|\mathbf{B}| \neq 0$ .

例11.11 若 $\mathbf{A},\mathbf{B}$ 为同阶方阵，则 $r(\mathbf{AB} - \mathbf{E}) \leq r(\mathbf{A} - \mathbf{E}) + r(\mathbf{B} - \mathbf{E}).$

证 方法1 由
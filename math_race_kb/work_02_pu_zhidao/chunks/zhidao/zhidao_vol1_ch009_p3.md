chars=11680 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 线性代数 | part=3/7
$$\begin{aligned}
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
\end{aligned}$$

(2) 利用(1)考虑 $\left| \begin{matrix}
    A & - \alpha \\
    \beta^{T} & 1
    \end{matrix} \right|$ 即可.

(3) 方法 1 $D_{n} = |A + \alpha\beta^{T}|$ . 其中

$$\mathbf{A} = \begin{bmatrix}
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
\end{bmatrix}.$$

求出三线方阵 A 的逆矩阵, 利用(2)即求得结果.

方法2 记 $T_{n}$ 为 $D_{n}$ 中把第 $n$ 行 $n$ 列元素 $x$ 换为 $a$ 所得的行列式，即

$$T_{n} = \left| \begin{matrix}
d & b & b & \ldots & b \\
c & x & a & \ldots & a \\
c & a & x & \ldots & a \\
 \vdots & \vdots & \vdots & & \vdots \\
c & a & a & \ldots & a
\end{matrix} \right|.$$

把 $T_{n}$ 的第 $n$ 行减去其第 $n - 1$ 行，再按照第 $n$ 行展开得 $T_{n} = (x - a)T_{n - 1}$ ，利用归纳法递推可得

$$T_{n} = (ad - bc)(x - a)^{n - 2},\quad n \geq 2,$$

$$\begin{aligned}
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
\end{aligned}$$

再利用归纳法递推 $D_{n}$ 得

$$D_{n} = (x - a)^{n - 2}\left\lbrack dx - bc + (n - 2)(ad - bc) \right\rbrack,\quad n \geq 2,$$

整理得

$$D_{n} = (x - a)^{n - 2}\left\lbrack dx + (n - 2)ad - (n - 1)bc \right\rbrack,\quad n \geq 2.$$

方法3 $D_{n}$ 中第 $i(2 \leq i \leq n - 1)$ 行减去第 $i + 1$ 行，第 $i(2 \leq i \leq n - 1)$ 行提出 $(x - a)$ ，再按照第1列展开.

例10.5 设 $\mathbf{A}$ 是正定矩阵，则

(1) $|\mathbf{A}| \leq a_{nn}|\mathbf{A}_{n - 1}|$ , 其中 $|\mathbf{A}_{n - 1}|$ 是 $\mathbf{A}$ 的 $n - 1$ 阶顺序主子式;

(2) $|\mathbf{A}| \leq a_{11}a_{22}\cdots a_{nn}$ .

证 先证若二次型 $\sum_{i = 1}^{n}{\sum_{i = 1}^{n}a_{ij}}x_{i}x_{j} = X^{T}AX$ 是正定二次型, 则

$$f(y_{1},y_{2},\ldots,y_{n}) = \left| \begin{matrix}
a_{11} & a_{12} & \ldots & a_{1n} & y_{1} \\
a_{21} & a_{22} & \ldots & a_{2n} & y_{2} \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n1} & a_{n2} & \ldots & a_{nn} & y_{n} \\
y_{1} & y_{2} & \ldots & y_{n} & 0
\end{matrix} \right|$$

是负定二次型.

因为矩阵 A 是正定矩阵, 因此 $A^{- 1}$ 也是正定矩阵.

$$\begin{aligned}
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
\end{aligned}$$

可见 $f(y_{1},y_{2},\cdots,y_{n})$ 是负定二次型.

(1) 因为 A 是正定矩阵, 故

$$\mathbf{A}_{n - 1} = \begin{bmatrix}
a_{11} & a_{12} & \ldots & a_{1,n - 1} \\
a_{21} & a_{22} & \ldots & a_{2,n - 1} \\
 \vdots & \vdots & & \vdots \\
a_{n - 1,1} & a_{n - 1,2} & \ldots & a_{n - 1,n - 1}
\end{bmatrix}$$

也是正定矩阵，于是

$$f_{n - 1}\left( y_{1},y_{2},\ldots,y_{n - 1} \right) = \left| \begin{matrix}
a_{11} & \ldots & a_{1,n - 1} & y_{1} \\
 \vdots & & \vdots & \vdots \\
a_{n - 1,1} & \ldots & a_{n - 1,n - 1} & y_{n - 1} \\
y_{1} & \ldots & y_{n - 1} & 0
\end{matrix} \right|$$

是负定二次型,因此,由行列式的加法运算有

$$\begin{aligned}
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
\end{aligned}$$

其中， $\left| A_{n - 1} \right|$ 为 A 的顺序主子式.

当 $a_{1n},a_{2n},\cdots,a_{n - 1,n}$ 中至少有一个不为零时， $f_{n - 1}(a_{1n},a_{2n},\cdots,a_{n - 1,n}) < 0$ ，故 $|A| < a_{nn}|A_{n - 1}|$ .

当 $a_{1n} = a_{2n} = \ldots = a_{n - 1,n} = 0$ 时，则 $\left| \mathbf{A} \right| = a_{nn}\left| \mathbf{A}_{n - 1} \right|$ . 总之，有 $\left| \mathbf{A} \right| \leq a_{nn}\left| \mathbf{A}_{n - 1} \right|$ .

(2) 由(1)得

$$\left| \mathbf{A} \right| \leq a_{nn}\left| \mathbf{A}_{n - 1} \right| \leq a_{nn}a_{n - 1,n - 1}\left| \mathbf{A}_{n - 2} \right| \leq \ldots \leq a_{nn}a_{n - 1,n - 1}\ldots a_{22}a_{11}.$$

注 阿达马(Hadamard)不等式：设 $\mathbf{B} = \lbrack b_{ij}\rbrack$ 为 $n$ 阶实可逆矩阵，则

$$\mid \text{B} \mid^{2} \leq \prod_{i = 1}^{n}(b_{1i}^{2} + b_{2i}^{2} + \ldots + b_{ni}^{2}).$$

这只要令 $\mathbf{A} = {\mathbf{B}\mathbf{B}}^{T}$ 即可.如果令 $\mathbf{A} = \mathbf{B}^{T}\mathbf{B}$ ，可得

$$\mid \text{B} \mid^{2} \leq \prod_{j = 1}^{n}(b_{j1}^{2} + b_{j2}^{2} + \ldots + b_{jn}^{2}).$$

例 10.6 设 n 阶实矩阵 $A = \lbrack a_{ij}\rbrack$ ，若 $\sum_{j = 1}^{n}|a_{ij}| < 1,i = 1,2,\cdots,n$ ，则 $|\det A| < 1$ .

证 方法1 由于 $|\mathbf{A}| = \sum_{\lbrack i_{1}i_{2}\cdots i_{n}\rbrack}^{}( - 1)^{\tau\lbrack i_{1}i_{2}\cdots i_{n}\rbrack}a_{1i_{1}}a_{2i_{2}}\cdots a_{ni_{n}}$ ，所以

$$|\det A| \leq \sum_{\lbrack i_{1}i_{2}\ldots i_{n}\rbrack}^{}|a_{1i_{1}}||a_{2i_{2}}|\ldots|a_{ni_{n}}| \leq \prod_{i = 1}^{n}{\sum_{j = 1}^{n}|}a_{ij}| < 1.$$

方法 2 设 $\lambda$ 是 A 的任意一个特征值, 其对应的特征向量为 $\mathbf{\xi} = (x_{1},x_{2},\cdots,x_{n})^{T}$ , 则

$$A\xi = \lambda\xi,$$

即

$$\begin{bmatrix}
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
\end{bmatrix},$$

即

$$\left\{ \begin{matrix}
a_{11}x_{1} + a_{12}x_{2} + \ldots + a_{1n}x_{n} = \lambda x_{1}, \\
a_{21}x_{1} + a_{22}x_{2} + \ldots + a_{2n}x_{n} = \lambda x_{2}, \\
 \vdots \\
a_{n1}x_{1} + a_{n2}x_{2} + \ldots + a_{nn}x_{n} = \lambda x_{n}.
\end{matrix} \right.\ $$

设 $|x_{k}| = \max\{|x_{1}|,|x_{2}|,\cdots,|x_{n}|\}$ ，则

$$|\lambda| = \left| \lambda\frac{x_{k}}{x_{k}} \right| = \left| \frac{\sum_{j = 1}^{n}a_{kj}x_{j}}{x_{k}} \right| \leq \sum_{j = 1}^{n}|a_{kj}|\frac{|x_{j}|}{|x_{k}|} \leq \sum_{j = 1}^{n}|a_{kj}|.$$

由已知条件得

$$|\lambda| \leq \sum_{j = 1}^{n}|a_{kj}| < 1,$$

由 $\lambda$ 的任意性知， $|\lambda_{i}| < 1,i = 1,2,\cdots,n.$ 因此，由 $\det A = \lambda_{1}\lambda_{2}\cdots\lambda_{n}$ ，有 $|\det A| < 1.$

方法3 由 $\sum_{j = 1}^{n}|a_{ij}| < 1$ ，可得 $\sum_{j = 1}^{n}|a_{ij}|^{2} < 1$ ，利用阿达马不等式即得结论.

例 10.7 设 $A = \lbrack a_{ij}\rbrack \in R^{n \times n}$ ，如果 A 的元素满足： $|a_{ii}| > \sum_{\substack{j = 1 \\ j \neq i}}^{n}|a_{ij}|(i = 1,2,\cdots,n)$ ，则 A 可逆。进一步，若 $a_{ii} > \sum_{\substack{j = 1 \\ j \neq i}}^{n}|a_{ij}|,i = 1,2,\cdots,n$ ，则 $\det A > 0$ 。

证 反证法, 若 $\mathbf{A}$ 不是可逆矩阵, 则存在非零列向量 $x = \lbrack x_{1},x_{2},\cdots,x_{n}\rbrack^{T}$ , 使得 $Ax = 0$ . 取 $|x_{i}| = \max\{|x_{1}|,|x_{2}|,\cdots,|x_{n}|\}$ , 则 $x_{i} \neq 0$ , 由于 $a_{i1}x_{1} + a_{i2}x_{2} + \cdots + a_{in}x_{n} = 0$ , 于是

$$\mid a_{ii}x_{i} \mid = \left| \sum_{\substack{j = 1 \\ j \neq i}}^{n}a_{ij}x_{j} \right| \leq \sum_{\substack{j = 1 \\ j \neq i}}^{n} \mid a_{ij} \mid \mid x_{j} \mid \leq \mid x_{i} \mid \sum_{\substack{j = 1 \\ j \neq i}}^{n} \mid a_{ij} \mid ,$$

故 $|a_{ij}| \leq \sum_{\substack{j = 1 \\ j \neq i}}^{n}|a_{ij}|$ ，矛盾。所以 A 是可逆矩阵。

令

$$\mathbf{B} = \begin{bmatrix}
a_{11} & a_{12}x & \ldots & a_{1n}x \\
a_{21}x & a_{22} & \ldots & a_{2n}x \\
 \vdots & \vdots & & \vdots \\
a_{n1}x & a_{n2}x & \ldots & a_{nn}x
\end{bmatrix},$$

则 $f(x) = |\mathbf{B}|$ 是关于 $x$ 的一个实系数多项式. 当 $0 \leq x < 1$ 时, 有

$$a_{ii} > \sum_{\substack{j = 1 \\ j \neq i}}^{n}|a_{ij}| \geq \sum_{\substack{j = 1 \\ j \neq i}}^{n}|xa_{ij}|,\quad i = 1,2,\ldots,n,$$

故 $f(x) = |\mathbf{B}| \neq 0(0 \leq x \leq 1)$ . 由于 $f(0) > 0$ , 若 $f(1) = |\mathbf{A}| < 0$ , 由连续函数界值定理得矛盾. 问题得证.

例10.8 设 $\mathbf{A}$ 为(实)反对称阵， $\mathbf{D}$ 为对角元全大于0的对角阵，则 $|\mathbf{A} + \mathbf{D}| \neq 0$ ，且还有 $|\mathbf{A} + \mathbf{D}| > 0$ .

证 （1）反证，若 $|A + D| = 0$ ，则 $(A + D)X = 0$ 有非零解，设 $X_{1}$ 是其一个非零解。进而有 $\mathbf{X}_{1}^{T}(\mathbf{A} + \mathbf{D})\mathbf{X}_{1} = 0$ ，故 $\mathbf{X}_{1}^{T}\mathbf{A}\mathbf{X}_{1} + \mathbf{X}_{1}^{T}\mathbf{D}\mathbf{X}_{1} = 0$ 。因为 A 为反对称阵，所以 $X_{1}^{T}AX_{1} = 0$ ，最终得 $X_{1}^{T}DX_{1} = 0$ 。但是 $D = diag(a_{1},a_{2},\cdots,a_{n}),a_{i} > 0$ ，因此 $X_{1}^{T}DX_{1} > 0$ ，矛盾。所以 $|A + D| \neq 0$ 。

(2) 令 $f(x) = |x\mathbf{A} + \mathbf{D}|,x \in \lbrack 0,1\rbrack$ .

假设 $|\mathbf{A} + \mathbf{D}| < 0$ ，因为 $f(0) = |\mathbf{D}| > 0,f(1) = |\mathbf{A} + \mathbf{D}| < 0$ ，由介值定理可知，存在 $x_{0} \in (0,1)$ ，使得 $f(x_{0}) = |x_{0}\mathbf{A} + \mathbf{D}| = 0.$ 但是，

$$\left| x_{0}\mathbf{A} + \mathbf{D} \right| = x_{0}^{n}\left| \mathbf{A} + \frac{\mathbf{D}}{x_{0}} \right|,$$

$\frac{D}{x_{0}}$ 为对角元全大于0的对角阵.由第(1)步知 $\left| \mathbf{A} + \frac{\mathbf{D}}{x_{0}} \right| \neq 0$ ，矛盾，故 $|\mathbf{A} + \mathbf{D}| > 0.$

例 10.9 (1) 设 A 是 n 阶实矩阵, 试证: A 对称当且仅当 $AA^{T} = A^{2}$ .

(2) 设 A, B 为 n 阶实矩阵, 如果 A 为可逆阵, B 为 n 阶实反对称阵, 证明: $\left| A^{T}A + B \right| > 0$ .

证 (1) 必要性 因为 $\mathbf{A}$ 为对称矩阵, 则 $\mathbf{A} = \mathbf{A}^{T}$ , 所以 $\mathbf{A}\mathbf{A}^{T} = \mathbf{A}^{2}$ .

充分性 记 $\mathbf{K} = \mathbf{A} - \mathbf{A}^{T}$ ，则 $\mathbf{K}^{T} = - \mathbf{K}$ ，即 $\mathbf{K}$ 是 $n$ 阶实反对称矩阵.由于

$$\mathbf{K}\mathbf{K}^{T} = (\mathbf{A} - \mathbf{A}^{T})(\mathbf{A}^{T} - \mathbf{A}) = \mathbf{A}\mathbf{A}^{T} - (\mathbf{A}^{T})^{2} - \mathbf{A}^{2} + \mathbf{A}^{T}\mathbf{A},$$

以及

$$tr\left( \mathbf{A}^{T} \right)^{2} = tr\left( \mathbf{A}^{2} \right)^{T} = tr\mathbf{A}^{2},\quad tr\left( \mathbf{A}\mathbf{A}^{T} \right) = tr\left( \mathbf{A}^{T}\mathbf{A} \right),$$

所以 $tr({\mathbf{K}\mathbf{K}}^{T}) = 2tr({\mathbf{A}\mathbf{A}}^{T} - \mathbf{A}^{2})$ . 由于 $AA^{T} = A^{2}$ ，则 $tr({\mathbf{K}\mathbf{K}}^{T}) = 0$ 。记 $K = \left\lbrack a_{ij} \right\rbrack$ ，则 $0 = tr({\mathbf{K}\mathbf{K}}^{T}) = \sum_{i,j}^{}a_{ij}^{2}$ ，所以 $a_{ij} = 0,i,j = 1,2,\cdots,n$ 。因此， $K = A - A^{T} = 0$ 。所以，A 对称。

(2) 因为 $A^{T}A + B$ 是 n 阶实矩阵, 所以它的特征值是实数, 或者以共轭复数形式成对出现. 对任意非零列向量 X (实向量), 由于 A 为可逆阵, 有 $AX \neq 0$ , 进一步得

$X^{T}(A^{T}A + B)X = X^{T}A^{T}AX + X^{T}BX = (AX)^{T}(AX) + 0 = (AX)^{T}(AX) > 0.$ 假设 $\lambda$ 是 $A^{T}A + B$ 的一个实特征值， $\alpha$ 是其对应的实特征向量，则由已经证明的结论有 $\alpha^{T}(A^{T}A + B)\alpha > 0$ ，即 $\lambda\alpha^{T}\alpha > 0$ ，也就是说 $A^{T}A + B$ 的实特征值一定大于零。由于 $A^{T}A + B$ 的行列式等于它的特征值之积，故 $|A^{T}A + B| > 0$ 。

例 10.10 设 A, B 均为 n 阶方阵, $A_{ij}$ 为 A 中元素 $a_{ij}$ 的代数余子式, 且 $\mathbf{AB} = (\mathbf{B} - \mathbf{A}^{*})\mathbf{A}$ , 证明: $|A| = 0$ ; 当 $a_{ij} = A_{ij}$ 时, 如果 A 为实矩阵, 则 A = 0.

证 由 $AB = (B - A^{*})A$ ，有 $AB = BA - A^{*}A = BA - |A|E$ ，即 $BA - AB = |A|E$ 。由于 $tr(AB) = tr(BA)$ ，即 $AB - BA$ 的主对角线元素和一定都是0，故 $|A| = 0$ 。

进一步，由行列式展开定理得 $|\mathbf{A}| = \sum_{i = 1}^{n}a_{ij}A_{ij}$ . 当 $a_{ij} = A_{ij}$ 时，有 $|\mathbf{A}| = \sum_{i = 1}^{n}a_{ij}^{2}$ .
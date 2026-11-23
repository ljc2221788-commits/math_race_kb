chars=11174 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 线性代数 | part=2/7
(2) 设 $\left\{ \begin{matrix}
    x_{n} = 2x_{n - 1} - y_{n - 1}, \\
    y_{n} = \frac{3}{2}x_{n - 1} - \frac{1}{2}y_{n - 1},
    \end{matrix} \right.\$ 且 $x_{0} = - 1,y_{0} = 1$ ，试求 $\lim_{n \rightarrow \infty}x_{n},\lim_{n \rightarrow \infty}y_{n}$ .

解 方法 1 $x_{n} - y_{n} = \frac{1}{2}(x_{n - 1} - y_{n - 1}) = \frac{1}{2^{n}}(x_{0} - y_{0}) = - \frac{1}{2^{n - 1}},x_{n} - 2y_{n} = - x_{n - 1}$ , 消去 $y_{n}$ 得 $x_{n} = \frac{3}{2}x_{n - 1} - \frac{1}{2}x_{n - 2}$ , 再用递推法.

方法2 把 $y_{n} = \frac{1}{2}(x_{n} + x_{n - 1})$ 代入 $x_{n} = 2x_{n - 1} - y_{n - 1}$ ，得 $x_{n} = \frac{3}{2}x_{n - 1} - \frac{1}{2}x_{n - 2}$ ，再用递推法.

方法3 由 $x_{n} = 2x_{n - 1} - y_{n - 1}$ ，得 $y_{n - 1} = - x_{n} + 2x_{n - 1}$ ，即有 $y_{n} = - x_{n + 1} + 2x_{n}$ 把所得两式代入 $y_{n} = \frac{3}{2}x_{n - 1} - \frac{1}{2}y_{n - 1}$ ，得 $x_{n + 1} = \frac{3}{2}x_{n} - \frac{1}{2}x_{n - 1}$ . 再用递推法.

## 第二种方法：生成函数(母函数)法.

设 $a_{n + 2} + c_{1}a_{n + 1} + c_{2}a_{n} = 0$ ，考虑幂级数 $S(x) = \sum_{n = 0}^{\infty}a_{n}x^{n}$ ，则

$$(1 + c_{1}x + c_{2}x^{2})S(x) = a_{0} + (a_{1} + c_{1}a_{0})x + \sum_{n = 0}^{\infty}(a_{n + 2} + c_{1}a_{n + 1} + c_{2}a_{n})x^{n + 2},$$

$$S(x) = \frac{a_{0} + (a_{1} + c_{1}a_{0})x}{1 + c_{1}x + c_{2}x^{2}},$$

泰勒展开为幂级数即得 $a_{n}$

(3) 已知 $x_{0} = - 1,x_{1} = - 3,x_{n} = \frac{3}{2}x_{n - 1} - \frac{1}{2}x_{n - 2}$ . 求 $x_{n}$ .

解

$$\begin{aligned}
S(x) & = \frac{- 1 + \left( - 3 + \frac{3}{2} \right)x}{1 - \frac{3}{2}x + \frac{1}{2}x^{2}} = \frac{- 8}{x - 2} + \frac{5}{x - 1} = \frac{4}{1 - \frac{x}{2}} + \frac{- 5}{1 - x} \\
 & = \sum_{n = 0}^{\infty}\left( \frac{4}{2^{n}} - 5 \right)x^{n}.
\end{aligned}$$

第三种方法：方阵幂法.

把 $\left\{ \begin{aligned}
x_{n} & = 2x_{n - 1} - y_{n - 1}, \\
y_{n} & = \frac{3}{2}x_{n - 1} - \frac{1}{2}y_{n - 1},
\end{aligned} \right.\$ 写为

$$\begin{bmatrix}
x_{n} \\
y_{n}
\end{bmatrix} = \begin{bmatrix}
2 & - 1 \\
\frac{3}{2} & - \frac{1}{2}
\end{bmatrix}\begin{bmatrix}
x_{n - 1} \\
y_{n - 1}
\end{bmatrix} = \ldots = \begin{bmatrix}
2 & - 1 \\
\frac{3}{2} & - \frac{1}{2}
\end{bmatrix}^{n}\begin{bmatrix}
x_{0} \\
y_{0}
\end{bmatrix},$$

令

$$\mathbf{A} = \begin{bmatrix}
2 & - 1 \\
\frac{3}{2} & - \frac{1}{2}
\end{bmatrix},$$

则 $\mathbf{A}$ 的特征值为 $\lambda_{1} = 1,\lambda_{2} = \frac{1}{2}$ , 对应的特征向量为

$$\begin{bmatrix}
1 \\
1
\end{bmatrix},\quad\begin{bmatrix}
2 \\
3
\end{bmatrix},$$

令

$$\mathbf{P} = \begin{bmatrix}
1 & 2 \\
1 & 3
\end{bmatrix},$$

则

$$\mathbf{A}^{n} = \mathbf{P}\mathbf{\Lambda}^{n}\mathbf{P}^{- 1} = \begin{bmatrix}
1 & 2 \\
1 & 3
\end{bmatrix}\begin{bmatrix}
1 & 0 \\
0 & \frac{1}{2^{n}}
\end{bmatrix}\begin{bmatrix}
3 & - 2 \\
 - 1 & 1
\end{bmatrix} = \begin{bmatrix}
3 - \frac{2}{2^{n}} & - 2 + \frac{2}{2^{n}} \\
3 - \frac{3}{2^{n}} & - 2 + \frac{3}{2^{n}}
\end{bmatrix},$$

$$\begin{bmatrix}
x_{n} \\
y_{n}
\end{bmatrix} = \begin{bmatrix}
 - 2 + \frac{3}{2^{n}} & 3 - \frac{2}{2^{n}} \\
 - 2 + \frac{2}{2^{n}} & 3 - \frac{3}{2^{n}}
\end{bmatrix}\begin{bmatrix}
 - 1 \\
1
\end{bmatrix} = \begin{bmatrix}
 - 5 + \frac{4}{2^{n}} \\
 - 5 + \frac{6}{2^{n}}
\end{bmatrix},$$

故 $\lim_{n \rightarrow \infty}x_{n} = - 5,\lim_{n \rightarrow \infty}y_{n} = - 5.$

如果把(1)写为

$$\begin{bmatrix}
D_{n} \\
D_{n - 1}
\end{bmatrix} = \begin{bmatrix}
\alpha + \beta & - \alpha\beta \\
1 & 0
\end{bmatrix}\begin{bmatrix}
D_{n - 1} \\
D_{n - 2}
\end{bmatrix} = \ldots = \begin{bmatrix}
\alpha + \beta & - \alpha\beta \\
1 & 0
\end{bmatrix}^{n - 2}\begin{bmatrix}
D_{2} \\
D_{1}
\end{bmatrix},$$

问题转换为求

$$\begin{bmatrix}
\alpha + \beta & - \alpha\beta \\
1 & 0
\end{bmatrix}$$

的方幂. 此时, $\lambda_{1} = \alpha,\lambda_{2} = \beta$ . 当 $\alpha \neq \beta$ 时, 方阵可以对角化, 方幂很容易求出. 当 $\alpha = \beta$ 时, 方阵不能对角化, 方幂不容易求出, 这时用前面两种方法更好些.

(4) 证明：

$$\left| \begin{matrix}
a_{1} & b_{1} & & \\
c_{1} & a_{2} & \ddots & \\
 & \ddots & \ddots & b_{n - 1} \\
 & & c_{n - 1} & a_{n}
\end{matrix} \right| = \left| \begin{matrix}
a_{1} & b_{1}c_{1} & & \\
1 & a_{2} & \ddots & \\
 & \ddots & \ddots & b_{n - 1}c_{n - 1} \\
 & & 1 & a_{n}
\end{matrix} \right|$$

证

$$\begin{aligned}
D_{n} & = \left| \begin{matrix}
a_{1} & b_{1} & & \\
c_{1} & a_{2} & & \\
 & \ddots & \ddots & b_{n - 1} \\
 & & c_{n - 1} & a_{n}
\end{matrix} \right| = a_{1}\left| \begin{matrix}
a_{2} & b_{2} & & \\
c_{2} & a_{3} & \ddots & \\
 & \ddots & \ddots & b_{n - 1} \\
 & & c_{n - 1} & a_{n}
\end{matrix} \right| \\
 & - b_{1}\left| \begin{matrix}
c_{1} & b_{2} & & \\
 & a_{3} & b_{3} & \\
 & c_{3} & a_{4} & \ddots \\
 & & \ddots & \ddots & b_{n - 1} \\
 & & & c_{n - 1} & a_{n}
\end{matrix} \right| \\
 & = a_{1}\left| \begin{matrix}
a_{2} & b_{2} & & \\
c_{2} & a_{3} & \ddots & \\
 & \ddots & \ddots & b_{n - 1} \\
 & & c_{n - 1} & a_{n}
\end{matrix} \right| - b_{1}c_{1}\left| \begin{matrix}
a_{3} & b_{3} & & \\
c_{3} & a_{4} & \ddots & \\
 & \ddots & \ddots & b_{n - 1} \\
 & & c_{n - 1} & a_{n}
\end{matrix} \right| \\
 & = a_{1}D_{n - 1} - b_{1}c_{1}D_{n - 2}.
\end{aligned}$$

$$\begin{matrix}
B_{n} = \left| \begin{matrix}
a_{1} & b_{1}c_{1} & & & \\
1 & a_{2} & \ddots & & \\
 & \ddots & \ddots & b_{n - 1}a_{n - 1} \\
 & & 1 & a_{n}
\end{matrix} \right| \\
 = a_{1}\left| \begin{matrix}
a_{2} & b_{2}c_{2} & & & \\
1 & a_{3} & \ddots & & \\
 & \ddots & \ddots & b_{n - 1}c_{n - 1} \\
 & & 1 & a_{n}
\end{matrix} \right| - b_{1}c_{1}\left| \begin{matrix}
a_{3} & b_{3}c_{3} & & \\
1 & a_{4} & \ddots & \\
 & \ddots & \ddots & b_{n - 1}c_{n - 1} \\
 & & 1 & a_{n}
\end{matrix} \right| \\
 = a_{1}B_{n - 1} - b_{1}c_{1}B_{n - 2}.
\end{matrix}$$

当 n=1 时， $D_{1} = B_{1} = a_{1}$ ;

当 $n = 2$ 时， $D_{2} = \left| \begin{matrix}
a_{1} & b_{1} \\
c_{1} & a_{2}
\end{matrix} \right| = a_{1}a_{2} - b_{1}c_{1},B_{2} = \left| \begin{matrix}
a_{1} & b_{1}c_{1} \\
1 & a_{2}
\end{matrix} \right| = a_{1}a_{2} - b_{1}c_{1}$ ，结论成立.

假设 $n \leq k$ 时， $D_{n} = B_{n}$ ，往证 $n = k + 1$ 时， $D_{k + 1} = B_{k + 1}$ 也成立。

$$\begin{aligned}
D_{k + 1} & = a_{1}\left| \begin{matrix}
a_{2} & b_{2} & & \\
c_{2} & a_{3} & \ddots & \\
 & \ddots & \ddots & b_{k} \\
 & & c_{k} & a_{k + 1}
\end{matrix} \right| - b_{1}c_{1}\left| \begin{matrix}
a_{3} & b_{3} & & \\
c_{3} & a_{4} & \ddots & \\
 & \ddots & \ddots & b_{k} \\
 & & c_{k} & a_{k + 1}
\end{matrix} \right| \\
 & = a_{1}D_{k} - b_{1}c_{1}D_{k - 1}. \\
B_{k + 1} & = a_{1}\left| \begin{matrix}
a_{2} & b_{2}c_{2} & & \\
1 & a_{3} & \ddots & \\
 & \ddots & \ddots & b_{k}c_{k} \\
 & & 1 & a_{k + 1}
\end{matrix} \right| - b_{1}c_{1}\left| \begin{matrix}
a_{3} & b_{3}c_{3} & & \\
1 & a_{4} & \ddots & \\
 & \ddots & \ddots & b_{k}c_{k} \\
 & & 1 & a_{k + 1}
\end{matrix} \right| \\
 & = a_{1}B_{k} - b_{1}c_{1}B_{k - 1}.
\end{aligned}$$

所以， $D_{k + 1} = B_{k + 1}$

例10.3 设 $n$ 阶方阵 $\mathbf{A},\mathbf{B}$ 满足： $\mathbf{A}^{k} = \mathbf{0},\mathbf{AB} = \mathbf{BA}$ ，则 $|\mathbf{A} + \mathbf{B}| = |\mathbf{B}|$

证 方法1 不妨设 $\mathbf{B}$ 可逆（否则用一个极限过程），则 $(\mathbf{B}^{- 1}\mathbf{A})^{k} = 0$ ，于是 $\mathbf{B}^{- 1}\mathbf{A}$ 的特征值全为 $0,\mathbf{E} + \mathbf{B}^{- 1}\mathbf{A}$ 的特征值全为1，因此 $|\mathbf{E} + \mathbf{B}^{- 1}\mathbf{A}| = 1$ ，进而得

$$\left| \mathbf{A} + \mathbf{B} \right| = \left| \mathbf{B} \right|\left| \mathbf{E} + \mathbf{B}^{- 1}\mathbf{A} \right| = \left| \mathbf{B} \right|.$$

方法2 若 $|\mathbf{B}| \neq 0$ ，利用方法1可得结论.若 $|\mathbf{B}| = 0$ ，利用已知条件 $\mathbf{A}^{k} =$ 0,AB=BA，把 $(\mathbf{A} + \mathbf{B})^{k}$ 按照二项式展开得

$$(\mathbf{A} + \mathbf{B})^{k} = \sum_{i = 0}^{k}C_{k}^{i}\mathbf{A}^{i}\mathbf{B}^{k - i} = \sum_{i = 0}^{k - 1}C_{k}^{i}\mathbf{A}^{i}\mathbf{B}^{k - i} = \mathbf{CB},$$

则

$$\left| (\mathbf{A} + \mathbf{B})^{k} \right| = |\mathbf{C}||\mathbf{B}| = 0,\quad|\mathbf{A} + \mathbf{B}| = 0,\quad|\mathbf{A} + \mathbf{B}| = |\mathbf{B}|.$$

注 在行列式和矩阵的运算中(方阵求逆要求行列式不为0)，实质上可以看作多元连续函数的运算，因此，在计算的时候往往可以忽略间断情形.下面给出几个例子说明.

(1) 在例 10.3 方法 1 中, 若 B 不可逆, 可以设计可逆矩阵序列 $\{ B_{m}\}$ 满足

$$\mathbf{A}\mathbf{B}_{m} = \mathbf{B}_{m}\mathbf{A},\quad\lim_{m \rightarrow \infty}\mathbf{B}_{m} = \mathbf{B},$$

从而在等式两边求极限 $|\mathbf{A} + \mathbf{B}_{m}| = |\mathbf{B}_{m}|$ ，即得 $|\mathbf{A} + \mathbf{B}| = |\mathbf{B}|$ .

(2) 计算

$$D_{n} = \left| \begin{matrix}
a_{0} & 1 & 1 & \ldots & 1 \\
1 & a_{1} & 0 & \ldots & 0 \\
1 & 0 & a_{2} & \ldots & 0 \\
 \vdots & \vdots & \vdots & & \vdots \\
1 & 0 & 0 & \ldots & a_{n - 1}
\end{matrix} \right|.$$

解 若 $a_{1}a_{2}\cdots a_{n - 1} \neq 0$ ，则第 1 行分别减去第 $i(2 \leq i \leq n)$ 行的 $\frac{1}{a_{i - 1}}$ 倍得到

$$\begin{aligned}
D_{n} & = a_{1}a_{2}\ldots a_{n - 1}\left( a_{0} - \sum_{i = 1}^{n - 1}\frac{1}{a_{i}} \right) \\
 & = a_{0}a_{1}a_{2}\ldots a_{n - 1} - a_{2}a_{3}\ldots a_{n - 1} - a_{1}a_{2}\ldots a_{n - 1} - a_{1}a_{2}\ldots a_{n - 2}.
\end{aligned}$$

若 $a_{1},a_{2},\cdots,a_{n - 1}$ 中有为零的，直接计算所得结果包含在上面结果中。原因在于所得结果中并不含 $\frac{1}{a_{i - 1}}(2 \leq i \leq n)$ 。例如， $a_{1} = 0$ ，可视为

$$\lim_{a_{1} \rightarrow 0}D_{n} = \lim_{a_{1} \rightarrow 0}a_{1}a_{2}\ldots a_{n - 1}\left( a_{0} - \sum_{i = 1}^{n - 1}\frac{1}{a_{i}} \right) = - a_{2}\ldots a_{n - 1}.$$

(3) 设 A, B, C, D 都是 n 阶方阵, A 可逆, AC = CA. 证明:

$$\left| \begin{matrix}
\mathbf{A} & \mathbf{B} \\
\mathbf{C} & \mathbf{D}
\end{matrix} \right| = |\mathbf{AD} - \mathbf{CB}|.$$

证 由于

$$\begin{bmatrix}
\mathbf{E} & \mathbf{0} \\
 - {\mathbf{C}\mathbf{A}}^{- 1} & \mathbf{E}
\end{bmatrix}\begin{bmatrix}
\mathbf{A} & \mathbf{B} \\
\mathbf{C} & \mathbf{D}
\end{bmatrix} = \begin{bmatrix}
\mathbf{A} & \mathbf{B} \\
\mathbf{0} & - {\mathbf{C}\mathbf{A}}^{- 1}\mathbf{B} + \mathbf{D}
\end{bmatrix},$$

所以

$$\begin{aligned}
\left| \begin{matrix}
\mathbf{A} & \mathbf{B} \\
\mathbf{C} & \mathbf{D}
\end{matrix} \right| & = \left| \begin{matrix}
\mathbf{A} & \mathbf{B} \\
\mathbf{0} & - {\mathbf{C}\mathbf{A}}^{- 1}\mathbf{B} + \mathbf{D}
\end{matrix} \right| = |\mathbf{A}|| - {\mathbf{C}\mathbf{A}}^{- 1}\mathbf{B} + \mathbf{D}| = | - {\mathbf{A}\mathbf{C}\mathbf{A}}^{- 1}\mathbf{B} + \mathbf{A}\mathbf{D}| \\
 & = | - {\mathbf{C}\mathbf{A}\mathbf{A}}^{- 1}\mathbf{B} + \mathbf{A}\mathbf{D}| = |\mathbf{A}\mathbf{D} - \mathbf{C}\mathbf{B}|.
\end{aligned}$$

当 $\mathbf{A}$ 不可逆时，上述结论也正确.此时可以设计可逆矩阵序列 $\{\mathbf{A}_{m}\}$ 满足

$$\mathbf{A}_{m}\mathbf{C} = {\mathbf{C}\mathbf{A}}_{m},\quad\lim_{m \rightarrow (\infty)}\mathbf{A}_{m} = \mathbf{A},$$

然后在等式

$$\left| \begin{matrix}
\mathbf{A}_{m} & \mathbf{B} \\
\mathbf{C} & \mathbf{D}
\end{matrix} \right| = |\mathbf{A}_{m}\mathbf{D} - \mathbf{CB}|$$

中求极限即得结论.

(4) 设 n 阶方阵 A, B 可逆, 证明 $(AB)^{*} = B^{*}A^{*}$ .

证 $(\mathbf{AB})^{*} = |\mathbf{AB}|(\mathbf{AB})^{- 1} = |\mathbf{A}||\mathbf{B}|\mathbf{B}^{- 1}\mathbf{A}^{- 1} = (|\mathbf{B}|\mathbf{B}^{- 1})(|\mathbf{A}|\mathbf{A}^{- 1}) =$ $\mathbf{B}^{*}\mathbf{A}^{*}$

当 A, B 不可逆时, 上述结论也正确.

例10.4（1）设 $\mathbf{A}$ 是 $n$ 阶方阵， $\alpha,\beta$ 是 $n$ 维列向量， $a$ 是数，则 $\left| \begin{matrix}
\mathbf{A} & \mathbf{\beta} \\
\mathbf{\alpha}^{T} & a
\end{matrix} \right| = a|\mathbf{A}| - \mathbf{\alpha}^{T}\mathbf{A}^{*}\mathbf{\beta}$ ;

(2) 设 A 是 n 阶方阵, $\alpha,\beta$ 是 n 维列向量, 则 $\left| A + \alpha\beta^{T} \right| = |A| + \beta^{T}A^{*}\alpha$ ;

(3) 计算

$$D_{n} = \left| \begin{matrix}
d & b & b & \ldots & b \\
c & x & a & \ldots & a \\
c & a & x & \ldots & a \\
 \vdots & \vdots & \vdots & & \vdots \\
c & a & a & \ldots & x
\end{matrix} \right|.$$

解（1）不妨设 $\mathbf{A}$ 可逆，有
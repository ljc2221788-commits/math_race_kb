chars=11469 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 线性代数 | part=1/7
<!-- src_book=《大学数学竞赛指导》 | volume=vol1 | chapter=# 线性代数 -->
# 线性代数

第3部分

大学数学竞赛指导

第10讲 行列式

第11讲 矩阵

第12讲 线性方程组

第13讲 二次型

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId102.jpg){width="6.0in" height="6.069263998250219in"}

## 行列式

第10讲

大学数学竞赛指导

10.1 计算行列式

$$\left| \begin{matrix}
a & b & c & d \\
 - b & a & - d & c \\
 - c & d & a & - b \\
 - d & - c & b & a
\end{matrix} \right|.$$

解

$$\begin{aligned}
 & \left| \begin{matrix}
a & b & c & d \\
 - b & a & - d & c \\
 - c & d & a & - b \\
 - d & - c & b & a
\end{matrix} \right|^{2} \\
 & = \left| \begin{matrix}
a & b & c & d \\
 - b & a & - d & c \\
 - c & d & a & - b \\
 - d & - c & b & a
\end{matrix} \right|\left| \begin{matrix}
a & - b & - c & - d \\
b & a & d & - c \\
c & - d & a & b \\
d & c & - b & a.
\end{matrix} \right| \\
 & = \left| \begin{matrix}
a^{2} + b^{2} + c^{2} + d^{2} & & & \\
 & a^{2} + b^{2} + c^{2} + d^{2} & & \\
 & & a^{2} + b^{2} + c^{2} + d^{2} & \\
 & & a^{2} + b^{2} + c^{2} + d^{2} & \\
 & & a^{2} + b^{2} + c^{2} + d^{2}
\end{matrix} \right| \\
 & = (a^{2} + b^{2} + c^{2} + d^{2})^{4}.
\end{aligned}$$

故原式 $= (a^{2} + b^{2} + c^{2} + d^{2})^{2}$

注 计算行列式,有一种方法是考虑其对应方阵,再乘以一个适当的方阵或者把行列式对应的方阵改写为两个方阵的乘积.下面有3道习题,读者可以按照提示进行计算.

$$\left| \begin{matrix}
a & b & c & d \\
b & a & d & c \\
c & d & a & b \\
d & c & b & a
\end{matrix} \right|.$$

提示

$$\left| \begin{matrix}
a & b & c & d \\
b & a & d & c \\
c & d & a & b \\
d & c & b & a
\end{matrix} \right|\left| \begin{matrix}
1 & 1 & 1 & 1 \\
1 & 1 & - 1 & - 1 \\
1 & - 1 & 1 & - 1 \\
1 & - 1 & - 1 & 1
\end{matrix} \right|.$$

$$(2)D = \left| \begin{matrix}
a_{1} & a_{2} & a_{3} & \ldots & a_{n - 1} & a_{n} \\
a_{n} & a_{1} & a_{2} & \ldots & a_{n - 2} & a_{n - 1} \\
a_{n - 1} & a_{n} & a_{1} & \ldots & a_{n - 3} & a_{n - 2} \\
 \vdots & \vdots & \vdots & & \vdots & \vdots \\
a_{3} & a_{4} & a_{5} & \ldots & a_{1} & a_{2} \\
a_{2} & a_{3} & a_{4} & \ldots & a_{n} & a_{1}
\end{matrix} \right|$$

(循环行列式).

提示 令 $f(x) = a_{1} + a_{2}x + a_{3}x^{2} + \ldots + a_{n}x^{n - 1},\varepsilon_{0},\varepsilon_{1},\ldots,\varepsilon_{n - 1}$ 为 1 的全部 $n$ 次单位根， $\varepsilon = e^{\frac{2\pi i}{n}}$ ，则 $\varepsilon_{k} = \varepsilon^{k}$ ，记

$$\Delta = \left| \begin{matrix}
1 & 1 & 1 & \ldots & 1 \\
1 & \varepsilon & \varepsilon^{2} & \ldots & \varepsilon^{n - 1} \\
1 & \varepsilon^{2} & \varepsilon^{4} & \ldots & \varepsilon^{2(n - 1)} \\
 \vdots & \vdots & \vdots & & \vdots \\
1 & \varepsilon^{n - 1} & \varepsilon^{2(n - 1)} & \ldots & \varepsilon^{(n - 1)(n - 1)}
\end{matrix} \right|.$$

考虑

$$\begin{aligned}
D\Delta = & \left| \begin{matrix}
f(1) & f(\varepsilon) & f(\varepsilon^{2}) & \ldots & f(\varepsilon^{n - 1}) \\
f(1) & \varepsilon f(\varepsilon) & \varepsilon^{2}f(\varepsilon^{2}) & \ldots & \varepsilon^{n - 1}f(\varepsilon^{n - 1}) \\
f(1) & \varepsilon^{2}f(\varepsilon) & \varepsilon^{4}f(\varepsilon^{2}) & \ldots & \varepsilon^{2(n - 1)}f(\varepsilon^{n - 1}) \\
 \vdots & \vdots & \vdots & & \vdots \\
f(1) & \varepsilon^{n - 1}f(\varepsilon) & \varepsilon^{2(n - 1)}f(\varepsilon^{2}) & \ldots & \varepsilon^{(n - 1)(n - 1)}f(\varepsilon^{n - 1})
\end{matrix} \right| \\
 = & f(1)f(\varepsilon)\ldots f(\varepsilon^{n - 1})\Delta,
\end{aligned}$$

因此， $D = f(1)f(\varepsilon)\cdots f(\varepsilon^{n - 1})$ .

$$D_{n} = \left| \begin{matrix}
\cos(\alpha_{1} - \beta_{1}) & \cos(\alpha_{1} - \beta_{2}) & \ldots & \cos(\alpha_{1} - \beta_{n}) \\
\cos(\alpha_{2} - \beta_{1}) & \cos(\alpha_{2} - \beta_{2}) & \ldots & \cos(\alpha_{2} - \beta_{n}) \\
 \vdots & \vdots & & \vdots \\
\cos(\alpha_{n} - \beta_{1}) & \cos(\alpha_{n} - \beta_{2}) & \ldots & \cos(\alpha_{n} - \beta_{n})
\end{matrix} \right|$$

提示

$$\begin{aligned}
D_{n} & = \left| \begin{bmatrix}
\cos\alpha_{1} & \sin\alpha_{1} \\
\cos\alpha_{2} & \sin\alpha_{2} \\
 \vdots & \vdots \\
\cos\alpha_{n} & \sin\alpha_{n}
\end{bmatrix}\begin{bmatrix}
\cos\beta_{1} & \cos\beta_{2} & \ldots & \cos\beta_{n} \\
\sin\beta_{1} & \sin\beta_{2} & \ldots & \sin\beta_{n}
\end{bmatrix} \right| \\
 & = \left| \begin{bmatrix}
\cos\alpha_{1} & \sin\alpha_{1} & 0 & \ldots & 0 \\
\cos\alpha_{2} & \sin\alpha_{2} & 0 & \ldots & 0 \\
 \vdots & \vdots & \vdots & & \vdots \\
\cos\alpha_{n} & \sin\alpha_{n} & 0 & \ldots & 0
\end{bmatrix}_{n \times n}\begin{bmatrix}
\cos\beta_{1} & \cos\beta_{2} & \ldots & \cos\beta_{n} \\
\sin\beta_{1} & \sin\beta_{2} & \ldots & \sin\beta_{n} \\
0 & 0 & \ldots & 0 \\
 \vdots & \vdots & & \vdots \\
0 & 0 & \ldots & 0
\end{bmatrix}_{n \times n} \right| \\
 & = \left\{ \begin{matrix}
\cos(\alpha_{1} - \beta_{1}), & n = 1, \\
\sin(\alpha_{1} - \alpha_{2})\sin(\beta_{1} - \beta_{2}), & n = 2, \\
0 & n \geq 3.
\end{matrix} \right.\ 
\end{aligned}$$

例10.2 计算

$$D_{n} = \left| \begin{matrix}
1 + a_{1}^{2} & a_{1}a_{2} & \ldots & a_{1}a_{n - 1} & a_{1}a_{n} \\
a_{2}a_{1} & 2 + a_{2}^{2} & \ldots & a_{2}a_{n - 1} & a_{2}a_{n} \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n - 1}a_{1} & a_{n - 1}a_{2} & \ldots & (n - 1) + a_{n - 1}^{2} & a_{n - 1}a_{n} \\
a_{n}a_{1} & a_{n}a_{2} & \ldots & a_{n - 1}a_{n} & n + a_{n}^{2}
\end{matrix} \right|.$$

解 方法 1 把行列式 $D_{n}$ 增加一行, 增加一列变成一个与 $D_{n}$ 等值的 $n + 1$ 阶行列式

$$\begin{aligned}
D_{n} & = \left| \begin{matrix}
1 + a_{1}^{2} & a_{1}a_{2} & \ldots & a_{1}a_{n - 1} & a_{1}a_{n} \\
a_{2}a_{1} & 2 + a_{2}^{2} & \ldots & a_{2}a_{n - 1} & a_{2}a_{n} \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n - 1}a_{1} & a_{n - 1}a_{2} & \ldots & (n - 1) + a_{n - 1}^{2} & a_{n - 1}a_{n} \\
a_{n}a_{1} & a_{n}a_{2} & \ldots & a_{n - 1}a_{n} & n + a_{n}^{2}
\end{matrix} \right| \\
 & = \left| \begin{matrix}
1 & a_{1} & a_{2} & \ldots & a_{n - 1} & a_{n} \\
0 & 1 + a_{1}^{2} & a_{1}a_{2} & \ldots & a_{1}a_{n - 1} & a_{1}a_{n} \\
0 & a_{2}a_{1} & 2 + a_{2}^{2} & \ldots & a_{2}a_{n - 1} & a_{2}a_{n} \\
 \vdots & \vdots & \vdots & & \vdots & \vdots \\
0 & a_{n - 1}a_{1} & a_{n - 1}a_{2} & \ldots & (n - 1) + a_{n - 1}^{2} & a_{n - 1}a_{n} \\
0 & a_{n}a_{1} & a_{n}a_{2} & \ldots & a_{n}a_{n - 1} & n + a_{n}^{2}
\end{matrix} \right|.
\end{aligned}$$

第 1 行元素分别乘 $( - a_{1}),( - a_{2}),\cdots,( - a_{n})$ 加到第 2,3, $\cdots,n + 1$ 行上，得

$$D_{n} = \left| \begin{matrix}
1 & a_{1} & a_{2} & \ldots & a_{n - 1} & a_{n} \\
 - a_{1} & 1 & 0 & \ldots & 0 & 0 \\
 - a_{2} & 0 & 2 & \ldots & 0 & 0 \\
 \vdots & \vdots & \vdots & & \vdots & \vdots \\
 - a_{n - 1} & 0 & 0 & \ldots & n - 1 & 0 \\
 - a_{n} & 0 & 0 & \ldots & 0 & n
\end{matrix} \right|,$$

将第 2,3,4, $\cdots$ ,n+1 列分别乘 $a_{1},\frac{a_{2}}{2},\frac{a_{3}}{3},\cdots,\frac{a_{n}}{n}$ 加到第 1 列上去，得到一个上三角形行列式，计算得

$$D_{n} = n!\left( 1 + \sum_{i = 1}^{n}\frac{a_{i}^{2}}{i} \right).$$

方法2 将第 $n$ 列视为两项和，把 $D_{n}$ 拆成两个行列式的和，可得递推公式

$$\begin{aligned}
D_{n} & = \left| \begin{matrix}
1 + a_{1}^{2} & a_{1}a_{2} & \ldots & a_{1}a_{n - 1} & a_{1}a_{n} \\
a_{2}a_{1} & 2 + a_{2}^{2} & \ldots & a_{2}a_{n - 1} & a_{2}a_{n} \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n - 1}a_{1} & a_{n - 1}a_{2} & \ldots & (n - 1) + a_{n - 1}^{2} & a_{n - 1}a_{n} \\
a_{n}a_{1} & a_{n}a_{2} & \ldots & a_{n}a_{n - 1} & n + a_{n}^{2}
\end{matrix} \right| \\
 & = \left| \begin{matrix}
1 + a_{1}^{2} & a_{1}a_{2} & \ldots & a_{1}a_{n - 1} & a_{1}a_{n} \\
a_{2}a_{1} & 2 + a_{2}^{2} & \ldots & a_{2}.a_{n - 1} & a_{2}a_{n} \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n - 1}a_{1} & a_{n - 1}a_{2} & \ldots & (n - 1) + a_{n - 1}^{2} & a_{n - 1}a_{m} \\
a_{n}a_{1} & a_{n}a_{2} & \ldots & a_{n}.a_{n - 1} & a_{n}^{2}
\end{matrix} \right| \\
 & + \left| \begin{matrix}
1 + a_{1}^{2} & a_{1}.a_{2}. & \ldots & a_{1}.a_{n - 1}. & 0 \\
a_{2}.a_{1}. & 2 + a_{2}.^{2}. & \ldots & a_{2}.a_{n - 1}. & 0 \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n - 1}.a_{1}. & a_{n - 1}.a_{2}. & \ldots & (n - 1). + a_{n}.^{2}.^{- 1}. & 0 \\
a_{n}.a_{1}. & a_{n}.a_{2}. & \ldots & a_{n}.a_{n - 1}. & n
\end{matrix} \right| \\
 & = a_{n}\left| \begin{matrix}
1 + a_{1}^{2}. & a_{1}.a_{2}. & \ldots & a_{1}.a_{n - 1}. & a_{1}. \\
a_{2}.a_{1}. & 2 + a_{2}.^{2}. & \ldots & a_{2}.a_{n - 1}. & a_{2}. \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n - 1}.a_{1}. & a_{n - 1}.a_{2}. & \ldots & (n - 1). + a_{n - 1}^{2}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 1}.^{- 3.} \\
a_{n}.a_{1}. & a_{n}.a_{2}. & \ldots & a_{n}.a_{n - 1}. & a_{n}.^{- 3.}, \\

\end{matrix} \right| + nD_{n - 1}.
\end{aligned}$$

在第一个行列式中，将第 n 列分别乘以 $( - a_{1}),( - a_{2}),\cdots,( - a_{n - 1})$ ，依次加到第 1, 2, $\cdots$ , n-1 列，得三角形行列式，故

$$\begin{aligned}
D_{n} & = a_{n}\left| \begin{matrix}
1 & 0 & \ldots & 0 & a_{1} \\
0 & 2 & \ldots & 0 & a_{2} \\
 \vdots & \vdots & & \vdots & \vdots \\
0 & 0 & \ldots & n - 1 & a_{n - 1} \\
0 & 0 & \ldots & 0 & a_{n}
\end{matrix} \right| + nD_{n - 1} \\
 & = a_{n}^{2}(n - 1)! + nD_{n - 1} \\
 & = \frac{a_{n}^{2}}{n}n! + nD_{n - 1}.
\end{aligned}$$

即

$$D_{n} = \frac{a_{n}^{2}}{n}n! + nD_{n - 1}.$$

反复运用此递推公式得

$$\begin{aligned}
 & D_{n} = \frac{a_{n}^{2}}{n}n! + n\left\lbrack \frac{a_{n - 1}^{2}}{n - 1}(n - 1)! + (n - 1)D_{n - 2} \right\rbrack \\
 & \quad\quad = n!\left\lbrack \frac{a_{n}^{2}}{n} + \frac{a_{n - 1}^{2}}{n - 1} \right\rbrack + n(n - 1)D_{n - 2} = \ldots \\
 & \quad\quad = n!\left\lbrack \frac{a_{n}^{2}}{n} + \frac{a_{n - 1}^{2}}{n - 1} + \ldots + \frac{a_{2}^{2}}{2} \right\rbrack + n!D_{1} = n!\left( 1 + \sum_{i = 1}^{n}\frac{a_{i}^{2}}{i} \right).
\end{aligned}$$

注1 方法1最后得到的行列式是所谓三线行列式，三线行列式还有其他表现形式，但是解题思路都是一样的.

注2 方法2称为线性递推. 下面给出一般解法, 并给出几个例子说明.

第一种方法：求根法.

(1) 已知 $D_{1} = \alpha + \beta,D_{2} = \alpha^{2} + \alpha\beta + \beta^{2},D_{n} = (\alpha + \beta)D_{n - 1} - \alpha\beta D_{n - 2}(n \geq 3)$ , 求 $D_{n}$ .

解 由 $D_{n} = (\alpha + \beta)D_{n - 1} - \alpha\beta D_{n - 2}$ , 有

$$\begin{aligned}
D_{n} - \alpha D_{n - 1} & = \beta(D_{n - 1} - \alpha D_{n - 2}) = \beta^{2}(D_{n - 2} - \alpha D_{n - 3}) = \ldots \\
 & = \beta^{n - 2}(D_{2} - \alpha D_{1}) = \beta^{n},
\end{aligned}$$

则

$$\begin{aligned}
D_{n} & = \alpha D_{n - 1} + \beta^{n} = \alpha(\alpha D_{n - 2} + \beta^{n - 1}) + \beta^{n} = {\dot{\alpha}}^{2}D_{n - 2} + \alpha\beta^{n - 1} + \beta^{n} \\
 & = \alpha^{3}D_{n - 3} + \alpha^{2}\beta^{n - 2} + \alpha\beta^{n - 1} + \beta^{n} = \ldots \\
 & = \alpha^{n} + \alpha^{n - 1}\beta + \alpha^{n - 2}\beta^{2} + \ldots + \alpha\beta^{n - 1} + \beta^{n}.
\end{aligned}$$

该问题实质上就是求下面的行列式.

$$D_{n} = \left| \begin{matrix}
\alpha + \beta & \alpha\beta & & & & \\
1 & \alpha + \beta & \alpha\beta & & & \\
 & 1 & \alpha + \beta & \alpha\beta & & \\
 & & \ddots & \ddots & \ddots & \\
 & & & 1 & \alpha + \beta & \alpha\beta \\
 & & & & 1 & \alpha + \beta
\end{matrix} \right|.$$

按照第1行展开得

$$\begin{aligned}
D_{n} & = (\alpha + \beta)\left| \begin{matrix}
\alpha + \beta & \alpha\beta & & & & \\
1 & \alpha + \beta & \alpha\beta & & & \\
 & & \ddots & \ddots & \ddots & \\
 & & & 1 & \alpha + \beta & \alpha\beta \\
 & & & & 1 & \alpha + \beta
\end{matrix} \right| \\
 - \alpha\beta & \left| \begin{matrix}
1 & \alpha\beta & & & & \\
 & \alpha + \beta & \alpha\beta & & \\
 & \ddots & \ddots & \ddots & \\
 & & 1 & \alpha + \beta & \alpha\beta \\
 & & & 1 & \alpha + \beta
\end{matrix} \right|.
\end{aligned}$$

即 $D_{n} = (\alpha + \beta)D_{n - 1} - \alpha\beta D_{n - 2}$

一般地，如果有一个序列满足 $x_{n} = px_{n - 1} + qx_{n - 2}$ ，可以用递推法求出一般项.令 $\alpha + \beta = p,\alpha\beta = - q$ ，求出 $\alpha$ 与 $\beta$ ；再由 $x_{n} - \alpha x_{n - 1} = \beta(x_{n - 1} - \alpha x_{n - 2})$ ，可求出 $x_{n}$

上述做法称为二阶递推,该方法可以推广到高阶递推.
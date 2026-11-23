# 卡片: zhidao_vol1_ch009_p1
来源书名: 《大学数学竞赛指导》
章节: 线性代数
卷/分册: vol1 | 片段: _p1
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId102.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\left| \begin{matrix}
a & b & c & d \\
 - b & a & - d & c \\
 - c & d & a & - b \\
 - d & - c & b & a
\end{matrix} \right|.
$$
- $$
\begin{aligned}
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
\end{aligned}
$$
- $$
\left| \begin{matrix}
a & b & c & d \\
b & a & d & c \\
c & d & a & b \\
d & c & b & a
\end{matrix} \right|.
$$
- $$
\left| \begin{matrix}
a & b & c & d \\
b & a & d & c \\
c & d & a & b \\
d & c & b & a
\end{matrix} \right|\left| \begin{matrix}
1 & 1 & 1 & 1 \\
1 & 1 & - 1 & - 1 \\
1 & - 1 & 1 & - 1 \\
1 & - 1 & - 1 & 1
\end{matrix} \right|.
$$
- $$
(2)D = \left| \begin{matrix}
a_{1} & a_{2} & a_{3} & \ldots & a_{n - 1} & a_{n} \\
a_{n} & a_{1} & a_{2} & \ldots & a_{n - 2} & a_{n - 1} \\
a_{n - 1} & a_{n} & a_{1} & \ldots & a_{n - 3} & a_{n - 2} \\
 \vdots & \vdots & \vdots & & \vdots & \vdots \\
a_{3} & a_{4} & a_{5} & \ldots & a_{1} & a_{2} \\
a_{2} & a_{3} & a_{4} & \ldots & a_{n} & a_{1}
\end{matrix} \right|
$$
- $$
\Delta = \left| \begin{matrix}
1 & 1 & 1 & \ldots & 1 \\
1 & \varepsilon & \varepsilon^{2} & \ldots & \varepsilon^{n - 1} \\
1 & \varepsilon^{2} & \varepsilon^{4} & \ldots & \varepsilon^{2(n - 1)} \\
 \vdots & \vdots & \vdots & & \vdots \\
1 & \varepsilon^{n - 1} & \varepsilon^{2(n - 1)} & \ldots & \varepsilon^{(n - 1)(n - 1)}
\end{matrix} \right|.
$$
- $$
\begin{aligned}
D\Delta = & \left| \begin{matrix}
f(1) & f(\varepsilon) & f(\varepsilon^{2}) & \ldots & f(\varepsilon^{n - 1}) \\
f(1) & \varepsilon f(\varepsilon) & \varepsilon^{2}f(\varepsilon^{2}) & \ldots & \varepsilon^{n - 1}f(\varepsilon^{n - 1}) \\
f(1) & \varepsilon^{2}f(\varepsilon) & \varepsilon^{4}f(\varepsilon^{2}) & \ldots & \varepsilon^{2(n - 1)}f(\varepsilon^{n - 1}) \\
 \vdots & \vdots & \vdots & & \vdots \\
f(1) & \varepsilon^{n - 1}f(\varepsilon) & \varepsilon^{2(n - 1)}f(\varepsilon^{2}) & \ldots & \varepsilon^{(n - 1)(n - 1)}f(\varepsilon^{n - 1})
\end{matrix} \right| \\
 = & f(1)f(\varepsilon)\ldots f(\varepsilon^{n - 1})\Delta,
\end{aligned}
$$
- $$
D_{n} = \left| \begin{matrix}
\cos(\alpha_{1} - \beta_{1}) & \cos(\alpha_{1} - \beta_{2}) & \ldots & \cos(\alpha_{1} - \beta_{n}) \\
\cos(\alpha_{2} - \beta_{1}) & \cos(\alpha_{2} - \beta_{2}) & \ldots & \cos(\alpha_{2} - \beta_{n}) \\
 \vdots & \vdots & & \vdots \\
\cos(\alpha_{n} - \beta_{1}) & \cos(\alpha_{n} - \beta_{2}) & \ldots & \cos(\alpha_{n} - \beta_{n})
\end{matrix} \right|
$$
- $$
\begin{aligned}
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
\end{aligned}
$$
- $$
D_{n} = \left| \begin{matrix}
1 + a_{1}^{2} & a_{1}a_{2} & \ldots & a_{1}a_{n - 1} & a_{1}a_{n} \\
a_{2}a_{1} & 2 + a_{2}^{2} & \ldots & a_{2}a_{n - 1} & a_{2}a_{n} \\
 \vdots & \vdots & & \vdots & \vdots \\
a_{n - 1}a_{1} & a_{n - 1}a_{2} & \ldots & (n - 1) + a_{n - 1}^{2} & a_{n - 1}a_{n} \\
a_{n}a_{1} & a_{n}a_{2} & \ldots & a_{n - 1}a_{n} & n + a_{n}^{2}
\end{matrix} \right|.
$$
- $$
\begin{aligned}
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
\end{aligned}
$$
- $$
D_{n} = \left| \begin{matrix}
1 & a_{1} & a_{2} & \ldots & a_{n - 1} & a_{n} \\
 - a_{1} & 1 & 0 & \ldots & 0 & 0 \\
 - a_{2} & 0 & 2 & \ldots & 0 & 0 \\
 \vdots & \vdots & \vdots & & \vdots & \vdots \\
 - a_{n - 1} & 0 & 0 & \ldots & n - 1 & 0 \\
 - a_{n} & 0 & 0 & \ldots & 0 & n
\end{matrix} \right|,
$$
- $D_{n} = n!\left( 1 + \sum_{i = 1}^{n}\frac{a_{i}^{2}}{i} \right).$
- $$
\begin{aligned}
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
\end{aligned}
$$
- $$
\begin{aligned}
D_{n} & = a_{n}\left| \begin{matrix}
1 & 0 & \ldots & 0 & a_{1} \\
0 & 2 & \ldots & 0 & a_{2} \\
 \vdots & \vdots & & \vdots & \vdots \\
0 & 0 & \ldots & n - 1 & a_{n - 1} \\
0 & 0 & \ldots & 0 & a_{n}
\end{matrix} \right| + nD_{n - 1} \\
 & = a_{n}^{2}(n - 1)! + nD_{n - 1} \\
 & = \frac{a_{n}^{2}}{n}n! + nD_{n - 1}.
\end{aligned}
$$
- $D_{n} = \frac{a_{n}^{2}}{n}n! + nD_{n - 1}.$
- $$
\begin{aligned}
 & D_{n} = \frac{a_{n}^{2}}{n}n! + n\left\lbrack \frac{a_{n - 1}^{2}}{n - 1}(n - 1)! + (n - 1)D_{n - 2} \right\rbrack \\
 & \quad\quad = n!\left\lbrack \frac{a_{n}^{2}}{n} + \frac{a_{n - 1}^{2}}{n - 1} \right\rbrack + n(n - 1)D_{n - 2} = \ldots \\
 & \quad\quad = n!\left\lbrack \frac{a_{n}^{2}}{n} + \frac{a_{n - 1}^{2}}{n - 1} + \ldots + \frac{a_{2}^{2}}{2} \right\rbrack + n!D_{1} = n!\left( 1 + \sum_{i = 1}^{n}\frac{a_{i}^{2}}{i} \right).
\end{aligned}
$$
- $$
\begin{aligned}
D_{n} - \alpha D_{n - 1} & = \beta(D_{n - 1} - \alpha D_{n - 2}) = \beta^{2}(D_{n - 2} - \alpha D_{n - 3}) = \ldots \\
 & = \beta^{n - 2}(D_{2} - \alpha D_{1}) = \beta^{n},
\end{aligned}
$$
- $$
\begin{aligned}
D_{n} & = \alpha D_{n - 1} + \beta^{n} = \alpha(\alpha D_{n - 2} + \beta^{n - 1}) + \beta^{n} = {\dot{\alpha}}^{2}D_{n - 2} + \alpha\beta^{n - 1} + \beta^{n} \\
 & = \alpha^{3}D_{n - 3} + \alpha^{2}\beta^{n - 2} + \alpha\beta^{n - 1} + \beta^{n} = \ldots \\
 & = \alpha^{n} + \alpha^{n - 1}\beta + \alpha^{n - 2}\beta^{2} + \ldots + \alpha\beta^{n - 1} + \beta^{n}.
\end{aligned}
$$
- $$
D_{n} = \left| \begin{matrix}
\alpha + \beta & \alpha\beta & & & & \\
1 & \alpha + \beta & \alpha\beta & & & \\
 & 1 & \alpha + \beta & \alpha\beta & & \\
 & & \ddots & \ddots & \ddots & \\
 & & & 1 & \alpha + \beta & \alpha\beta \\
 & & & & 1 & \alpha + \beta
\end{matrix} \right|.
$$

## 二级结论与解题套路
- 注 计算行列式,有一种方法是考虑其对应方阵,再乘以一个适当的方阵或者把行列式对应的方阵改写为两个方阵的乘积.下面有3道习题,读者可以按照提示进行计算.
- 解 方法 1 把行列式 $D_{n}$ 增加一行, 增加一列变成一个与 $D_{n}$ 等值的 $n + 1$ 阶行列式
- 方法2 将第 $n$ 列视为两项和，把 $D_{n}$ 拆成两个行列式的和，可得递推公式
- 注1 方法1最后得到的行列式是所谓三线行列式，三线行列式还有其他表现形式，但是解题思路都是一样的.
- 注2 方法2称为线性递推. 下面给出一般解法, 并给出几个例子说明.
- 第一种方法：求根法.
- 上述做法称为二阶递推,该方法可以推广到高阶递推.

## 典型例题一句话思路索引 (书名 | 章节)
- 例10.2 计算 — 方法 1 把行列式 $D_{n}$ 增加一行, 增加一列变成一个与 $D_{n}$ 等值的 $n + 1$ 阶行列式 [《大学数学竞赛指导》 | 线性代数]

---
*字符数: 11533 | 切片: zhidao_vol1_ch009_p1*
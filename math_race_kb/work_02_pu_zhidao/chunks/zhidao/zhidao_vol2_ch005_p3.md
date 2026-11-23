chars=11609 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 概率论与数理统计 | part=3/5
$X_{i} = \left\{ \begin{matrix}
1 & \text{数字 }i\text{ 在原位上} \\
0 & \text{否则}
\end{matrix} \right.\ ,\quad i = 1,2,\cdots,n,$

则有 $X = \sum_{i = 1}^{n}X_{i}$ ，而

$$E(X_{i}^{2}) = E(X_{i}) = P\{ X_{i} = 1\} = \frac{1}{n},$$

$$E(X_{i}X_{j}) = P\{ X_{i}X_{j} = 1\} = P\{ X_{i} = 1,X_{j} = 1\} = \frac{1}{n(n - 1)},$$

最后得

$$\begin{matrix}
E(X) = \sum_{i = 1}^{n}E(X_{i}) = n\frac{1}{n} = 1, \\
D(X) = E\left( \sum_{i = 1}^{n}X_{i} \right)^{2} - \left\lbrack E\left( \sum_{i = 1}^{n}X_{i} \right) \right\rbrack^{2} = \sum_{i = 1}^{n}E(X_{i}^{2}) + \sum_{i \neq j}^{}E(X_{i}X_{j}) - 1 \\
\quad = 1 + n(n - 1)P\{ X_{i}X_{j} = 1\} - 1 = 1 + n(n - 1)\frac{1}{n(n - 1)} - 1 = 1.
\end{matrix}$$

注 这种将非负整数值的随机变量分解为(0-1)随机变量之和的方法，在求数字特征时经常用到.

例 18.14 一袋中装有红、白、黑三个球，每次从袋中任取一球，观察颜色后放回袋中，直到三种颜色的球都出现为止。以 X 表示取球次数，求 X 的分布律和数学期望。

解

$$P\{ X = n\} = 3\sum_{i = 1}^{n - 2}C_{n - 1}^{i}\left( \frac{1}{3} \right)^{n - 1 - i}\left( \frac{1}{3} \right)^{i}\frac{1}{3} = \left( \frac{2}{3} \right)^{n - 1} - 2\left( \frac{1}{3} \right)^{n - 1},n = 3,4,5,\ldots$$

$$E(X) = \sum_{n = 3}^{\infty}n\left\lbrack \left( \frac{2}{3} \right)^{n - 1} - 2\left( \frac{1}{3} \right)^{n - 1} \right\rbrack = \sum_{n = 3}^{\infty}n\left( \frac{2}{3} \right)^{n - 1} - 2\sum_{n = 3}^{\infty}n\left( \frac{1}{3} \right)^{n - 1} = \frac{11}{2}.$$

注 四个球(四种颜色)时，

$$P\{ X = n\} = \left( \frac{3}{4} \right)^{n - 1} - 3\left( \frac{2}{4} \right)^{n - 1} + 3\left( \frac{1}{4} \right)^{n - 1},\quad n = 4,5,6,\ldots.$$

五个球(五种颜色)时，

$$\begin{aligned}
P\{ X = n\} & = \left( \frac{4}{5} \right)^{n - 1} - C_{4}^{1}\left( \frac{3}{5} \right)^{n - 1} + C_{4}^{2}\left( \frac{2}{5} \right)^{n - 1} - C_{4}^{3}\left( \frac{1}{5} \right)^{n - 1} \\
 & = \left( \frac{4}{5} \right)^{n - 1} - 4\left( \frac{3}{5} \right)^{n - 1} + 6\left( \frac{2}{5} \right)^{n - 1} - 4\left( \frac{1}{5} \right)^{n - 1},n = 5,6,7,\ldots.
\end{aligned}$$

$m$ 个球 $(m$ 种颜色)时，

$$\begin{aligned}
P\{ X = n\} & = \left( \frac{m - 1}{m} \right)^{n - 1} - C_{m - 1}^{1}\left( \frac{m - 2}{m} \right)^{n - 1} + C_{m - 1}^{2}\left( \frac{m - 3}{m} \right)^{n - 1} + \ldots \\
 & + ( - 1)^{m}C_{m - 1}^{m - 2}\left( \frac{1}{m} \right)^{n - 1},\quad n = m,m + 1,m + 2,\ldots.
\end{aligned}$$

对一般的 m，直接计算 $E(X)$ 太难，现在用另一种方法来计算。

设 $X_{1}$ 表示第一次出现新颜色的取球次数，则

$$P\{ X_{1} = 1\} = 1.$$

设 $X_{2}$ 表示第一次出现新颜色后到第二次出现新颜色的取球次数，则

$$P\{ X_{2} = k\} = \left( \frac{1}{m} \right)^{k - 1}\frac{m - 1}{m},\quad k = 1,2,\ldots.$$

类似定义 $X_{3},\cdots,X_{m},X_{m}$ 表示第 m-1 次出现新颜色后到第 m 次出现新颜色的取球次数，则有

$$P\{ X_{m} = k\} = \left( \frac{m - 1}{m} \right)^{k - 1}\frac{1}{m},\quad k = 1,2,\ldots.$$

显然 $X = \sum_{i = 1}^{m}X_{i}$ ，从而有

$$\begin{aligned}
E(X) & = E(X_{1}) + E(X_{2}) + \ldots + E(X_{m}) \\
 & = \frac{m}{m} + \frac{m}{m - 1} + \ldots + \frac{m}{1} = m\left( 1 + \frac{1}{2} + \ldots + \frac{1}{m} \right).
\end{aligned}$$

当 $m = 3$ 时， $E(X) = 3\left( 1 + \frac{1}{2} + \frac{1}{3} \right) = \frac{11}{2}$ ；当 $m = 4$ 时， $E(X) = 4\left( 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} \right) = \frac{25}{3}$ ；当 $m = 6$ 时， $E(X) = 6\left( 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \frac{1}{6} \right) =$ $\frac{147}{10}$ . 即掷一个均匀的骰子, 要六个点都出现, 平均需要抛掷 14.7 次.

例 18.15 设随机变量 X, Y 相互独立, $X \sim N(\mu,1)$ , $Y \sim \Gamma(r,\lambda)$ , 其密度函数为

$$f_{Y}(y) = \left\{ \begin{matrix}
\frac{\lambda^{r}}{\Gamma(r)}y^{r - 1}e^{- \lambda y}, & y > 0, \\
0, & y \leq 0,
\end{matrix} \right.\ $$

$r > 2.$ 求 $E\left( \frac{X}{Y} \right),D\left( \frac{X}{Y} \right).$

解 $E\left( \frac{X}{Y} \right) = E(X)E\left( \frac{1}{Y} \right) = \mu E\left( \frac{1}{Y} \right),$

$$\begin{aligned}
E\left( \frac{1}{Y} \right) & = \int_{0}^{\infty}\frac{1}{y}\frac{\lambda^{r}}{\Gamma(r)}y^{r - 1}e^{- \lambda y}dy \\
 & = \frac{\lambda^{r}\Gamma(r - 1)}{\lambda^{r - 1}\Gamma(r)}\int_{0}^{\infty}\frac{\lambda^{r - 1}}{\Gamma(r - 1)}y^{(r - 1) - 1}e^{- \lambda y}dy = \frac{\lambda}{r - 1},
\end{aligned}$$

所以，

$$E\left( \frac{X}{Y} \right) = \frac{\mu\lambda}{r - 1}.$$

$$\begin{aligned}
E\left( \frac{X}{Y} \right)^{2} & = E(X^{2})E\left( \frac{1}{Y^{2}} \right) = (1 + \mu^{2})E\left( \frac{1}{Y^{2}} \right) = (1 + \mu^{2})\int_{0}^{\infty}\frac{1}{y^{2}}\frac{\lambda^{r}}{\Gamma(r)}y^{r - 1}e^{- \lambda y}dy \\
 & = (1 + \mu^{2})\frac{\lambda^{r}\Gamma(r - 2)}{\lambda^{r - 2}\Gamma(r)}\int_{0}^{\infty}\frac{\lambda^{r - 2}}{\Gamma(r - 2)}y^{(r - 2) - 1}e^{- \lambda y}dy = \frac{(1 + \mu^{2})\lambda^{2}}{(r - 1)(r - 2)},
\end{aligned}$$

故

$$D\left( \frac{X}{Y} \right) = E\left( \frac{X}{Y} \right)^{2} - \left\lbrack E\left( \frac{X}{Y} \right) \right\rbrack^{2} = \frac{(1 + \mu^{2})\lambda^{2}}{(r - 1)(r - 2)} - \frac{\mu^{2}\lambda^{2}}{(r - 1)^{2}}.$$

例18.16 设 $X,Y$ 相互独立同服从几何分布

$$P\{ X = k\} = q^{k - 1}p,\quad k = 1,2,\ldots,$$

求 $E\lbrack\max(X,Y)\rbrack$

解

$$\begin{aligned}
P\{\max(X,Y) = n\} & = P\{ X = n,Y \leq n\} + P\{ X < n,Y = n\} \\
 & = P\{ X = n\} P\{ Y \leq n\} + P\{ X < n\} P\{ Y = n\} \\
 & = pq^{n - 1}\left( \sum_{k = 1}^{n}pq^{k - 1} + \sum_{k = 1}^{n - 1}pq^{k - 1} \right) \\
 & = pq^{n - 1}(1 - q^{n} + 1 - q^{n - 1}) \\
 & = 2pq^{n - 1} - pq^{2n - 1} - pq^{2(n - 1)},\quad n = 1,2,\ldots,
\end{aligned}$$

$$\begin{aligned}
E\lbrack\max(X,Y)\rbrack & = \sum_{n = 1}^{\infty}n(2pq^{n - 1} - pq^{2n - 1} - pq^{2(n - 1)}) \\
 & = 2p\sum_{n = 1}^{\infty}nq^{n - 1} - pq\sum_{n = 1}^{\infty}n(q^{2})^{n - 1} - p\sum_{n = 1}^{\infty}n(q^{2})^{n - 1} \\
 & = 2p\frac{1}{(1 - q)^{2}} - pq\frac{1}{(1 - q^{2})^{2}} - p\frac{1}{(1 - q^{2})^{2}} \\
 & = \frac{1}{p} + \frac{q}{p(1 + q)} = \frac{3 - 2p}{p(2 - p)}.
\end{aligned}$$

例 18.17 设 $(X,Y) \sim N(0,0,1,1,r),|r| < 1$ . 求 $E\lbrack\max(X,Y)\rbrack$ .

解 $\max(X,Y) = \frac{X + Y}{2} + \frac{1}{2}|X - Y|,X - Y \sim N(0,2(1 - r))$

$$\begin{aligned}
\frac{1}{2}E|X - Y| & = \frac{1}{2}\frac{1}{\sqrt{2\pi}\sqrt{2(1 - r)}}\int_{- \infty}^{\infty}|x|e^{- \frac{x^{2}}{2 \cdot 2(1 - r)}}dx \\
 & = \frac{1}{\sqrt{2\pi} \cdot \sqrt{2(1 - r)}}\int_{0}^{\infty}xe^{- \frac{x^{2}}{2 \cdot 2(1 - r)}}dx \\
 & = \frac{2(1 - r)}{\sqrt{2\pi}\sqrt{2(1 - r)}}\int_{0}^{\infty}e^{- \frac{x^{2}}{2 \cdot 2(1 - r)}}d\left( \frac{x^{2}}{2 \cdot 2(1 - r)} \right) \\
 & = \sqrt{\frac{2(1 - r)}{2\pi}} = \sqrt{\frac{1 - r}{\pi}},
\end{aligned}$$

所以

$$E\lbrack\max(X,Y)\rbrack = E\left( \frac{X + Y}{2} \right) + \frac{1}{2}E|X - Y| = \sqrt{\frac{1 - r}{\pi}}.$$

例18.18 设二维随机向量 $(X,Y)$ 在抛物线 $y = x^{2} - 2x - 3$ 与 $y = - x^{2} + 2x + 3$ 所围区域内均匀分布.

(1) 求 $(X,Y)$ 的联合密度 $f(x,y)$ ;

(2) 求 X 与 Y 的边缘密度 $f_{X}(x)$ , $f_{Y}(y)$ ;

(3) 求条件密度 $f_{Y|X}(y|x)$ ;

(4) 计算 $cov(X,Y)$ .

解（1）所围区域的面积为

$$S = 2\int_{- 1}^{3}( - x^{2} + 2x + 3)dx = \frac{64}{3},$$

故有

$$f(x,y) = \left\{ \begin{matrix}
\frac{3}{64}, & - 1 < x < 3,x^{2} - 2x - 3 < y < - x^{2} + 2x + 3, \\
0, & \text{其他}.
\end{matrix} \right.\ $$

$$f_{X}(x) = \left\{ \begin{matrix}
\frac{3}{32}( - x^{2} + 2x + 3), & - 1 < x < 3, \\
0, & \text{其他}.
\end{matrix} \right.\ $$

$$f_{Y}(y) = \left\{ \begin{matrix}
\frac{3}{32}\sqrt{4 - |y|}, & - 4 < y < 4 \\
0, & \text{其他}.
\end{matrix} \right.\ $$

(3) 当 -1 \< x \< 3 时

$$f_{Y|X}(y \mid x) = \left\{ \begin{matrix}
\frac{1}{2( - x^{2} + 2x + 3)}, & x^{2} - 2x - 3 < y < - x^{2} + 2x + 3, \\
0, & \text{其他}.
\end{matrix} \right.\ $$

(4) $cov(X,Y) = E(XY) - E(X)E(Y) = 0 - 0 = 0.$

例18.19 设二维随机向量 $\begin{bmatrix}
X_{1} \\
X_{2}
\end{bmatrix} \sim N\left( \begin{bmatrix}
0 \\
0
\end{bmatrix},\begin{bmatrix}
\sigma_{1}^{2} & \rho\sigma_{1}\sigma_{2} \\
\rho\sigma_{1}\sigma_{2} & \sigma_{2}^{2}
\end{bmatrix} \right)$ , 其中 $\sigma_{1}^{2} \neq \sigma_{2}^{2}$ . 令

$$\binom{Y_{1}}{Y_{2}} = \begin{pmatrix}
\cos\alpha & \sin\alpha \\
 - \sin\alpha & \cos\alpha
\end{pmatrix}\binom{X_{1}}{X_{2}},$$

求 $Y_{1}$ 与 $Y_{2}$ 相互独立的充要条件.

解 $Y_{1}$ 与 $Y_{2}$ 相互独立的充要条件是 $cov(Y_{1},Y_{2}) = 0$ ，而

$$cov\left( Y_{1},Y_{2} \right) = - \sigma_{1}^{2}\sin\alpha\cos\alpha - \rho\sigma_{1}\sigma_{2}\sin^{2}\alpha + \rho\sigma_{1}\sigma_{2}\cos^{2}\alpha + \sigma_{2}^{2}\sin\alpha\cos\alpha,$$

由此得

$$\left( \sigma_{1}^{2} - \sigma_{2}^{2} \right)2\sin\alpha\cos\alpha = 2\rho\sigma_{1}\sigma_{2}\left( \cos^{2}\alpha - \sin^{2}\alpha \right).$$

即 $Y_{1}$ 与 $Y_{2}$ 相互独立的充要条件是

$$\tan 2\alpha = \frac{2\rho\sigma_{1}\sigma_{2}}{\sigma_{1}^{2} - \sigma_{2}^{2}}.$$

例 18.20 设随机向量 $(X,Y)$ 服从二维正态分布，且 $X \sim N(1,3^{2})$ ， $Y \sim N(0,4^{2})$ ，X 与 Y 的相关系数 $\rho_{XY} = - \frac{1}{2}$ ，设 $Z = \frac{X}{3} + \frac{Y}{2}$ .

(1) 求 $E(Z)$ 和 $D(Z)$ ;

(2) 求 X 与 Z 的相关系数 $\rho_{xz}$ ;

(3) 问 X 与 Z 是否相互独立？为什么？

解 已知 $(X,Y) \sim N\left( 1,0,3^{2},4^{2}, - \frac{1}{2} \right)$ ，且 $\rho_{XY} = - \frac{1}{2}$ ，故

$$E(X) = 1,\quad E(Y) = 0,\quad D(X) = 9,\quad D(Y) = 16.$$

$$E(Z) = E\left( \frac{1}{3}X + \frac{1}{2}Y \right) = \frac{1}{3}E(X) + \frac{1}{2}E(Y) = \frac{1}{3} \times 1 + \frac{1}{2} \times 0 = \frac{1}{3};$$

$$\begin{aligned}
D(Z) & = D\left( \frac{1}{3}X + \frac{1}{2}Y \right) = D\left( \frac{1}{3}X \right) + D\left( \frac{1}{2}Y \right) + 2cov\left( \frac{1}{3}X,\frac{1}{2}Y \right) \\
 & = \frac{1}{3^{2}} \times D(X) + \frac{1}{2^{2}} \times D(Y) + 2 \times \frac{1}{3} \times \frac{1}{2}cov(X,Y) \\
 & = \frac{1}{9} \times 9 + \frac{1}{4} \times 16 + \frac{1}{3} \times \sqrt{D(X)} \times \sqrt{D(Y)} \times \rho_{XY} \\
 & = 1 + 4 + \frac{1}{3} \times 3 \times 4 \times \left( - \frac{1}{2} \right) = 3.
\end{aligned}$$

$$\begin{aligned}
(2)\text{由}cov(X,Z) & = cov\left( X,\frac{1}{3}X + \frac{1}{2}Y \right) = \frac{1}{3} \times cov(X,X) + \frac{1}{2} \times cov(X,Y) \\
 & = \frac{1}{3} \times D(X) + \frac{1}{2} \times \sqrt{D(X)} \times \sqrt{D(Y)} \times \rho_{XY} \\
 & = \frac{1}{3} \times 9 + \frac{1}{2} \times 3 \times 4 \times \left( - \frac{1}{2} \right) = 0,
\end{aligned}$$

则

$$\rho_{XZ} = \frac{cov(X,Z)}{\sqrt{D(X)} \cdot \sqrt{D(Z)}} = 0.$$

(3) 由 $\begin{bmatrix}
    X \\
    Z
    \end{bmatrix} = \begin{bmatrix}
    1 & 0 \\
    1/3 & 1/2
    \end{bmatrix}\begin{bmatrix}
    X \\
    Y
    \end{bmatrix}$ , 且 $\begin{bmatrix}
    X \\
    Y
    \end{bmatrix}$ 服从二维正态分布, 则 $\begin{bmatrix}
    X \\
    Z
    \end{bmatrix}$ 也服从二维正态分布. 再由 $\rho_{xz} = 0$ , 知 $X$ 与 $Z$ 相互独立.

## 数理统计

第19讲

例 19.1 设 $X_{1},X_{2}$ 是来自 $N(0,\sigma^{2})$ 的样本.

(1) 求 $\frac{(X_{1} - X_{2})^{2}}{(X_{1} + X_{2})^{2}}$ 的分布；

(2) 求常数 k, 使

$$P\left\{ \frac{(X_{1} + X_{2})^{2}}{(X_{1} + X_{2})^{2} + (X_{1} - X_{2})^{2}} > k \right\} = 0.10.$$

解 (1) 因

$$X_{1} \pm X_{2} \sim N(0,2\sigma^{2}),\quad\frac{X_{1} \pm X_{2}}{\sqrt{2}\sigma} \sim N(0,1),$$

且由

$$cov(X_{1} - X_{2},X_{1} + X_{2}) = 0$$

知 $X_{1} - X_{2}$ 与 $X_{1} + X_{2}$ 独立，再由 $F$ 分布的定义可得

$$\frac{(X_{1} - X_{2})^{2}}{(X_{1} + X_{2})^{2}} \sim F(1,1).$$

$$\begin{aligned}
 & P\left\{ \frac{(X_{1} + X_{2})^{2}}{(X_{1} + X_{2})^{2} + (X_{1} - X_{2})^{2}} > k \right\} \\
 & = P\left\{ \frac{1}{1 + \frac{(X_{1} - X_{2})^{2}}{(X_{1} + X_{2})^{2}}} > k \right\} \\
 & = P\left\{ \frac{(X_{1} - X_{2})^{2}}{(X_{1} + X_{2})^{2}} < \frac{1 - k}{k} \right\} = 0.10
\end{aligned}$$

由(1)的结论可得

$$\frac{1 - k}{k} = F_{0.10}(1,1) = \frac{1}{F_{0.90}(1,1)} = \frac{1}{39.9},$$

$$k = \frac{39.9}{40.9} = 0.97555.$$

例 19.2 设总体 X 服从指数分布, 其密度为

$$f(x;\lambda) = \left\{ \begin{matrix}
\lambda e^{- \lambda x}, & x > 0, \\
0, & x \leq 0,
\end{matrix} \right.\ $$

$X_{1},X_{2},\cdots,X_{m},X_{m + 1},X_{m + 2},\cdots,X_{m + n}$ 为其样本.求 $\frac{n}{m}\frac{X_{1} + X_{2} + \cdots + X_{m}}{X_{m + 1} + X_{m + 2} + \cdots + X_{m + n}}$ 的分布.

解 令 $Y = 2\lambda X$ ，则 $Y$ 的密度为

$$f_{Y}(y) = \left\{ \begin{matrix}
\frac{1}{2}e^{- \frac{y}{2}}, & y > 0, \\
0, & \dot{y} \leq 0,
\end{matrix} \right.\ $$

这是 $\chi^{2}(2)$ 的密度，由样本的独立性和 $\chi^{2}$ 分布的可加性得
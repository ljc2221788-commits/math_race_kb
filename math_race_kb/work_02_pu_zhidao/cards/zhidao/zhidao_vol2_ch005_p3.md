# 卡片: zhidao_vol2_ch005_p3
来源书名: 《大学数学竞赛指导》
章节: 概率论与数理统计
卷/分册: vol2 | 片段: _p3
映射模块: 概率统计(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $E(X_{i}^{2}) = E(X_{i}) = P\{ X_{i} = 1\} = \frac{1}{n},$
- $E(X_{i}X_{j}) = P\{ X_{i}X_{j} = 1\} = P\{ X_{i} = 1,X_{j} = 1\} = \frac{1}{n(n - 1)},$
- $$
\begin{matrix}
E(X) = \sum_{i = 1}^{n}E(X_{i}) = n\frac{1}{n} = 1, \\
D(X) = E\left( \sum_{i = 1}^{n}X_{i} \right)^{2} - \left\lbrack E\left( \sum_{i = 1}^{n}X_{i} \right) \right\rbrack^{2} = \sum_{i = 1}^{n}E(X_{i}^{2}) + \sum_{i \neq j}^{}E(X_{i}X_{j}) - 1 \\
\quad = 1 + n(n - 1)P\{ X_{i}X_{j} = 1\} - 1 = 1 + n(n - 1)\frac{1}{n(n - 1)} - 1 = 1.
\end{matrix}
$$
- $P\{ X = n\} = 3\sum_{i = 1}^{n - 2}C_{n - 1}^{i}\left( \frac{1}{3} \right)^{n - 1 - i}\left( \frac{1}{3} \right)^{i}\frac{1}{3} = \left( \frac{2}{3} \right)^{n - 1} - 2\left( \frac{1}{3} \right)^{n - 1},n = 3,4,5,\ldots$
- $E(X) = \sum_{n = 3}^{\infty}n\left\lbrack \left( \frac{2}{3} \right)^{n - 1} - 2\left( \frac{1}{3} \right)^{n - 1} \right\rbrack = \sum_{n = 3}^{\infty}n\left( \frac{2}{3} \right)^{n - 1} - 2\sum_{n = 3}^{\infty}n\left( \frac{1}{3} \right)^{n - 1} = \frac{11}{2}.$
- $P\{ X = n\} = \left( \frac{3}{4} \right)^{n - 1} - 3\left( \frac{2}{4} \right)^{n - 1} + 3\left( \frac{1}{4} \right)^{n - 1},\quad n = 4,5,6,\ldots.$
- $$
\begin{aligned}
P\{ X = n\} & = \left( \frac{4}{5} \right)^{n - 1} - C_{4}^{1}\left( \frac{3}{5} \right)^{n - 1} + C_{4}^{2}\left( \frac{2}{5} \right)^{n - 1} - C_{4}^{3}\left( \frac{1}{5} \right)^{n - 1} \\
 & = \left( \frac{4}{5} \right)^{n - 1} - 4\left( \frac{3}{5} \right)^{n - 1} + 6\left( \frac{2}{5} \right)^{n - 1} - 4\left( \frac{1}{5} \right)^{n - 1},n = 5,6,7,\ldots.
\end{aligned}
$$
- $$
\begin{aligned}
P\{ X = n\} & = \left( \frac{m - 1}{m} \right)^{n - 1} - C_{m - 1}^{1}\left( \frac{m - 2}{m} \right)^{n - 1} + C_{m - 1}^{2}\left( \frac{m - 3}{m} \right)^{n - 1} + \ldots \\
 & + ( - 1)^{m}C_{m - 1}^{m - 2}\left( \frac{1}{m} \right)^{n - 1},\quad n = m,m + 1,m + 2,\ldots.
\end{aligned}
$$
- $P\{ X_{1} = 1\} = 1.$
- $P\{ X_{2} = k\} = \left( \frac{1}{m} \right)^{k - 1}\frac{m - 1}{m},\quad k = 1,2,\ldots.$
- $P\{ X_{m} = k\} = \left( \frac{m - 1}{m} \right)^{k - 1}\frac{1}{m},\quad k = 1,2,\ldots.$
- $$
\begin{aligned}
E(X) & = E(X_{1}) + E(X_{2}) + \ldots + E(X_{m}) \\
 & = \frac{m}{m} + \frac{m}{m - 1} + \ldots + \frac{m}{1} = m\left( 1 + \frac{1}{2} + \ldots + \frac{1}{m} \right).
\end{aligned}
$$
- $$
f_{Y}(y) = \left\{ \begin{matrix}
\frac{\lambda^{r}}{\Gamma(r)}y^{r - 1}e^{- \lambda y}, & y > 0, \\
0, & y \leq 0,
\end{matrix} \right.\
$$
- $$
\begin{aligned}
E\left( \frac{1}{Y} \right) & = \int_{0}^{\infty}\frac{1}{y}\frac{\lambda^{r}}{\Gamma(r)}y^{r - 1}e^{- \lambda y}dy \\
 & = \frac{\lambda^{r}\Gamma(r - 1)}{\lambda^{r - 1}\Gamma(r)}\int_{0}^{\infty}\frac{\lambda^{r - 1}}{\Gamma(r - 1)}y^{(r - 1) - 1}e^{- \lambda y}dy = \frac{\lambda}{r - 1},
\end{aligned}
$$
- $E\left( \frac{X}{Y} \right) = \frac{\mu\lambda}{r - 1}.$
- $$
\begin{aligned}
E\left( \frac{X}{Y} \right)^{2} & = E(X^{2})E\left( \frac{1}{Y^{2}} \right) = (1 + \mu^{2})E\left( \frac{1}{Y^{2}} \right) = (1 + \mu^{2})\int_{0}^{\infty}\frac{1}{y^{2}}\frac{\lambda^{r}}{\Gamma(r)}y^{r - 1}e^{- \lambda y}dy \\
 & = (1 + \mu^{2})\frac{\lambda^{r}\Gamma(r - 2)}{\lambda^{r - 2}\Gamma(r)}\int_{0}^{\infty}\frac{\lambda^{r - 2}}{\Gamma(r - 2)}y^{(r - 2) - 1}e^{- \lambda y}dy = \frac{(1 + \mu^{2})\lambda^{2}}{(r - 1)(r - 2)},
\end{aligned}
$$
- $D\left( \frac{X}{Y} \right) = E\left( \frac{X}{Y} \right)^{2} - \left\lbrack E\left( \frac{X}{Y} \right) \right\rbrack^{2} = \frac{(1 + \mu^{2})\lambda^{2}}{(r - 1)(r - 2)} - \frac{\mu^{2}\lambda^{2}}{(r - 1)^{2}}.$
- $P\{ X = k\} = q^{k - 1}p,\quad k = 1,2,\ldots,$
- $$
\begin{aligned}
P\{\max(X,Y) = n\} & = P\{ X = n,Y \leq n\} + P\{ X < n,Y = n\} \\
 & = P\{ X = n\} P\{ Y \leq n\} + P\{ X < n\} P\{ Y = n\} \\
 & = pq^{n - 1}\left( \sum_{k = 1}^{n}pq^{k - 1} + \sum_{k = 1}^{n - 1}pq^{k - 1} \right) \\
 & = pq^{n - 1}(1 - q^{n} + 1 - q^{n - 1}) \\
 & = 2pq^{n - 1} - pq^{2n - 1} - pq^{2(n - 1)},\quad n = 1,2,\ldots,
\end{aligned}
$$
- $$
\begin{aligned}
E\lbrack\max(X,Y)\rbrack & = \sum_{n = 1}^{\infty}n(2pq^{n - 1} - pq^{2n - 1} - pq^{2(n - 1)}) \\
 & = 2p\sum_{n = 1}^{\infty}nq^{n - 1} - pq\sum_{n = 1}^{\infty}n(q^{2})^{n - 1} - p\sum_{n = 1}^{\infty}n(q^{2})^{n - 1} \\
 & = 2p\frac{1}{(1 - q)^{2}} - pq\frac{1}{(1 - q^{2})^{2}} - p\frac{1}{(1 - q^{2})^{2}} \\
 & = \frac{1}{p} + \frac{q}{p(1 + q)} = \frac{3 - 2p}{p(2 - p)}.
\end{aligned}
$$

## 二级结论与解题套路
- 注 这种将非负整数值的随机变量分解为(0-1)随机变量之和的方法，在求数字特征时经常用到.
- 注 四个球(四种颜色)时，
- 对一般的 m，直接计算 $E(X)$ 太难，现在用另一种方法来计算。
- 由(1)的结论可得

## 典型例题一句话思路索引 (书名 | 章节)
- 例 18.14 一袋中装有红、白、黑三个球，每次从袋中任取一球，观察颜色后放回袋中，直到三种颜色的球都出现为止 — $$P\{ X = n\} = 3\sum_{i = 1}^{n - 2}C_{n - 1}^{i}\left( \frac{1}{3} \right)^{n - 1 - i}\left( \frac{1}{3} \right)^{i}\frac{1}{3} = \left( \frac{2}{3} [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 18.15 设随机变量 X, Y 相互独立, $X \sim N(\mu,1)$ , $Y \sim \Gamma(r,\lambda)$ , 其密度函数为 — $E\left( \frac{X}{Y} \right) = E(X)E\left( \frac{1}{Y} \right) = \mu E\left( \frac{1}{Y} \right),$ [《大学数学竞赛指导》 | 概率论与数理统计]
- 例18.16 设 $X,Y$ 相互独立同服从几何分布 — $$\begin{aligned} [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 18.17 设 $(X,Y) \sim N(0,0,1,1,r),|r| < 1$ — $\max(X,Y) = \frac{X + Y}{2} + \frac{1}{2}|X - Y|,X - Y \sim N(0,2(1 - r))$ [《大学数学竞赛指导》 | 概率论与数理统计]
- 例18.18 设二维随机向量 $(X,Y)$ 在抛物线 $y = x^{2} - 2x - 3$ 与 $y = - x^{2} + 2x + 3$ 所围区域内均匀分布 — （1）所围区域的面积为 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例18.19 设二维随机向量 $\begin{bmatrix} — $Y_{1}$ 与 $Y_{2}$ 相互独立的充要条件是 $cov(Y_{1},Y_{2}) = 0$ ，而 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 18.20 设随机向量 $(X,Y)$ 服从二维正态分布，且 $X \sim N(1,3^{2})$ ， $Y \sim N(0,4^{2})$ ，X 与 Y 的相关系数 $\rho_{XY} = - \frac{1}{2}$ ，设 $Z = \frac{X}{3} + \frac{Y}{2}$ — 已知 $(X,Y) \sim N\left( 1,0,3^{2},4^{2}, - \frac{1}{2} \right)$ ，且 $\rho_{XY} = - \frac{1}{2}$ ，故 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 19.1 设 $X_{1},X_{2}$ 是来自 $N(0,\sigma^{2})$ 的样本 — (1) 因 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 19.2 设总体 X 服从指数分布, 其密度为 — 令 $Y = 2\lambda X$ ，则 $Y$ 的密度为 [《大学数学竞赛指导》 | 概率论与数理统计]

---
*字符数: 11677 | 切片: zhidao_vol2_ch005_p3*
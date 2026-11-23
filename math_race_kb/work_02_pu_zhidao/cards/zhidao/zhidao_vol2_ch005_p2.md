# 卡片: zhidao_vol2_ch005_p2
来源书名: 《大学数学竞赛指导》
章节: 概率论与数理统计
卷/分册: vol2 | 片段: _p2
映射模块: 概率统计(超出M1-M8)

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId39.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $P(H \mid x) = \frac{x}{2},$
- $P(H) = \int_{- \infty}^{\infty}P(H \mid x)f(x)dx = \int_{0}^{1}\frac{x}{2}dx = \frac{1}{4}.$
- $P\{ X = 3\} = C_{2}^{1}P(BBB) = 2 \times \frac{3}{10} \times \frac{2}{9} \times \frac{1}{8} = \frac{1}{60} = \frac{7}{420},$
- $$
\begin{aligned}
P\{ X = 4\} & = P(AAAA) + C_{2}^{1}\lbrack C_{3}^{1}P(BBAB) + C_{3}^{1}P(BBCB)\rbrack \\
 & = \frac{4}{10} \times \frac{3}{9} \times \frac{2}{8} \times \frac{1}{7} + 2\left\lbrack 3 \times \frac{1}{120} \times \frac{4}{7} + 3 \times \frac{1}{120} \times \frac{3}{7} \right\rbrack \\
 & = \frac{1}{210} + \frac{42}{120 \times 7} = \frac{23}{420},
\end{aligned}
$$
- $$
\begin{aligned}
P\{ X = 5\} & = C_{2}^{1}C_{4}^{1}P(AAABA) + C_{2}^{1}\lbrack C_{4}^{2}P(BBAAB) \\
 & \quad + C_{4}^{2}P(BBCCB) + C_{3}^{1}C_{4}^{1}P(BBACB)\rbrack \\
 & = 2 \times 4 \times \frac{1}{210} \times \frac{3}{6} + 2\left\lbrack \frac{4 \times 3}{2} \times \frac{1}{120} \times \frac{4}{7} \times \frac{3}{6} + \frac{4 \times 3}{2} \right.\  \\
 & \quad \times \frac{1}{120} \times \frac{3}{7} \times \frac{2}{6} + 4 \times 3 \times \frac{1}{120} \times \frac{4}{7} \times \frac{3}{6}\rbrack \\
 & = \frac{4}{210} + 2 \times \frac{12 + 6 + 24}{120 \times 7} = \frac{16 + 2 \times 42}{120 \times 7} = \frac{50}{420},
\end{aligned}
$$
- $$
\begin{aligned}
P\{ X = 6\} & = C_{2}^{1}C_{5}^{2}P(AAABBA) + C_{5}^{1}C_{4}^{1}P(AAABCA) \\
 & + C_{2}^{1}\lbrack C_{5}^{3}P(BBAAAB) + C_{3}^{1}C_{5}^{2}P(BBAACB) \\
 & + C_{4}^{2}C_{5}^{1}P(BBACCB)\rbrack \\
 & = \frac{10}{210} + 2 \times \frac{8 + 36 + 24}{120 \times 7} = \frac{40 + 2 \times 68}{120 \times 7} = \frac{88}{420},
\end{aligned}
$$
- $$
\begin{aligned}
P\{ X = 7\} & = C_{2}^{1}C_{6}^{2}C_{4}^{1}P(AAABBCA) + C_{2}^{1}\lbrack C_{3}^{1}C_{6}^{3}P(BBAAACB) \\
 & \quad + C_{4}^{2}C_{6}^{2}P(BBAACCB)\rbrack \\
 & = \frac{18}{210} + 2 \times \frac{36 + 54}{120 \times 7} = \frac{18 \times 4 + 2 \times 90}{120 \times 7} = \frac{126}{420},
\end{aligned}
$$
- $$
\begin{aligned}
P\{ X = 8\} & = C_{7}^{2}C_{5}^{2}P(AAABBCCA) + C_{2}^{1}C_{4}^{2}C_{7}^{3}P(BBAAACCB) \\
 & = \frac{21}{210} + 2 \times \frac{84}{120 \times 7} = \frac{126}{420},
\end{aligned}
$$
- $E(X) = 3 \times \frac{7}{420} + 4 \times \frac{23}{420} + 5 \times \frac{50}{420} + 6 \times \frac{88}{420} + 7 \times \frac{126}{420} + 8 \times \frac{126}{420} \approx 6.62.$
- $f_{U}(u) = \int_{- \infty}^{\infty}f_{X}(u + y)f_{Y}(y)dy = \int_{0}^{1}f_{X}(u + y)dy,$
- $f_{U}(u) = 0;$
- $f_{U}(u) = \int_{0}^{1}f_{X}(u + y)dy = \int_{- u}^{1}1dy = 1 + u;$
- $f_{U}(u) = \int_{0}^{1}f_{X}(u + y)dy = \int_{0}^{1 - u}1dy = 1 - u;$
- $$
f_{U}(u) = \left\{ \begin{matrix}
1 + u, & - 1 < u \leq 0, \\
1 - u, & 0 < u < 1, \\
0, & \text{其他},
\end{matrix} \right.\
$$
- $$
f_{z}(z) = f_{U}(z) + f_{U}( - z) = \left\{ \begin{matrix}
2(1 - z), & 0 < z < 1, \\
0, & \text{其他}.
\end{matrix} \right.\
$$
- $P\left( - \frac{1}{2} < X - Y < \frac{1}{2} \right) = P\left( Z < \frac{1}{2} \right) = \int_{0}^{\frac{1}{2}}2(1 - z)dz = \frac{3}{4}.$
- $$
f_{i}(x) = \left\{ \begin{matrix}
\lambda_{i}e^{- \lambda_{i}x}, & x > 0, \\
0, & x \leq 0,
\end{matrix} \right.\
$$
- $$
f_{Y}(y) = \left\{ \begin{matrix}
(\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})e^{- (\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})y}, & y > 0, \\
0, & y \leq 0.
\end{matrix} \right.\
$$
- $$
\begin{aligned}
 & P\{ X_{1} \leq \min(X_{2},X_{3},\ldots,X_{n})\} \\
 & = \iint_{x \leq y}^{}f(x,y)dxdy \\
 & = \int_{0}^{\infty}\lambda_{1}e^{- \lambda_{1}x}dx\int_{x}^{\infty}(\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})e^{- (\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})y}dy \\
 & = \int_{0}^{\infty}\lambda_{1}e^{- \lambda_{1}x}e^{- (\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})x}dx = \frac{\lambda_{1}}{\lambda_{1} + \lambda_{2} + \cdots + \lambda_{n}}.
\end{aligned}
$$
- $$
\begin{aligned}
 & P\{\min(X_{2},X_{3},\ldots,X_{n}) \geq X_{1}\} \\
 & = \int_{- \infty}^{\infty}P\{\min(X_{2},X_{3},\ldots,X_{n}) \geq x \mid X_{1} = x\} f_{1}(x)dx \\
 & = \int_{0}^{\infty}P\{\min(X_{2},X_{3},\ldots,X_{n}) \geq x\}\lambda_{1}e^{- \lambda_{1}x}dx \\
 & = \int_{0}^{\infty}P\{ X_{2} \geq x\}\ldots P\{ X_{n} \geq x\}\lambda_{1}e^{- \lambda_{1}x}dx \\
 & = \lambda_{1}\int_{0}^{\infty}e^{- \lambda_{2}x}\ldots e^{- \lambda_{n}x}e^{- \lambda_{1}x}dx = \frac{\lambda_{1}}{\lambda_{1} + \lambda_{2} + \cdots + \lambda_{n}}.
\end{aligned}
$$

## 二级结论与解题套路
- 解 方法 1 $P\{ X_{1} = \min(X_{1},X_{2},\cdots,X_{n})\} = P\{ X_{1} \leq \min(X_{2},X_{3},\cdots,X_{n})\}$ ，记 $Y = \min(X_{2},X_{3},\cdots,X_{n})$ ，则有
- 方法 2 利用连续型的全概率公式.
- 注 这里 $X$ 和 $Y$ 都服从一维正态分布, 但 $(X,Y)$ 不服从二维正态分布. 因此, 边缘分布是正态, 但联合分布却不一定是正态.
- 注 可以利用这个例子的结论来产生标准正态 $N(0,1)$ 的随机数.

## 典型例题一句话思路索引 (书名 | 章节)
- 例18.6 设一袋中装有10个球，其中4个红球、3个白球、3个黑球，这些球除颜色不同外，其他完全一样 — $X$ 的所有可能取值为：3,4,5,6,7,8. 用 $A$ 表示红球， $B$ 表示白球， $C$ 表示黑球，则有 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例18.7 设随机变量 $X$ 与 $Y$ 相互独立，都服从均匀分布 $U(0,1)$ — $U = X - Y$ 的密度为 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 18.8 设随机变量 $X_{1},X_{2},\cdots,X_{n}$ 相互独立，且 $X_{i}$ 服从参数为 $\lambda_{i}$ 的指数分布，其密度为 — 方法 1 $P\{ X_{1} = \min(X_{1},X_{2},\cdots,X_{n})\} = P\{ X_{1} \leq \min(X_{2},X_{3},\cdots,X_{n})\}$ ，记 $Y = \min(X_{2},X_{3},\cdots,X_{n})$ ，则有 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 18.9 设二维随机向量 $(X,Y)$ 在边长为1的正方形区域内服从均匀分布,该正方形的中心在坐标原点,对角线在坐标轴上 — 题设正方形如图 18.3 所示. [《大学数学竞赛指导》 | 概率论与数理统计]
- 例18.10 设随机向量 $(X,Y)$ 的概率密度为 — (1) [《大学数学竞赛指导》 | 概率论与数理统计]
- 例18.11 设 $U$ 与 $V$ 相互独立同服从均匀分布 $U(0,1)$ ，令 — 为了求 $(X,Y)$ 的概率密度，使用公式 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例18.12 设随机变量 $X,Y$ 相互独立，且 — $Z = X + Y$ 的分布函数为 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 18.13 将数字 $1,2,\cdots,n$ 随机地排列成新次序，以 X 表示经重排后还在原位置上的数字的个数 — （1）记 [《大学数学竞赛指导》 | 概率论与数理统计]

---
*字符数: 11764 | 切片: zhidao_vol2_ch005_p2*
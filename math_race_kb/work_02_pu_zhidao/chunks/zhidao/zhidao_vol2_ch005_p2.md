chars=11696 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 概率论与数理统计 | part=2/5
解 记 $H = \{ \bigtriangleup ABC$ 为锐角三角形}. 取 $A$ 点固定, 设劣弧 $AB$ 的长为 $X$ , 圆周长为 2 , 则 $X \sim U(0,1)$ . 过 $A$ 点作一条直径 $AD$ . 在 $X = x$ 的条件下, 即 $B$ 点已取定的条件下, 过 $B$ 点作一条直径 $BE$ . 要 $\bigtriangleup ABC$ 为锐角三角形, $C$ 点必须在劣弧 $\widehat{DE}$ 上 (如图 18.2 所示), 所以在 $X = x$ 之下的条件概率为

图18.2

$$P(H \mid x) = \frac{x}{2},$$

由连续型的全概率公式得

$$P(H) = \int_{- \infty}^{\infty}P(H \mid x)f(x)dx = \int_{0}^{1}\frac{x}{2}dx = \frac{1}{4}.$$

例18.6 设一袋中装有10个球，其中4个红球、3个白球、3个黑球，这些球除颜色不同外，其他完全一样。现从袋中无放回摸球，每次摸一个，直到某种颜色的球都出现为止。以 $X$ 表示摸球次数，求 $X$ 的分布律和平均摸球次数。

解 $X$ 的所有可能取值为：3,4,5,6,7,8. 用 $A$ 表示红球， $B$ 表示白球， $C$ 表示黑球，则有

$$P\{ X = 3\} = C_{2}^{1}P(BBB) = 2 \times \frac{3}{10} \times \frac{2}{9} \times \frac{1}{8} = \frac{1}{60} = \frac{7}{420},$$

$$\begin{aligned}
P\{ X = 4\} & = P(AAAA) + C_{2}^{1}\lbrack C_{3}^{1}P(BBAB) + C_{3}^{1}P(BBCB)\rbrack \\
 & = \frac{4}{10} \times \frac{3}{9} \times \frac{2}{8} \times \frac{1}{7} + 2\left\lbrack 3 \times \frac{1}{120} \times \frac{4}{7} + 3 \times \frac{1}{120} \times \frac{3}{7} \right\rbrack \\
 & = \frac{1}{210} + \frac{42}{120 \times 7} = \frac{23}{420},
\end{aligned}$$

$$\begin{aligned}
P\{ X = 5\} & = C_{2}^{1}C_{4}^{1}P(AAABA) + C_{2}^{1}\lbrack C_{4}^{2}P(BBAAB) \\
 & \quad + C_{4}^{2}P(BBCCB) + C_{3}^{1}C_{4}^{1}P(BBACB)\rbrack \\
 & = 2 \times 4 \times \frac{1}{210} \times \frac{3}{6} + 2\left\lbrack \frac{4 \times 3}{2} \times \frac{1}{120} \times \frac{4}{7} \times \frac{3}{6} + \frac{4 \times 3}{2} \right.\  \\
 & \quad \times \frac{1}{120} \times \frac{3}{7} \times \frac{2}{6} + 4 \times 3 \times \frac{1}{120} \times \frac{4}{7} \times \frac{3}{6}\rbrack \\
 & = \frac{4}{210} + 2 \times \frac{12 + 6 + 24}{120 \times 7} = \frac{16 + 2 \times 42}{120 \times 7} = \frac{50}{420},
\end{aligned}$$

$$\begin{aligned}
P\{ X = 6\} & = C_{2}^{1}C_{5}^{2}P(AAABBA) + C_{5}^{1}C_{4}^{1}P(AAABCA) \\
 & + C_{2}^{1}\lbrack C_{5}^{3}P(BBAAAB) + C_{3}^{1}C_{5}^{2}P(BBAACB) \\
 & + C_{4}^{2}C_{5}^{1}P(BBACCB)\rbrack \\
 & = \frac{10}{210} + 2 \times \frac{8 + 36 + 24}{120 \times 7} = \frac{40 + 2 \times 68}{120 \times 7} = \frac{88}{420},
\end{aligned}$$

$$\begin{aligned}
P\{ X = 7\} & = C_{2}^{1}C_{6}^{2}C_{4}^{1}P(AAABBCA) + C_{2}^{1}\lbrack C_{3}^{1}C_{6}^{3}P(BBAAACB) \\
 & \quad + C_{4}^{2}C_{6}^{2}P(BBAACCB)\rbrack \\
 & = \frac{18}{210} + 2 \times \frac{36 + 54}{120 \times 7} = \frac{18 \times 4 + 2 \times 90}{120 \times 7} = \frac{126}{420},
\end{aligned}$$

$$\begin{aligned}
P\{ X = 8\} & = C_{7}^{2}C_{5}^{2}P(AAABBCCA) + C_{2}^{1}C_{4}^{2}C_{7}^{3}P(BBAAACCB) \\
 & = \frac{21}{210} + 2 \times \frac{84}{120 \times 7} = \frac{126}{420},
\end{aligned}$$

故分布律为

--------- ---------------- ----------------- ----------------- ----------------- ------------------ ------------------
  X         3                4                 5                 6                 7                  8

p_k       \\frac{7}{420}   \\frac{23}{420}   \\frac{50}{420}   \\frac{88}{420}   \\frac{126}{420}   \\frac{126}{420}
  --------- ---------------- ----------------- ----------------- ----------------- ------------------ ------------------

平均摸球次数为

$$E(X) = 3 \times \frac{7}{420} + 4 \times \frac{23}{420} + 5 \times \frac{50}{420} + 6 \times \frac{88}{420} + 7 \times \frac{126}{420} + 8 \times \frac{126}{420} \approx 6.62.$$

例18.7 设随机变量 $X$ 与 $Y$ 相互独立，都服从均匀分布 $U(0,1)$ . 求 $Z = |X - Y|$ 的概率密度及 $P\left( - \frac{1}{2} < X - Y < \frac{1}{2} \right)$ .

解 $U = X - Y$ 的密度为

$$f_{U}(u) = \int_{- \infty}^{\infty}f_{X}(u + y)f_{Y}(y)dy = \int_{0}^{1}f_{X}(u + y)dy,$$

当 $u \leq - 1$ 和 $u \geq 1$ 时，

$$f_{U}(u) = 0;$$

当 $- 1 < u \leq 0$ 时，

$$f_{U}(u) = \int_{0}^{1}f_{X}(u + y)dy = \int_{- u}^{1}1dy = 1 + u;$$

当 $0 < u < 1$ 时，

$$f_{U}(u) = \int_{0}^{1}f_{X}(u + y)dy = \int_{0}^{1 - u}1dy = 1 - u;$$

即

$$f_{U}(u) = \left\{ \begin{matrix}
1 + u, & - 1 < u \leq 0, \\
1 - u, & 0 < u < 1, \\
0, & \text{其他},
\end{matrix} \right.\ $$

所以， $Z = |X - Y| = |U|$ 的密度为

$$f_{z}(z) = f_{U}(z) + f_{U}( - z) = \left\{ \begin{matrix}
2(1 - z), & 0 < z < 1, \\
0, & \text{其他}.
\end{matrix} \right.\ $$

而

$$P\left( - \frac{1}{2} < X - Y < \frac{1}{2} \right) = P\left( Z < \frac{1}{2} \right) = \int_{0}^{\frac{1}{2}}2(1 - z)dz = \frac{3}{4}.$$

例 18.8 设随机变量 $X_{1},X_{2},\cdots,X_{n}$ 相互独立，且 $X_{i}$ 服从参数为 $\lambda_{i}$ 的指数分布，其密度为

$$f_{i}(x) = \left\{ \begin{matrix}
\lambda_{i}e^{- \lambda_{i}x}, & x > 0, \\
0, & x \leq 0,
\end{matrix} \right.\ $$

$i = 1,2,\cdots,n$ , 求 $P\{ X_{1} = \min(X_{1},X_{2},\cdots,X_{n})\}$ .

解 方法 1 $P\{ X_{1} = \min(X_{1},X_{2},\cdots,X_{n})\} = P\{ X_{1} \leq \min(X_{2},X_{3},\cdots,X_{n})\}$ ，记 $Y = \min(X_{2},X_{3},\cdots,X_{n})$ ，则有

$$f_{Y}(y) = \left\{ \begin{matrix}
(\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})e^{- (\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})y}, & y > 0, \\
0, & y \leq 0.
\end{matrix} \right.\ $$

$(X_{1},Y)$ 的密度为 $f(x,y) = f_{1}(x)f_{Y}(y)$ .

$$\begin{aligned}
 & P\{ X_{1} \leq \min(X_{2},X_{3},\ldots,X_{n})\} \\
 & = \iint_{x \leq y}^{}f(x,y)dxdy \\
 & = \int_{0}^{\infty}\lambda_{1}e^{- \lambda_{1}x}dx\int_{x}^{\infty}(\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})e^{- (\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})y}dy \\
 & = \int_{0}^{\infty}\lambda_{1}e^{- \lambda_{1}x}e^{- (\lambda_{2} + \lambda_{3} + \ldots + \lambda_{n})x}dx = \frac{\lambda_{1}}{\lambda_{1} + \lambda_{2} + \cdots + \lambda_{n}}.
\end{aligned}$$

方法 2 利用连续型的全概率公式.

$$\begin{aligned}
 & P\{\min(X_{2},X_{3},\ldots,X_{n}) \geq X_{1}\} \\
 & = \int_{- \infty}^{\infty}P\{\min(X_{2},X_{3},\ldots,X_{n}) \geq x \mid X_{1} = x\} f_{1}(x)dx \\
 & = \int_{0}^{\infty}P\{\min(X_{2},X_{3},\ldots,X_{n}) \geq x\}\lambda_{1}e^{- \lambda_{1}x}dx \\
 & = \int_{0}^{\infty}P\{ X_{2} \geq x\}\ldots P\{ X_{n} \geq x\}\lambda_{1}e^{- \lambda_{1}x}dx \\
 & = \lambda_{1}\int_{0}^{\infty}e^{- \lambda_{2}x}\ldots e^{- \lambda_{n}x}e^{- \lambda_{1}x}dx = \frac{\lambda_{1}}{\lambda_{1} + \lambda_{2} + \cdots + \lambda_{n}}.
\end{aligned}$$

例 18.9 设二维随机向量 $(X,Y)$ 在边长为1的正方形区域内服从均匀分布,该正方形的中心在坐标原点,对角线在坐标轴上.

(1) 求 $(X,Y)$ 的联合密度 $f(x,y)$ ;

(2) 求 X 与 Y 的边缘密度 $f_{X}(x)$ , $f_{Y}(y)$ ;

(3) 求条件密度 $f_{Y|X}(y|x)$ ;

(4) 求 $D(X + Y)$ .

解 题设正方形如图 18.3 所示.

$$f(x,y) = \left\{ \begin{matrix}
1, & |x| \leq \frac{1}{\sqrt{2}},|x| - \frac{1}{\sqrt{2}} \leq y \leq - |x| + \frac{1}{\sqrt{2}} \\
0, & \text{其他}
\end{matrix} = \left\{ \begin{matrix}
1, & |x| + |y| \leq \frac{1}{\sqrt{2}}, \\
0, & \text{其他}.
\end{matrix} \right.\  \right.\ $$

$$(2)f_{X}(x) = \int_{- \infty}^{\infty}f(x,y)dy = \int_{|x| - \frac{1}{\sqrt{2}}}^{- |x| + \frac{1}{\sqrt{2}}}1dy = \left\{ \begin{matrix}
\sqrt{2} - 2|x|, & |x| \leq \frac{1}{\sqrt{2}}, \\
0, & \text{其他}.
\end{matrix} \right.\ $$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId39.jpg){width="6.0in" height="5.890908792650919in"}

图18.3

同理

$$f_{Y}(y) = \left\{ \begin{matrix}
\sqrt{2} - 2|y|, & |y| \leq \frac{1}{\sqrt{2}}, \\
0, & \text{其他}.
\end{matrix} \right.\ $$

(3) 当 $|x| < \frac{1}{\sqrt{2}}$ 时, $f_{Y|X}(y|x) = \left\{ \begin{matrix}
    \frac{1}{\sqrt{2} - 2|x|}, & |x| - \frac{1}{\sqrt{2}} \leq y \leq - |x| + \frac{1}{\sqrt{2}}, \\
    0, & \text{其他}.
    \end{matrix} \right.\$

$$D(X + Y) = D(X) + D(Y) + 2cov(X,Y),$$

$$E(X) = 0 = E(Y),D(X) = E(X^{2}) = \frac{1}{12} = D(Y),$$

$$cov(X,Y) = E(XY) - E(X) \cdot E(Y) = 0,$$

所以

$$D(X + Y) = D(X) + D(Y) + 2cov(X,Y) = \frac{1}{6}.$$

例18.10 设随机向量 $(X,Y)$ 的概率密度为

$$f(x,y) = \frac{1}{2\pi}e^{- \frac{x^{2} + y^{2}}{2}}(1 + \sin x\sin y), - \infty < x < \infty, - \infty < y < \infty.$$

(1) 求 $(X,Y)$ 关于 $X$ 和关于 $Y$ 的边缘密度；

(2) 随机变量 X 与 Y 是否独立？为什么？

解 (1)

$$\begin{aligned}
f_{X}(x) & = \int_{- \infty}^{\infty}f(x,y)dy = \int_{- \infty}^{\infty}\frac{1}{2\pi}e^{- \frac{x^{2} + y^{2}}{2}}(1 + \sin x\sin y)dy \\
 & = \frac{1}{\sqrt{2\pi}}e^{- \frac{x^{2}}{2}}, - \infty < x < \infty,
\end{aligned}$$

同理

$$f_{Y}(y) = \frac{1}{\sqrt{2\pi}}e^{- \frac{y^{2}}{2}},\quad - \infty < y < \infty,$$

即 $X \sim N(0,1)$ , $Y \sim N(0,1)$ .

(2) 因 $f(x,y) \neq f_{X}(x)f_{Y}(y)$ , 故 $X$ 与 $Y$ 不独立.

注 这里 $X$ 和 $Y$ 都服从一维正态分布, 但 $(X,Y)$ 不服从二维正态分布. 因此, 边缘分布是正态, 但联合分布却不一定是正态.

例18.11 设 $U$ 与 $V$ 相互独立同服从均匀分布 $U(0,1)$ ，令

$$\left\{ \begin{matrix}
X = ( - 2\ln U)^{\frac{1}{2}}\cos 2\pi V \\
Y = ( - 2\ln U)^{\frac{1}{2}}\sin 2\pi V
\end{matrix} \right.\ $$

则 X,Y 相互独立同服从标准正态 $N(0,1)$ .

证 为了求 $(X,Y)$ 的概率密度，使用公式

$$f(x,y) = f_{U,V}\lbrack u(x,y),v(x,y)\rbrack\left| \frac{\partial(u,v)}{\partial(x,y)} \right|,$$

由

$$\left\{ \begin{matrix}
x = ( - 2\ln u)^{\frac{1}{2}}\cos 2\pi v, \\
y = ( - 2\ln u)^{\frac{1}{2}}\sin 2\pi v,
\end{matrix} \right.\ $$

得

$$\left\{ \begin{matrix}
u = e^{- \frac{x^{2} + y^{2}}{2}}, \\
v = \frac{1}{2\pi}\arctan\frac{y}{x},
\end{matrix} \right.\ $$

$$\frac{\partial u}{\partial x} = - xe^{- \frac{x^{2} + y^{2}}{2}},\quad\frac{\partial u}{\partial y} = - ye^{- \frac{x^{2} + y^{2}}{2}},$$

$$\frac{\partial v}{\partial x} = - \frac{1}{2\pi}\frac{y}{x^{2} + y^{2}},\quad\frac{\partial v}{\partial y} = \frac{1}{2\pi}\frac{x}{x^{2} + y^{2}},$$

$$\left| \frac{\partial(u,v)}{\partial(x,y)} \right| = \frac{1}{2\pi}e^{- \frac{x^{2} + y^{2}}{2}},.$$

所以， $(X,Y)$ 的概率密度为

$$\begin{aligned}
f(x,y) & = f_{U,V}\lbrack u(x,y),v(x,y)\rbrack\left| \frac{\partial(u,v)}{\partial(x,y)} \right| \\
 & = 1 \cdot \frac{1}{2\pi}e^{- \frac{x^{2} + y^{2}}{2}} = \frac{1}{\sqrt{2\pi}}e^{- \frac{x^{2}}{2}} \cdot \frac{1}{\sqrt{2\pi}}e^{- \frac{y^{2}}{2}}.
\end{aligned}$$

故 X,Y 相互独立同服从标准正态 $N(0,1)$ .

注 可以利用这个例子的结论来产生标准正态 $N(0,1)$ 的随机数.

例18.12 设随机变量 $X,Y$ 相互独立，且

$$P\{ X = 0\} = P\{ X = 1\} = \frac{1}{2},\quad P\{ Y \leq x\} = x,0 < x < 1,$$

求 $X + Y$ 的概率密度.

解 $Z = X + Y$ 的分布函数为

$$\begin{aligned}
F_{Z}(z) & = P\{ X + Y \leq z\} \\
 & = P\{ X + Y \leq z \mid X = 0\} P\{ X = 0\} + P\{ X + Y \leq z \mid X = 1\} P\{ X = 1\} \\
 & = \frac{1}{2}\lbrack P\{ Y \leq z\} + P\{ Y \leq z - 1\}\rbrack,
\end{aligned}$$

当 $z \leq 0$ 时， $F_{Z}(z) = 0$ ；当 $z \geq 2$ 时， $F_{Z}(z) = 1$ ；当 $0 < z \leq 1$ 时，

$$F_{z}(z) = \frac{1}{2}\lbrack z + 0\rbrack = \frac{z}{2},$$

当 $1 < z < 2$ 时，

$$F_{z}(z) = \frac{1}{2}\lbrack 1 + z - 1\rbrack = \frac{z}{2},$$

所以

$$F_{z}(z) = \left\{ \begin{matrix}
0, & z \leq 0, \\
\frac{z}{2}, & 0 < z < 2, \\
1, & z \geq 2.
\end{matrix} \right.\ $$

故 $Z = X + Y$ 的概率密度为

$$f_{z}(z) = \left\{ \begin{matrix}
\frac{1}{2}, & 0 < z < 2, \\
0, & \text{其他},
\end{matrix} \right.\ $$

即 $Z = X + Y$ 服从 $(0,2)$ 上的均匀分布.

例 18.13 将数字 $1,2,\cdots,n$ 随机地排列成新次序，以 X 表示经重排后还在原位置上的数字的个数.

(1) 求 X 的分布律；(2) 计算 $E(X)$ 和 $D(X)$ .

解（1）记

$$A_{i} = \{\text{ 数字 }i\text{ 在原位置上 }\},\quad i = 1,2,\ldots,n,$$

则 $\bigcup_{i = 1}^{n}A_{i}$ 表示至少有一个数字在原位置上. 由多除少补原理有

$$\begin{aligned}
P\left( \underset{i = 1}{\bigcup^{n}}A_{i} \right) & = \sum_{i = 1}^{n}P(A_{i}) - \sum_{1 \leq i < j \leq n}^{}P(A_{i}A_{j}) + \sum_{1 \leq i < j < k \leq n}^{}P(A_{i}A_{j}A_{k}) + \ldots \\
 & + ( - 1)^{n - 1}P(A_{1}A_{2}\ldots A_{n})
\end{aligned}$$

$$\begin{aligned}
 & = n\frac{1}{n} - C_{n}^{2}\frac{(n - 2)!}{n!} + C_{n}^{3}\frac{(n - 3)!}{n!} + \ldots \\
 & \quad + ( - 1)^{n - 1}\frac{1}{n!} = \sum_{k = 1}^{n}\frac{( - 1)^{k - 1}}{k!} \\
 & = P\{ X \geq 1\},
\end{aligned}$$

$$P\{ X = 0\} = 1 - P\left( \underset{i = 1}{\bigcup^{n}}A_{i} \right) = 1 - \sum_{k = 1}^{n}\frac{( - 1)^{k - 1}}{k!} = \sum_{k = 0}^{n}\frac{( - 1)^{k}}{k!},$$

$$P\{ X = r\} = C_{n}^{r}\frac{(n - r)!}{n!}\sum_{k = 0}^{n - r}\frac{( - 1)^{k}}{k!} = \frac{1}{r!}\sum_{k = 0}^{n - r}\frac{( - 1)^{k}}{k!},\quad r = 1,2,\ldots,n.$$

显然有

$$\begin{aligned}
\lim_{n \rightarrow \infty}P\{ X = 0\} & = \lim_{n \rightarrow \infty}\sum_{k = 0}^{n}\frac{( - 1)^{k}}{k!} = e^{- 1}, \\
 & = \lim_{n \rightarrow \infty}\frac{1}{r!}\sum_{k = 0}^{n - r}\frac{( - 1)^{k}}{k!} = \frac{1}{r!}e^{- 1}.
\end{aligned}$$

(2) 令
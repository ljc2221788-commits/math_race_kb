chars=11700 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=6/11
$$\begin{aligned}
a_{n} & = \int_{0}^{1}\lbrack 1 - x + x^{2} - \ldots + ( - 1)^{n - 1}x^{n - 1}\rbrack dx - \int_{0}^{1}\frac{dx}{1 + x} \\
 & = \int_{0}^{1}\frac{1 + ( - 1)^{n - 1}x^{n}}{1 + x}dx - \int_{0}^{1}\frac{dx}{1 + x} = \int_{0}^{1}\frac{( - 1)^{n - 1}x^{n}}{1 + x}dx
\end{aligned}$$

级数的部分和

$$\begin{matrix}
S_{n} = \sum_{k = 1}^{n}a_{k} = \sum_{k = 1}^{n}{\int_{0}^{1}\frac{( - 1)^{k - 1}x^{k}}{1 + x}}dx = \int_{0}^{1}\frac{1}{1 + x}\sum_{k = 1}^{n}( - 1)^{k - 1}x^{k}dx \\
 = \int_{0}^{1}\frac{x + ( - 1)^{n + 1}x^{n + 1}}{(1 + x)^{2}}dx = \left( \ln 2 - \frac{1}{2} \right) + \int_{0}^{1}\frac{( - 1)^{n + 1}x^{n + 1}}{(1 + x)^{2}}dx, \\
\left| S_{n} - \left( \ln 2 - \frac{1}{2} \right) \right| \leq \int_{0}^{1}\frac{x^{n + 1}}{(1 + x)^{2}}dx \leq \int_{0}^{1}x^{n + 1}dx = \frac{1}{n + 2},
\end{matrix}$$

则

所以 $\lim_{n \rightarrow \infty}S_{n} = \ln 2 - \frac{1}{2}$ ，即级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛于 $\ln 2 - \frac{1}{2}$

习题8.1

1.  讨论下列级数的敛散性

<!-- -->

(1) $\sum_{n = 1}^{\infty}\left( 1 + \frac{1}{n} \right)^{n^{2}}e^{- n}$ ;

(2) $\sum_{n = 1}^{\infty}(\sqrt[n]{a} - \sqrt[n]{b})(a > b > 0)$ .

<!-- -->

2.  判定下列级数的散性：

<!-- -->

(1) $\sum_{n = 1}^{\infty}\frac{n^{3}\lbrack\sqrt{2} + ( - 1)^{n}\rbrack^{n}}{3^{n}}$ ; (2) $\sum_{n = 1}^{\infty}\frac{1}{\ln(1 + n)^{\ln(1 + n)}}$ ; (3) $\sum_{n = 1}^{\infty}\left( \frac{\pi}{n} - \sin\frac{\pi}{n} \right)$ ; (4) $\sum_{n = 1}^{\infty}{\int_{0}^{\frac{1}{n}}\frac{\sqrt{x}}{1 + x^{4}}}dx$ .

<!-- -->

3.  设 $a_{n} = \int_{0}^{\frac{\pi}{4}}\tan^{n}xdx$ ，（1）求 $\sum_{n = 1}^{\infty}\frac{1}{n}(a_{n} + a_{n + 2})$ 的值；（2）试证：对任意常数 $\lambda > 0$ ，级数 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n^{\lambda}}$ 收敛.

4.  设 $\sum_{n = 1}^{\infty}a_{n}$ 是收敛的正项级数，求证 $\sum_{n = 1}^{\infty}\sqrt{a_{n}a_{n + 1}}$ 也收敛，反之是否正确？

5.  判定级数 $\sum_{n = 1}^{\infty}{\int_{0}^{1}x^{2}}(1 - x)^{n}\, dx$ 的敛散性，并求其和.

6.  求级数 $\sum_{n = 0}^{\infty}{arccot}(n^{2} + n + 1)$ 的和.

7.  若 $\lim_{n \rightarrow \infty}\lbrack n^{p}(e^{\frac{1}{n}} - 1)a_{n}\rbrack = 1(p > 1)$ ，讨论级数 $\sum_{n = 1}^{\infty}a_{n}$ 的敛散性.

8.  设正项级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，证明 $\lim_{n \rightarrow \infty}(1 + a_{1})(1 + a_{2})\cdots(1 + a_{n})$ 存在.

9.  判定级数 $\sum_{n = 1}^{\infty}\frac{1}{x_{n}^{2}}$ 的敛散性. 其中 $x_{n}$ 是方程 $x = \tan x$ 的正根按递增顺序的排列.

10. 设 $B_{n}(x) = 1^{x} + 2^{x} + 3^{x} + \cdots + n^{x}$ ，证明级数 $\sum_{n = 2}^{\infty}\frac{B_{n}(\log_{n}2)}{(n\log_{2}n)^{2}}$ 收敛.

11. 设 $a_{n} = \int_{0}^{\frac{\pi}{4}}\cos^{n}tdt$ ，判断级数 $\sum_{n = 1}^{\infty}a_{n}$ 的敛散性

12. 设有方程 $x^{n} + nx - 1 = 0$ ，其中 $n$ 为正整数，证明此方程存在唯一正实根 $x_{n}$ ，并证明：当 $\alpha > 1$ 时，级数 $\sum_{n = 1}^{\infty}x_{n}^{\alpha}$ 收敛.

13. 设 $\{ p_{n}\}$ 是单调增加的正实数列，证明： $\sum_{n = 1}^{\infty}\frac{1}{p_{n}}$ 与 $\sum_{n = 1}^{\infty}\frac{n}{p_{1} + p_{2} + \cdots + p_{n}}$ 同敛散.

14. 设 $\{ u_{n}\},\{ c_{n}\}$ 为正实数列，试证明：

（1）若对所有的正整数 $n$ 满足： $c_{n}u_{n} - c_{n + 1}u_{n + 1} \leq 0$ ，且 $\sum_{n = 1}^{\infty}\frac{1}{c_{n}}$ 发散，则 $\sum_{n = 1}^{\infty}u_{n}$ 也发散.

（2）若对所有的正整数 $n$ 满足： $c_{n}\frac{u_{n}}{u_{n + 1}} - c_{n + 1} \geq a$ （常数 $a > 0$ ），且 $\sum_{n = 1}^{\infty}\frac{1}{c_{n}}$ 收敛，则 $\sum_{n = 1}^{\infty}a_{n}$ 也收敛

15. 设数列 $S_{1} = 1,S_{2},S_{3},\cdots$ 由公式 $2S_{n + 1} = S_{n} + \sqrt{S_{n}^{2} + u_{n}}(u_{n} > 0)$ 确定，证明级数 $\sum_{n = 1}^{\infty}u_{n}$ 收敛的充分必要条件是数列 $\{ S_{n}\}$ 收敛.

16. 令 $A$ 为整数的一个集合，这些数在它们的十进制表示中不包含数字9，证明： $\sum_{a \in A}^{}\frac{1}{a}$ 收敛，即 $A$ 定义了一个调和级数的收敛子列.

17. 设 $\{ a_{n}\}$ 是正项递减数列，且级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，证明：

<!-- -->

(1) $\lim_{n \rightarrow \infty}na_{n} = 0$ ;

(2) $\sum_{n = 1}^{\infty}n(a_{n - 1} - a_{n}) = \sum_{n = 1}^{\infty}a_{n}$ ，其中 $a_{0} = 0$

<!-- -->

18. 证明级数 $\sum_{n = 1}^{\infty}\left\lbrack e - \left( 1 + \frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \cdots + \frac{1}{n!} \right) \right\rbrack$ 收敛.

19. 设 $F_{n}$ 满足条件 $F_{0} = 1,F_{1} = 1,F_{n} = F_{n - 1} + F_{n - 2}(n = 2,3,\cdots)$ . 判断两个级数 $\sum_{n = 1}^{\infty}\frac{1}{F_{n}},\quad\sum_{n = 2}^{\infty}\frac{1}{\ln F_{n}}$ 的敛散性.

20. 设实数列 $u_{0},u_{1},u_{2},\cdots$ 满足 $u_{n} = \sum_{k = 1}^{\infty}u_{n + k}^{2},n = 0,1,2,\cdots$ ，试证：若 $\sum_{n = 1}^{\infty}u_{n}$ 收敛，则对于所有的 $k$ 都有 $u_{k} = 0$ .

21. 判断下列级数的敛散性？如果收敛，是条件收敛还是绝对收敛？

<!-- -->

(1) $\sum_{n = 1}^{\infty}\frac{( - 3)^{n}}{(3^{n} + 2^{n})n}$ ; (2) $\sum_{n = 2}^{\infty}( - 1)^{n}\int_{n}^{n + 1}\frac{e^{- x}}{x}dx$ ;

(2) $a - \frac{b}{2} + \frac{a}{3} - \frac{b}{4} + \cdots + \frac{a}{2n - 1} - \frac{b}{2n} + \cdots(a^{2} + b^{2} \neq 0)$ ;

(3) $\sum_{n = 1}^{\infty}\sin\left( \frac{n^{2} + an + b}{n}\pi \right)$ (a,b 为常数)

<!-- -->

22. 设 $u_{n} \neq 0(n = 1,2,\cdots)$ 且 $\lim_{n \rightarrow \infty}\frac{n}{u_{n}} = 1$ ，讨论级数 $\sum_{n = 1}^{\infty}( - 1)^{n + 1}\left( \frac{1}{u_{n}} + \frac{1}{u_{n + 1}} \right)$ 的敛散性.

23. 设 $|a_{n}| \leq 1(n \in \mathbf{N}_{+})$ ，且 $|a_{n} - a_{n - 1}| \leq \frac{1}{4}|a_{n - 1}^{2} - a_{n - 2}^{2}|(n \geq 3)$ ，求证：

<!-- -->

(1) $\sum_{n = 2}^{\infty}(a_{n} - a_{n - 1})$ 绝对收敛；(2) 数列 $\{ a_{n}\}$ 收敛.

<!-- -->

24. 讨论级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{n^{p} + ( - 1)^{n - 1}}(p \geq 1)$ 的敛散性.

25. 给定级数 $\sum_{n = 2}^{\infty}\ln\left( 1 + \frac{( - 1)^{n}}{n^{p}} \right),p > 0$ 。证明下列结论：

（1）当 $p > 1$ 时，该级数绝对收敛；（2）当 $\frac{1}{2} < p \leq 1$ 时，该级数条件收敛；

（3）当 $0 < p \leq \frac{1}{2}$ 时，该级数发散.

26. 设 $u_{1} = 2,\quad u_{n + 1} = u_{n}^{2} - u_{n} + 1(n = 1,2,\cdots)$ ，证明级数 $\sum_{n = 0}^{\infty}\frac{1}{u_{n}} = 1$ .

27. 证明： $\int_{0}^{+ \infty}\frac{\sin x}{x}dx < \int_{0}^{\pi}\frac{\sin x}{x}dx.$

## 8.2 函数项级数

函数项级数的收敛域、和函数以及函数的幂级数（三角级数）展开是函数项级数的几个基本问题。而函数项级数的一致收敛性与分析性质（连续性、可积性、可导性）则是研究这些问题的重要手段，也是有别于数项级数的重要性态。学习中要充分利用这些性质来解决对应的问题。由于高等数学仅把这些性质作为一种工具而少有单独研究，所以本书也沿用这种做法。

## 1. 收敛域与和函数

函数项级数的敛散性与数项级数的敛散性没有本质的区别，数项级数的审敛法也完全适用于函数项级数。阿贝尔定理是幂级数收敛性的基本定理，由此我们知道了幂级数具有收敛半径与收敛区间。求函数项级数的和函数，除了常用的数项级数求和方法，更多的是利用函数项级数的分析性质（逐项积分、逐项求导）来解决。

例 1 求函数项级数 $1 - \frac{1}{2^{x}} + \frac{1}{3} - \frac{1}{4^{x}} + \cdots + \frac{1}{2n - 1} - \frac{1}{(2n)^{x}} + \cdots$ 的收敛域.

分析 只需将 x 作为参数，用数项级数的审敛法考察参数在不同取值范围内级数的收敛情况，从而定出收敛域.

解 当 x=1 时，级数为 $1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots + \frac{1}{2n - 1} - \frac{1}{2n} + \cdots$ ，可知其收敛.

当 $x > 1$ 时，级数 $\sum_{n = 1}^{\infty}\frac{1}{(2n)^{x}}$ 收敛，但 $\sum_{n = 1}^{\infty}\frac{1}{2n - 1}$ 发散，所以原级数发散.

当 $x < 1$ 时，级数加括号变为 $1 - \sum_{n = 1}^{\infty}\left( \frac{1}{(2n)^{x}} - \frac{1}{2n - 1} \right)$ ， $\sum_{n = 1}^{\infty}\left( \frac{1}{(2n)^{x}} - \frac{1}{2n - 1} \right)$ 是正项级数，由于 $\lim_{n \rightarrow \infty}\left( \frac{1}{(2n)^{x}} - \frac{1}{2n - 1} \right)/\frac{1}{(2n)^{x}} = 1$ ，而 $\sum_{n = 1}^{\infty}\frac{1}{(2n)^{x}}$ 发散，故原级数发散.

综上所知，原级数的收敛域为 x=1.

评注 求一般的函数项级数（非幂级数）的收敛域时，通常是将函数的自变量相对固定，从而将它作为数项级数来讨论.

例 2 求函数项级数 $\sum_{n = 1}^{\infty}\left( \frac{1}{n}\csc\frac{1}{n} - 1 \right)^{x}$ 的收敛域.

分析 易见，当且仅当 $x > 0$ 时，级数的通项趋于0.为比较通项对于 $\frac{1}{n}$ 的阶，可考虑用等价无穷小或泰勒公式

解 由于 $\csc y = \frac{1}{\sin y} = \frac{1}{y - \frac{y^{3}}{3!} + o(y^{3})}$ ，则

$$y\csc y - 1 = \frac{y}{y - \frac{y^{3}}{3!} + o(y^{3})} - 1 = \left( 1 - \frac{y^{2}}{6} + o(y^{2}) \right)^{- 1} - 1 \sim \frac{y^{2}}{6} + o(y^{2}),(y \rightarrow 0)$$

从而

$$\frac{1}{n}\csc\frac{1}{n} - 1 \sim \frac{1}{6n^{2}} + o\left( \frac{1}{n^{2}} \right),(n \rightarrow \infty)$$

因 $\frac{1}{n}\csc\frac{1}{n} - 1 > 0$ ，该级数是正项级数.而

$$\lim_{n \rightarrow \infty}\frac{\left( \frac{1}{n}\csc\frac{1}{n} - 1 \right)^{x}}{\left( \frac{1}{n^{2}} \right)^{x}} = \lim_{n \rightarrow \infty}\left( \frac{1}{6} + o(1) \right)^{x} = \frac{1}{6^{x}} \neq 0$$

则该级数与正项级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{2x}}$ 同敛散. 而 $\sum_{n = 1}^{\infty}\frac{1}{n^{2x}}$ 只在 $x > 1/2$ 时收敛, 故该级数的收敛域是区间 $(1/2, + \infty)$ .

例3 求级数 $\sum_{n = 1}^{\infty}\ln\frac{\lbrack 1 + (n - 1)x\rbrack(1 + 2nx)}{(1 + nx)\lbrack 1 + 2(n - 1)x\rbrack}$ 的收敛域与和函数.

分析 只需求出部分和函数的极限与极限存在时 x 的取值范围.

解 记级数的部分和为 $S_{n}(x)$ ，则

$$\begin{matrix}
S_{n}(x) = \sum_{k = 1}^{n}\ln\left\lbrack \frac{\lbrack 1 + (k - 1)x\rbrack}{\lbrack 1 + 2(k - 1)x\rbrack}/\frac{(1 + kx)}{(1 + 2kx)} \right\rbrack = \sum_{k = 1}^{n}\left( \ln\frac{1 + (k - 1)x}{1 + 2(k - 1)x} - \ln\frac{1 + kx}{1 + 2kx} \right) \\
 = - \ln\frac{1 + nx}{1 + 2nx}
\end{matrix}$$

要使以上运算有意义，需 $x > 0$ 或 $x < - 1$ 。取极限得和函数

$S(x) = \lim_{n \rightarrow \infty}S_{n}(x) = \ln 2$ ，收敛域为 $\{ x \mid x > 0$ 或 $x < - 1\}$

例4 求级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{n\ln(n^{3} + n)}x^{n}$ 的收敛域.

分析 这是幂级数，先求收敛半径，再判定端点处的敛散性.

解 易知收敛半径为 1. 当 $x = 1$ 时，级数为 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{n\ln(n^{3} + n)}$ ，是收敛的交错级数.

当 $x = - 1$ 时，级数为 $\sum_{n = 1}^{\infty}\frac{1}{n\ln(n^{3} + n)}$ ，这是正项级数，由于

$$\frac{1}{n\ln\left( n^{3} + n \right)} \geq \frac{1}{n\ln\left( 2n^{3} \right)} = \frac{1}{n(\ln 2 + 3\ln n)}$$

由积分判别法易知级数 $\sum_{n = 1}^{\infty}\frac{1}{n(\ln 2 + 3\ln n)}$ 发散，所以 $\sum_{n = 1}^{\infty}\frac{1}{n\ln(n^{3} + n)}$ 是发散的.

即原级数的收敛域为 $( - 1,1\rbrack$ .

评注（1）对幂级数 $\sum_{n = 1}^{\infty}a_{n}x^{n}$ ，若 $a_{n}$ 是仅由 $n$ 的对数函数、幂函数构成的分式，则级数的收敛半径通常为 1.

（2）积分判别法：设 $\sum_{n = 1}^{\infty}u_{n}$ 为一正项级数. 若存在 $f(x) \geq 0(1 \leq x < + \infty)$ , 使得 $f(n) = u_{n}$ ，则级数 $\sum_{n = 1}^{\infty}u_{n}$ 与反常积分 $\int_{1}^{+ \infty}f(x)\, dx$ 具有相同的敛散性.

例5 求级数 $\sum_{n = 1}^{\infty}\frac{3 + 2( - 1)^{n}}{3^{n}}(x + 1)^{n}$ 的收敛区间.

分析 先求收敛半径，再确定收敛区间.

解 由于 $\left| \frac{a_{n}}{a_{n + 1}} \right| = \frac{3 + 2( - 1)^{n}}{3^{n}} \cdot \frac{3^{n + 1}}{3 + 2( - 1)^{n + 1}} = \frac{3\lbrack 3 + 2( - 1)^{n}\rbrack}{3 + 2( - 1)^{n + 1}} = \left\{ \begin{matrix}
\frac{3}{5}, & n\text{为奇数} \\
15, & n\text{为偶数}
\end{matrix} \right.\$ ，所以 $\lim_{n \rightarrow \infty}\left| \frac{a_{n}}{a_{n + 1}} \right|$ 不存在，因此不能用比值法求收敛半径。可将级数拆分为两个级数来考虑：

$$\sum_{n = 1}^{\infty}\frac{3 + 2( - 1)^{n}}{3^{n}}(x + 1)^{n} = \sum_{n = 1}^{\infty}\frac{3}{3^{n}}(x + 1)^{n} + \sum_{n = 1}^{\infty}\frac{2( - 1)^{n}}{3^{n}}(x + 1)^{n}$$

容易求出 $\sum_{n = 1}^{\infty}\frac{3}{3^{n}}(x + 1)^{n}$ 的收敛半径为 3，收敛区间为 $( - 4,2)$ ； $\sum_{n = 1}^{\infty}\frac{2( - 1)^{n}}{3^{n}}(x + 1)^{n}$ 的收敛半径也为 3，收敛区间为 $( - 4,2)$ ；所以原级数的收敛区间为 $( - 4,2)$ .

评注 （1）幂级数作线性运算，其代数和的收敛域是各项收敛域的交集.

(2) 该幂级数的收敛半径虽然不能由比值法确定, 却可以由根值法确定, 方法如下:

因为 $\frac{1}{3^{n}} \leq \frac{3 + 2( - 1)^{n}}{3^{n}} \leq \frac{5}{3^{n}}$ , 而 $\lim_{n \rightarrow \infty}\sqrt[n]{\frac{1}{3^{n}}} = \frac{1}{3},\lim_{n \rightarrow \infty}\sqrt[n]{\frac{5}{3^{n}}} = \frac{1}{3}$ , 所以

$$\rho = \lim_{n \rightarrow \infty}\sqrt[n]{\frac{3 + 2( - 1)^{n}}{3^{n}}} = \frac{1}{3},R = 3.$$

例 6 设正项级数 $\sum_{n = 0}^{\infty}a_{n}$ 发散， $A_{n} = a_{0} + a_{1} + \cdots + a_{n}$ ，若 $\frac{a_{n}}{A_{n}} \rightarrow 0(n \rightarrow \infty)$ ，试求 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 的收敛半径.

分析 由于级数的一般项没有具体给出，所以没法用比值法或根值法求收敛半径，可考虑用比较法来确定. 由于 $\frac{a_{n}}{A_{n}} \rightarrow 0(n \rightarrow \infty)$ ，可选级数 $\sum_{n = 0}^{\infty}A_{n}x^{n}$ 为比较标准.

解 设 $r$ 与 $R$ 分别是级数 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 与 $\sum_{n = 0}^{\infty}A_{n}x^{n}$ 的收敛半径.

因为正项级数 $\sum_{n = 0}^{\infty}a_{n}$ 发散，从而级数 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 对 $x = 1$ 发散。由此推知 $r \leq 1$ 。

但另一方面，又有 $A_{n} \rightarrow + \infty(n \rightarrow \infty)$ ，由题设 $\lim_{n \rightarrow \infty}\frac{a_{n}}{A_{n}} = 0$ ， $a_{n} \geq 0$ ，则必有 $r \geq R$ ，并且

$$R = \lim_{n \rightarrow \infty}\left( \frac{A_{n}}{A_{n + 1}} \right) = \lim_{n \rightarrow \infty}\left( \frac{A_{n + 1} - a_{n}}{A_{n + 1}} \right) = 1 - \lim_{n \rightarrow \infty}\frac{a_{n}}{A_{n + 1}} = 1$$

即 $r \geq 1$ ，从而得到 r = 1。

例7 设幂级数 $\sum_{n = 1}^{\infty}a_{n}^{2}x^{n}$ 的收敛域为 $\lbrack - 1,1\rbrack$ ，求证：（1）幂级数 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x^{n}$ 的收敛域也为 $\lbrack - 1,1\rbrack$ .

（2）试问命题（1）的逆命题是否正确？若正确给出证明；若不正确，举一反例说明.

分析（1）只需证明 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x^{n}$ 在 $x = \pm 1$ 时收敛，而对 $\forall|x_{0}| > 1$ 级数 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x_{0}^{n}$ 发散；

（2）取 $a_{n} = \frac{1}{\sqrt{n}}$ ，易见（1）的逆命题不正确.
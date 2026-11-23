chars=11586 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 曲线积分与曲面积分 第3讲 | part=5/6
解（1）如果级数 $\sum_{n = 1}^{(\infty)}a_{n},\sum_{n = 1}^{(\infty)}b_{n}$ 都收敛，则 $\sum_{n = 1}^{(\infty)}a_{n}b_{n}$ 未必收敛。如 $a_{n} = b_{n} = \frac{( - 1)^{n - 1}}{\sqrt{n}},n = 1,2,\cdots$ ，则级数 $\sum_{n = 1}^{(\infty)}a_{n},\sum_{n = 1}^{(\infty)}b_{n}$ 都条件收敛，但 $\sum_{n = 1}^{(\infty)}a_{n}b_{n} = \sum_{n = 1}^{(\infty)}\frac{1}{n}$ 发散。

(2) 如果级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛, $\sum_{n = 1}^{\infty}b_{n}$ 绝对收敛, 则 $\sum_{n = 1}^{\infty}a_{n}b_{n}$ 绝对收敛. 事实上, 因为 $\sum_{n = 1}^{\infty}a_{n}$ 收敛, 则 $\lim_{n \rightarrow \infty}a_{n} = 0$ , 从而存在正常数 $M$ , 使得 $|a_{n}| \leq M,n = 1,2,\cdots$ , 所以

$$\mid a_{n}b_{n} \mid \leq M \mid b_{n} \mid ,\quad n = 1,2,\ldots.$$

因为 $\sum_{n = 1}^{n \times 3}b_{n}$ 绝对收敛, 故由比较判别法知, $\sum_{n = 1}^{n \times 2}a_{n}b_{n}$ 绝对收敛.

例4.8 设函数 $f(x)$ 在 $x = 0$ 的某邻域内具有二阶连续导数，且 $\lim_{x \rightarrow 0}\frac{f(x)}{x} = 0$ ，证明：级数 $\sum_{n = 1}^{(x)}f\left( \frac{1}{n} \right)$ 绝对收敛.

证 因为函数 $f(x)$ 在 $x = 0$ 的某邻域内具有二阶连续导数，且 $\lim_{x \rightarrow 0}\frac{f(x)}{x} = 0$ ，则 $f(0) = \lim_{x \rightarrow 0}f(x) = 0$ ，且 $f'(0) = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} = 0$ .

证 方法1 由洛必达法则， $\lim_{x \rightarrow 0}\frac{f(x)}{x^{2}} = \lim_{x \rightarrow 0}\frac{f'(x)}{2x} = \lim_{x \rightarrow 0}\frac{f''(x)}{2} = \frac{f''(0)}{2},$

所以， $\lim_{x \rightarrow 0}\frac{\left| f\left( \frac{1}{n} \right) \right|}{\frac{1}{n^{2}}} = \frac{|f''(0)|}{2}$ ，由比较判别法知，级数 $\sum_{n = 1}^{\infty}f\left( \frac{1}{n} \right)$ 绝对收敛.

方法2 因为函数 $f(x)$ 在 $x = 0$ 的某邻域内具有二阶连续导数，则 $f''(x)$ 在该邻域内的某闭子区间 $\lbrack - a,a\rbrack$ 上有界，即存在常数 $M > 0$ ，使得 $|f''(x)| \leq M$ . 由泰勒公式

$$f(x) = f(0) + f'(0)x + \frac{f^{''}(\theta x)}{2!}x^{2} = \frac{f^{''}(\theta x)}{2}x^{2},\quad 0 < \theta < 1$$

知，在区间 $\lbrack - a,a\rbrack$ 上， $|f(x)| \leq \frac{Mx^{2}}{2}$ ，从而存在正整数 $N$ ，当 $n > N$ 时，恒有 $\left| f\left( \frac{1}{n} \right) \right| \leq \frac{M}{2}\frac{1}{n^{2}}$ . 由比较判别法知，级数 $\sum_{n = 1}^{\infty}f\left( \frac{1}{n} \right)$ 绝对收敛.

例4.9 证明：级数 $\sum_{n = 2}^{(\infty)}\frac{( - 1)^{n}}{\sqrt{n + ( - 1)^{n}}}$ 条件收敛.

证 $\sum_{n = 2}^{\infty}\frac{( - 1)^{n}}{\sqrt{n + ( - 1)^{n}}} = \frac{1}{\sqrt{3}} - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{5}} - \frac{1}{\sqrt{4}} + \cdots$ 是交错级数，但不满足莱布尼茨(Leibniz)判别法.

因为 $|u_{n}| = \frac{1}{\sqrt{n + ( - 1)^{n}}} \geq \frac{1}{\sqrt{n - 1}}$ ，所以由比较判别法知， $\sum_{n = 2}^{\infty}|u_{n}| = \sum_{n = 2}^{\infty}\frac{1}{\sqrt{n + ( - 1)^{n}}}$ 发散。又因为

$$S_{2n} = \sum_{k = 2}^{2n}\frac{( - 1)^{k}}{\sqrt{k + ( - 1)^{k}}} = \left( \frac{1}{\sqrt{3}} - \frac{1}{\sqrt{2}} \right) + \left( \frac{1}{\sqrt{5}} - \frac{1}{\sqrt{4}} \right) + \ldots + \left( \frac{1}{\sqrt{2n + 1}} - \frac{1}{\sqrt{2n}} \right)$$

由于上式每个括号都小于0，所以 $\{ S_{2n}\}$ 单调递减.再由

$$\begin{aligned}
S_{2n} & > \left( \frac{1}{\sqrt{4}} - \frac{1}{\sqrt{2}} \right) + \left( \frac{1}{\sqrt{6}} - \frac{1}{\sqrt{4}} \right) + \ldots + \left( \frac{1}{\sqrt{2n + 2}} - \frac{1}{\sqrt{2n}} \right) \\
 & = \frac{1}{\sqrt{2n + 2}} - \frac{1}{\sqrt{2}} > - \frac{1}{\sqrt{2}},
\end{aligned}$$

知 $\{ S_{2n}\}$ 单调递减有下界，故 $\{ S_{2n}\}$ 收敛，记 $\lim_{n \rightarrow \infty}S_{2n} = S.$ 易知 $\lim_{n \rightarrow \infty}u_{n} = 0$ ，则

$$\lim_{n \rightarrow \infty}S_{2n + 1} = \lim_{n \rightarrow \infty}(S_{2n} + u_{n}) = S + 0 = S.$$

所以, 原级数的部分和数列 $\{ S_{n}\}$ 收敛, 从而级数收敛. 所以, 原级数条件收敛.

注 问：级数 $\sum_{n = 2}^{\infty}\frac{( - 1)^{n}}{\sqrt{n} + ( - 1)^{n}}$ 是否收敛？

例 4.10 设 $a_{n} = \int_{0}^{n\pi}x \mid \sin x \mid dx,n = 1,2,\cdots$ ，试求 $\sum_{n = 1}^{\infty}\frac{a_{n}}{2^{n}}$ 的值.

解 令 $x = n\pi - t$ ，则

$$a_{n} = - \int_{n\pi}^{0}(n\pi - t)|\sin t|dt = n\pi\int_{0}^{n\pi}|\sin x|dx - \int_{0}^{n\pi}x|\sin x|dx,$$

所以 $a_{n} = \frac{n\pi}{2}\int_{0}^{n\pi}\left| \sin x \right|dx = \frac{n^{2}\pi}{2}\int_{0}^{\pi}\sin xdx = n^{2}\pi,n = 1,2,\cdots.$

记 $S(x) = \sum_{n = 1}^{\infty}n^{2}x^{n}, - 1 < x < 1$ ，因为

$$\sum_{n = 1}^{\infty}x^{n} = \frac{1}{1 - x},\quad - 1 < x < 1,$$

逐项求导，得

$$\sum_{n = 0}^{\infty}nx^{n - 1} = \frac{1}{(1 - x)^{2}},\quad - 1 < x < 1,$$

整理得

$$\sum_{n = 1}^{\infty}nx^{n} = \frac{x}{(1 - x)^{2}},\quad - 1 < x < 1.$$

再次逐项求导，得

$$\sum_{n = 1}^{\infty}n^{2}x^{n - 1} = \frac{1 + x}{(1 - x)^{3}},\quad - 1 < x < 1,$$

整理得

$$S(x) = \sum_{n = 1}^{\infty}n^{2}x^{n} = \frac{x(1 + x)}{(1 - x)^{3}},\quad - 1 < x < 1.$$

从而

$$\sum_{n = 1}^{\infty}\frac{a_{n}}{2^{n}} = \pi\sum_{n = 1}^{\infty}\frac{n^{2}}{2^{n}} = \pi S\left( \frac{1}{2} \right) = 6\pi.$$

例4.11 讨论级数

$$1 - \frac{1}{2^{x}} + \frac{1}{3} - \frac{1}{4^{x}} + \ldots + \frac{1}{2n - 1} - \frac{1}{(2n)^{x}} + \ldots$$

的收敛性.

解（1） $x = 1$ 时，级数为 $1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \ldots + \frac{1}{2n - 1} - \frac{1}{2n} + \ldots$ ，由莱布尼茨判别法知，该级数收敛；

(2) 当 x \> 1 时, 因为级数

$$\left( 1 - \frac{1}{2^{x}} \right) + \left( \frac{1}{3} - \frac{1}{4^{x}} \right) + \ldots + \left( \frac{1}{2n - 1} - \frac{1}{(2n)^{x}} \right) + \ldots = \sum_{k = 1}^{\infty}\left( \frac{1}{2k - 1} - \frac{1}{(2k)^{x}} \right)$$

是一个发散级数与一个收敛级数的和,所以它必然发散,从而去括号后得到的原级数必发散;

(3) 当 x\<1 时, 考虑顺序加括号级数

$$1 - \left( \frac{1}{2^{x}} - \frac{1}{3} \right) - \left( \frac{1}{4^{x}} - \frac{1}{5} \right) - \ldots - \left( \frac{1}{(2n)^{x}} - \frac{1}{2n + 1} \right) - \ldots,$$

因为 $\lim_{n \rightarrow \infty}\frac{\frac{1}{(2n)^{x}} - \frac{1}{2n + 1}}{\frac{1}{n^{x}}} = \frac{1}{2^{x}}$ ，又级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{x}}$ 当 x\<1 时发散，由比较判别法极限形式知正项级数 $\left( \frac{1}{2^{x}} - \frac{1}{3} \right) + \left( \frac{1}{4^{x}} - \frac{1}{5} \right) + \cdots + \left( \frac{1}{(2n)^{x}} - \frac{1}{2n + 1} \right) + \cdots$ 发散，于是式①对应的级数发散，从而原级数必发散.

所以，该级数当且仅当 $x = 1$ 时级数收敛.

注 对于 $x > 1$ 的情形, 可以使用部分和来证. 事实上, 因为

$$\begin{aligned}
S_{2n} & = 1 - \frac{1}{2^{x}} + \frac{1}{3} - \frac{1}{4^{x}} + \ldots + \frac{1}{2n - 1} - \frac{1}{(2n)^{x}} \\
 & = \left( 1 + \frac{1}{3} + \ldots + \frac{1}{2n - 1} \right) - \left( \frac{1}{2^{x}} + \frac{1}{4^{x}} + \ldots + \frac{1}{(2n)^{x}} \right),
\end{aligned}$$

由于级数 $1 + \frac{1}{3} + \ldots + \frac{1}{2n - 1} + \ldots$ 发散，当 $x > 1$ 时，级数 $\frac{1}{2^{x}} + \frac{1}{4^{x}} + \ldots + \frac{1}{(2n)^{x}} + \ldots$ 收敛，则 $\lim_{n \rightarrow \infty}S_{2n} = + \infty$ ，所以原级数发散。

例 4.12 对实数 p，试讨论级数 $\sum_{n = 2}^{\infty}\frac{x^{n}}{n^{p}\ln n}$ 的收敛域.

解 记 $a_{n} = \frac{1}{n^{p}\ln n}$ , 由 $L = \lim_{n \rightarrow \infty}\frac{a_{n + 1}}{a_{n}} = 1$ 知, 该幂级数的收敛半径为 $R = \frac{1}{L} = 1$ , 收敛区间为 $( - 1,1)$ .

再讨论端点的收敛性.

(1) 当 $p < 0$ 时, 因为 $\lim_{n \rightarrow \infty}a_{n} = \infty$ 以及 $\lim_{n \rightarrow \infty}( - 1)^{n}a_{n} = \infty$ , 所以, 该幂级数在 $x = - 1$ 及 $x = 1$ 处都发散, 故其收敛域为 $( - 1,1)$ .

(2) 当 $0 \leq p < 1$ 时，因为 $\lim_{n \rightarrow \infty}\frac{a_{n}}{\frac{1}{n}} = + \infty$ ，所以，该幂级数在 x = 1 处发散；又 $\{ a_{n}\}$ 单调递减趋于 0，故该幂级数在 x = -1 处收敛。所以其收敛域为 $\lbrack - 1,1)$ 。

(3) 当 $p > 1$ 时, 因为 $\lim_{n \rightarrow \infty}\frac{a_{n}}{\frac{1}{n^{\frac{1 + p}{2}}}} = 0$ 及 $\lim_{n \rightarrow \infty}\frac{|( - 1)^{n}a_{n}|}{\frac{1}{n^{\frac{1 + p}{2}}}} = 0$ , 所以, 该幂级数

在 $x = - 1$ 及 $x = 1$ 处都收敛，故其收敛域为 $\lbrack - 1,1\rbrack$ .

例 4.13 设某人在银行存款 A 元, 假定银行存款的年利率为 i, 依复利计算, 如果他要在第一年末提取 1 元, 在第二年末提取 4 元, ......, 在第 n 年末提取 $n^{2}$ 元, 并且他希望永远如此提取, 问他至少需要事先存入多少本金?

解 设 $A_{n}$ 是为了保证在第 $n$ 年末提取 $n^{2}$ 元所存 $n$ 年的本金, 那么这部分本金第 $n$ 年末的本利和为 $A_{n}(1 + i)^{n}$ , 于是有 $A_{n}(1 + i)^{n} = n^{2}$ , 得 $A_{n} = \frac{n^{2}}{(1 + i)^{n}},n = 1,2,\cdots$ . 从而, 需要事先存入的本金数至少为

$$A = \sum_{n = 1}^{\infty}\frac{n^{2}}{(1 + i)^{n}}.$$

由公式 $\sum_{n = 1}^{\infty}n^{2}x^{n} = \frac{x(1 + x)}{(1 - x)^{3}}, - 1 < x < 1$ ，得

$$A = \sum_{n = 1}^{\infty}\frac{n^{2}}{(1 + i)^{n}} = \frac{(1 + i)(2 + i)}{i^{3}}.$$

例4.14 设正数列 $\{ a_{n}\}$ 单调增加，证明：级数 $\sum_{n = 1}^{\infty}\frac{1}{a_{n}}$ 收敛的充分必要条件是级数

$$\sum_{n = 1}^{\infty}\frac{n}{a_{1} + a_{2} + \cdots + a_{n}}$$

收敛.

证 先证充分性. 因为正数列 $\{ a_{n}\}$ 单调增加, 则

$$0 < \frac{1}{a_{n}} = \frac{n}{na_{n}} \leq \frac{n}{a_{1} + a_{2} + \cdots + a_{n}}.$$

又级数 $\sum_{n = 1}^{\infty}\frac{n}{a_{1} + a_{2} + \cdots + a_{n}}$ 收敛, 由比较判别法知, 级数 $\sum_{n = 1}^{\infty}\frac{1}{a_{n}}$ 收敛.

再证必要性. 因为正数列 $\{ a_{n}\}$ 单调增加, 则

$$0 < u_{2n} = \frac{2n}{a_{1} + a_{2} + \cdots + a_{2n}} \leq \frac{2n}{a_{n + 1} + a_{n + 2} + \cdots + a_{2n}} \leq \frac{2n}{na_{n}} = \frac{2}{a_{n}},$$

$$0 < u_{2n + 1} = \frac{2n + 1}{a_{1} + a_{2} + \cdots + a_{2n + 1}} \leq \frac{2n}{a_{1} + a_{2} + \cdots + a_{2n}} \leq \frac{2}{a_{n}},$$

因为级数 $\sum_{n = 1}^{\infty}\frac{1}{a_{n}}$ 收敛, 由比较判别法知, 正项级数 $\sum_{n = 1}^{\infty}u_{2n}$ 及 $\sum_{n = 1}^{\infty}u_{2n + 1}$ 都收敛, 从而级数 $\sum_{n = 1}^{\infty}(u_{2n} + u_{2n + 1})$ 收敛, 因此, 级数 $\sum_{n = 2}^{\infty}u_{n}$ 收敛, 进一步, 级数 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

例 4.15 证明：若级数 $\sum_{n = 1}^{\infty}\frac{1}{p_{n}}$ 收敛（其中 $p_{1},p_{2},\cdots,p_{n},\cdots$ 为正实数），则级数 $\sum_{n = 1}^{\infty}\frac{n^{2}}{(p_{1} + p_{2} + \cdots + p_{n})^{2}}p_{n}$ 收敛.

证 令 $q_{n} = p_{1} + p_{2} + \ldots + p_{n}(q_{0} = 0)$ ，由级数 $\sum_{n = 1}^{\infty}\frac{1}{p_{n}}$ 收敛，设 $\sum_{n = 1}^{\infty}\frac{1}{p_{n}} = T,$

$$\begin{aligned}
S_{N} & = \sum_{n = 1}^{N}\frac{n^{2}}{(p_{1} + p_{2} + \cdots + p_{n})^{2}}p_{n} = \sum_{n = 1}^{N}\frac{n^{2}}{q_{n}^{2}}(q_{n} - q_{n - 1}) \\
 & \leq \frac{1}{p_{1}} + \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}q_{n - 1}}(q_{n} - q_{n - 1}) = \frac{1}{p_{1}} + \sum_{n = 2}^{N}\frac{n^{2}}{q_{n - 1}} - \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}} \\
 & = \frac{1}{p_{1}} + \sum_{n = 1}^{N}\frac{(n + 1)^{2}}{q_{n}} - \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}} \leq \frac{5}{p_{1}} + \sum_{n = 2}^{N}\frac{2n}{q_{n}} + \sum_{n = 2}^{N}\frac{1}{q_{n}},
\end{aligned}$$

由施瓦兹(Schwartz)不等式,得

$$\left( \sum_{n = 2}^{N}\frac{n}{q_{n}} \right)^{2} \leq \left( \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}^{2}}p_{n} \right)\left( \sum_{n = 2}^{N}\frac{1}{p_{n}} \right),$$

因而 $S_{N} \leq \frac{5}{p_{1}} + 2\sqrt{S_{N}T} + T$ ，由此二次不等式，得 $\sqrt{S_{N}} \leq \sqrt{T} + \sqrt{2T + \frac{5}{p_{1}}}$ .

所以正项级数 $\sum_{n = 1}^{\infty}\frac{n^{2}}{(p_{1} + p_{2} + \cdots + p_{n})^{2}}p_{n}$ 的部分和有上界，级数收敛.

例 4.16 设 $a_{0} = 4,a_{1} = 1,a_{n - 2} = n(n - 1)a_{n},n \geq 2,$ (1) 求幂级数 $\sum_{n = 0}^{(\infty)}a_{n}x^{n}$ 的和函数 $S(x)$ ; (2) 求 $S(x)$ 的极值.

解（1）设幂级数 $\sum_{n = 0}^{+ \infty}a_{n}x^{n}$ 的收敛区间为 $( - R,R)$ ，逐项求导得

$$S'(x) = \sum_{n = 1}^{\infty}na_{n}x^{n - 1},\quad S^{''}(x) = \sum_{n = 2}^{\infty}n(n - 1)a_{n}x^{n - 2},\quad x \in ( - R,R).$$

依题意，得 $S''(x) = \sum_{n = 2}^{(\infty)}a_{n} - 2x^{n - 2} = \sum_{n = 0}^{(\infty)}a_{n}x^{n}$ ，所以，有

$$S^{''}(x) - S(x) = 0.$$

解此二阶常系数齐次线性微分方程，得 $S(x) = C_{1}e^{x} + C_{2}e^{- x}$ . 代入初始条件

$$S(0) = a_{0} = 4,\quad S'(0) = a_{1} = 1,$$

得 $C_{1} = \frac{5}{2},C_{2} = \frac{3}{2}$ . 于是, $S(x) = \frac{5}{2}e^{x} + \frac{3}{2}e^{- x}$ .

(2) 令 $S'(x) = \frac{5}{2}e^{x} - \frac{3}{2}e^{- x} = 0$ ，得 $x = \frac{1}{2}\ln\frac{3}{5}$ . 又 $S''(x) = \frac{5}{2}e^{x} + \frac{3}{2}e^{- x} >$

0, 所以 $S(x)$ 在 $x = \frac{1}{2}\ln\frac{3}{5}$ 处取极小值.

例4.17 求幂级数 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{3n + 1}x^{3n}$ 的收敛域与和函数，并求 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{3n + 1}$ 的和.

解 $\lim_{n \rightarrow \infty}\left| \frac{u_{n + 1}(x)}{u_{n}(x)} \right| = \lim_{n \rightarrow \infty}\left| \frac{x^{3n + 3}}{3n + 4}/\frac{x^{3n}}{3n + 1} \right| = |x|^{3}$ ，当 $|x| < 1$ 时，幂级数收敛；当 $|x| > 1$ 时，幂级数发散；当 $x = 1$ 时，级数为 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{3n + 1}$ 收敛；当 $x = - 1$ 时，级数为 $\sum_{n = 0}^{\infty}\frac{1}{3n + 1}$ ，发散.所以，幂级数的收敛域为 $( - 1,1\rbrack$ .记 $S(x) = \sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{3n + 1}x^{3n},\quad\varphi(x) = xS(x) = \sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{3n + 1}x^{3n + 1},\quad - 1 < x \leq 1,$ 则 $\varphi(0) = 0,S(0) = 1$ ，且

$$\varphi'(x) = \sum_{n = 0}^{\infty}( - 1)^{n}x^{3n} = \frac{1}{1 + x^{3}},\quad - 1 < x < 1.$$

因为
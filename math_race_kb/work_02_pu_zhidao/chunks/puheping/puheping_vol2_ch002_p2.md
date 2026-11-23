chars=11557 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=2/11
分析 由题设易知存在 $\delta > 0$ ，当 $n$ 较大时有 $u_{n}v_{n} - u_{n + 1}v_{n + 1} > \delta u_{n + 1}$ ，如果能证明以 $u_{n}v_{n} - u_{n + 1}v_{n + 1}$ 为通项的级数收敛，则可推出 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

证明 无论 a 为有限正数还是正无穷，存在 $\delta > 0$ 和正整数 N，使当 n \> N 时，

$$a_{n} = \frac{u_{n}v_{n}}{u_{n + 1}} - v_{n + 1} > \delta$$

两边乘 $u_{n + 1}$ 得 $u_{n}v_{n} - u_{n + 1}v_{n + 1} > \delta u_{n + 1} > 0 \Rightarrow u_{n}v_{n} > u_{n + 1}u_{n + 1}$

即当 $n > N$ 时，数列 $\{ u_{n}v_{n}\}$ 单调递减，再考虑到 $u_{n}v_{n} > 0$ ，知当 $n \rightarrow \infty$ 时， $u_{n}v_{n}$ 的极限存在且有限，则正项级数 $\sum_{n = 1}^{\infty}(u_{n}v_{n} - u_{n + 1}v_{n + 1}) = \lim_{n \rightarrow \infty}(u_{1}v_{1} - u_{n + 1}v_{n + 1})$ 收敛.

由 $n > N$ 时， $u_{n}v_{n} - u_{n + 1}v_{n + 1} > \delta u_{n + 1}$ ，根据正项级数的比较审敛法，知 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

例11 设实数列 $\{ a_{n}\},\{ b_{n}\}$ 满足 $e^{a_{n}} = a_{n} + e^{b_{n}}(n \geq 1)$ .已知 $a_{n} > 0$ ，且 $\sum_{n = 1}^{\infty}a_{n}$ 收敛.证明： $\sum_{n = 1}^{\infty}\frac{b_{n}}{a_{n}}$ 也收敛.

分析 易判断 $\sum_{n = 1}^{\infty}\frac{b_{n}}{a_{n}}$ 是正项级数，利用比较审敛法只需证明 $\lim_{n \rightarrow \infty}\left( \frac{b_{n}}{a_{n}}/a_{n} \right)$ 存在，或 $\frac{b_{n}}{a_{n}} \leq a_{n}$ .

证明 令 $f(x) = e^{x} - x$ ( $x > 0$ )，则 $f(0) = 1,f'(x) = e^{x} - 1 > 0$ ，

所以 $e^{b_{n}} = e^{a_{n}} - a_{n} > 1$ ， $b_{n} = \ln(e^{a_{n}} - a_{n}) > 0.$ $\sum_{n = 1}^{\infty}\frac{b_{n}}{a_{n}}$ 是正项级数

方法1 证明 $\lim_{n \rightarrow \infty}\left( \frac{b_{n}}{a_{n}}/a_{n} \right)$ 存在.

因为

$$\lim_{n \rightarrow \infty}\left( \frac{b_{n}}{a_{n}}/a_{n} \right) = \lim_{n \rightarrow \infty}\frac{b_{n}}{a_{n}^{2}} = \lim_{n \rightarrow \infty}\frac{\ln\left( e^{a_{n}} - a_{n} \right)}{a_{n}^{2}},$$

由 $\sum_{n = 1}^{\infty}a_{n}$ 收敛知 $\lim_{n \rightarrow \infty}a_{n} = 0$ . 而

$$\lim_{x \rightarrow 0^{+}}\frac{\ln\left( e^{x} - x \right)}{x^{2}} = \lim_{x \rightarrow 0^{+}}\frac{e^{x} - 1}{2x\left( e^{x} - x \right)} = \frac{1}{2},$$

所以 $\lim_{n \rightarrow \infty}\left( \frac{b_{n}}{a_{n}}/a_{n} \right) = \frac{1}{2}$ ，故 $\sum_{n = 1}^{\infty}\frac{b_{n}}{a_{n}}$ 收敛.

方法2 证明 $\frac{b_{n}}{a_{n}} \leq a_{n}$ ，即证 $b_{n} \leq a_{n}^{2}$ .

令 $f(x) = e^{x} - x$ ， $g(x) = e^{x^{2}}$ （ $x \geq 0$ ），则

$$f'(x) = e^{x} - 1,\quad g'(x) = 2xe^{x^{2}},\quad f^{''}(x) = e^{x},\quad g^{''}(x) = (2 + 4x^{2})e^{x^{2}}$$

由于 $f(0) = g(0) = 1$ ， $f'(0) = g'(0) = 0$ ， $f''(x) \leq g''(x)$ ，所以当 $x \geq 0$ 时，有 $f(x) \leq g(x)$ ，从而

$$e^{a_{n}^{2}} \geq e^{a_{n}} - a_{n} = e^{b_{n}} \Rightarrow b_{n} \leq a_{n}^{2}$$

评注 要判断通项为抽象形式的正项级数的敛散性，常用方法有：

$1^{0}$ 比较审敛法. 其比较的标准除了常用的等比级数、 $p$ 级数，还有就是题中所给的已知级数；

$2^{0}$ 用缩项法确定部分和是否有极限;

$3^{0}$ 确定部分和是否有（上）界.

例 12 已知某级数的部分和为 $S_{n} = \frac{1}{2} + \frac{1}{2^{2}} + \frac{2}{2^{3}} + \frac{3}{2^{4}} + \frac{5}{2^{5}} + \frac{8}{2^{6}} + \frac{13}{2^{7}} + \cdots + \frac{a_{n - 1}}{2^{n - 1}} + \frac{a_{n}}{2^{n}}$ ，其中 $a_{n} = a_{n - 1} + a_{n - 2}(n = 3,4,5,\cdots)$ ;

（1）证明此级数收敛；（2）求此级数的和.

分析 （1）级数通项中的分母远较分子增长得快，可考虑用比值审敛法，从而只需计算 $\lim_{n \rightarrow \infty}\frac{a_{n + 1}}{2a_{n}}$ 的值；

（2）可利用通项的关系式得到部分和的关系式求级数和，也可用"缩项法"求部分和的极限.

解 方法1

（1）先证明 $\lim_{x \rightarrow \infty}\frac{a_{n}}{a_{n + 1}}$ 存在.由题设显然 $a_{n} \geq n(n \geq 5)$

$$\begin{aligned}
\left| \frac{a_{n}}{a_{n + 1}} - \frac{a_{n - 1}}{a_{n}} \right| & = \frac{\left| a_{n}^{2} - a_{n + 1}a_{n - 1} \right|}{a_{n + 1}a_{n}} = \frac{\left| a_{n}^{2} - (a_{n} + a_{n - 1})a_{n - 1} \right|}{a_{n + 1}a_{n}} = \frac{\left| a_{n}^{2} - a_{n}a_{n - 1} - a_{n - 1}^{2} \right|}{a_{n + 1}a_{n}} \\
 & = \frac{\left| a_{n}(a_{n} - a_{n - 1}) - a_{n - 1}^{2} \right|}{a_{n + 1}a_{n}} = \frac{\left| a_{n}a_{n - 2} - a_{n - 1}^{2} \right|}{a_{n + 1}a_{n}} = \frac{\left| a_{n - 1}^{2} - a_{n}a_{n - 2} \right|}{a_{n + 1}a_{n}} \\
 & = \frac{\left| a_{n - 1}^{2} - a_{n}a_{n - 2} \right|}{a_{n + 1}a_{n}} = \ldots = \frac{\left| a_{2}^{2} - a_{3}a_{1} \right|}{a_{n + 1}a_{n}} = \frac{|1 - 2 \cdot 1|}{a_{n + 1}a_{n}} \leq \frac{1}{a_{n}^{2}} \leq \frac{1}{n^{2}}(n \geq 5)
\end{aligned}$$

故级数 $\frac{a_{1}}{a_{2}} + \sum_{n = 2}^{\infty}\left( \frac{a_{n}}{a_{n + 1}} - \frac{a_{n - 1}}{a_{n}} \right)$ 收敛，因此其部分和 $\sigma_{n} = \frac{a_{n}}{a_{n + 1}}$ 有极限，

设 $\lim_{n \rightarrow \infty}\frac{a_{n}}{a_{n + 1}} = A$ ，由 $a_{n} = a_{n - 1} + a_{n - 2}$ 有 $\frac{a_{n + 1}}{a_{n}} = 1 + \frac{a_{n - 1}}{a_{n}}$ ，令 $n \rightarrow \infty$ 得 $\frac{1}{A} = 1 + A$ ，解得 $A = \frac{\sqrt{5} - 1}{2}$

所给级数的一般项 $u_{n} = \frac{a_{n}}{2^{n}}$ ，由于 $u_{n} > 0$ ，且

$$\lim_{n \rightarrow \infty}\frac{u_{n + 1}}{u_{n}} = \lim_{n \rightarrow \infty}\left( \frac{a_{n + 1}}{2^{n + 1}}/\frac{a_{n}}{2^{n}} \right) = \lim_{n \rightarrow \infty}\frac{a_{n + 1}}{2a_{n}} = \frac{1}{\sqrt{5} - 1} < 1$$

故原级数 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

（2）由 $u_{n} = \frac{a_{n}}{2^{n}} = \frac{a_{n - 1} + a_{n - 2}}{2^{n}} = \frac{1}{2}u_{n - 1} + \frac{1}{4}u_{n - 2}$ ，得 $\sum_{k = 3}^{n}u_{k} = \frac{1}{2}\sum_{k = 3}^{n}u_{k - 1} + \frac{1}{4}\sum_{k = 3}^{n}u_{k - 2}$

即 $S_{n} - \frac{1}{2} - \frac{1}{2^{2}} = \frac{1}{2}\left( S_{n - 1} - \frac{1}{2} \right) + \frac{1}{4}S_{n - 2}$ ，令 $n \rightarrow \infty$ 得 $S - \frac{3}{4} = \frac{1}{2}\left( S - \frac{1}{2} \right) + \frac{1}{4}S$ ，解得 $S = 2$ ，即级数的和为2.

方法2

$$\begin{aligned}
\frac{u_{n + 1}}{u_{n}} & = \frac{a_{n + 1}}{2^{n + 1}}/\frac{a_{n}}{2^{n}} = \frac{a_{n + 1}}{2a_{n}} = \frac{1}{2}\frac{a_{n} + a_{n - 1}}{a_{n}} = \frac{1}{2}\left( 1 + \frac{a_{n - 1}}{a_{n}} \right) = \frac{1}{2}\left( 1 + \frac{a_{n - 1}}{a_{n - 1} + a_{n - 2}} \right) \\
 & = \frac{1}{2}\left( 1 + \frac{1}{1 + \frac{a_{n - 2}}{a_{n - 1}}} \right) < \frac{1}{2}\left( 1 + \frac{1}{1 + \frac{1}{2}} \right) = \frac{5}{6} < 1,
\end{aligned}$$

所以级数收敛，且有 $\lim_{n \rightarrow \infty}\frac{a_{n}}{2^{n}} = 0$

$$S_{n} = \frac{1}{2} + \frac{1}{2^{2}} + \frac{2}{2^{3}} + \frac{3}{2^{4}} + \frac{5}{2^{5}} + \frac{8}{2^{6}} + \frac{13}{2^{7}} + \ldots + \frac{a_{n - 1}}{2^{n - 1}} + \frac{a_{n}}{2^{n}}$$

$$\frac{1}{2}S_{n} = \frac{1}{2^{2}} + \frac{1}{2^{3}} + \frac{2}{2^{4}} + \frac{3}{2^{5}} + \frac{5}{2^{6}} + \frac{8}{2^{7}} + \frac{13}{2^{8}} + \ldots + \frac{a_{n - 1}}{2^{n}} + \frac{a_{n}}{2^{n + 1}}$$

上面两式相减得

$$\begin{aligned}
 & \frac{1}{2}S_{n} = \frac{1}{2} + \left( \frac{1}{2^{3}} + \frac{1}{2^{4}} + \frac{2}{2^{5}} + \frac{3}{2^{6}} + \frac{5}{2^{7}} + \frac{8}{2^{8}} + \ldots + \frac{a_{n - 2}}{2^{n}} \right) - \frac{a_{n}}{2^{n + 1}} \\
 & \quad\quad S_{n} = 1 + \frac{1}{2}\left( \frac{1}{2} + \frac{1}{2^{2}} + \frac{2}{2^{3}} + \frac{3}{2^{4}} + \frac{5}{2^{5}} + \frac{8}{2^{6}} + \ldots + \frac{a_{n - 2}}{2^{n - 2}} \right) - \frac{a_{n}}{2^{n}} \\
 & \quad\quad = 1 + \frac{1}{2}S_{n} - \frac{1}{2} \cdot \frac{a_{n - 1}}{2^{n - 1}} - \frac{3}{2} \cdot \frac{a_{n}}{2^{n}} \\
 & \quad\quad\frac{1}{2}S_{n} = 1 - \frac{a_{n - 1}}{2^{n}} + \frac{3a_{n}}{2^{n + 1}} \rightarrow 1(n \rightarrow \infty),\text{所以}\lim_{n \rightarrow \infty}S_{n} = 2.
\end{aligned}$$

方法3 $a_{n} = a_{n - 1} + a_{n - 2}$ 所对应的特征方程为 $r^{2} - r - 1 = 0$ ，其特征根为 $r_{1} = \frac{1 + \sqrt{5}}{2}$ ， $r_{2} = \frac{1 - \sqrt{5}}{2}$ ，则 $a_{n} = Ar_{1}^{n} + Br_{2}^{n}$ ，由 $a_{1} = a_{2} = 1$ 得 $A = \frac{1}{\sqrt{5}}$ ， $B = - \frac{1}{\sqrt{5}}$ 。所给级数为

$$\sum_{n = 1}^{\infty}\frac{a_{n}}{2^{n}} = A\sum_{n = 1}^{\infty}\left( \frac{r_{1}}{2} \right)^{n} + B\sum_{n = 1}^{\infty}\left( \frac{r_{2}}{2} \right)^{n}$$

等式右边两级数均为收敛的等比级数，所以原级数收敛，其和为

$$\sum_{n = 1}^{\infty}\frac{a_{n}}{2^{n}} = A \cdot \frac{\frac{r_{1}}{2}}{1 - \frac{r_{1}}{2}} + B \cdot \frac{\frac{r_{2}}{2}}{1 - \frac{r_{2}}{2}} = 2$$

评注 "方法1" 中求级数和的方法必须要有级数收敛为前提，否则不保证部分和极限存在。"方法3"中用特征根法解差分方程问题不属于微积分的范畴.

例13 设 $\sum_{n = 1}^{\infty}a_{n}$ 为正项级数， $a_{n}$ 单调减少，试证 $\sum_{n = 1}^{\infty}a_{n}$ 收敛的充分必要条件是 $\sum_{n = 1}^{\infty}2^{n}a_{2^{n}}$ 收敛.

分析 这里难以判断 $a_{n}$ 与 $2^{n}a_{2^{n}}$ 的大小，直接用比较法有困难。可考察两级数部分和的大小，证明两级数部分和的大小关系仅取决于不同的正常数因子。

证明 设 $\sum_{n = 1}^{\infty}a_{n}$ 与 $\sum_{n = 1}^{\infty}2^{n}a_{2^{n}}$ 的部分和分别为 $S_{n}$ 与 $\sigma_{n}$ . 由于 $a_{n}$ 单调减少且非负, 有

又

$$\begin{aligned}
 & S_{2^{n}} < a_{1} + (a_{2} + a_{3}) + \ldots + (a_{2^{n}} + \ldots + a_{2^{n + 1} - 1}) < a_{1} + 2a_{2} + \ldots + 2^{n}a_{2^{n}} = \sigma_{n} \\
 & S_{2^{n}} = a_{1} + a_{2} + (a_{3} + a_{4}) + \ldots + (a_{2^{n} + 1} + \ldots + a_{2^{n}}) > \frac{1}{2}a_{1} + a_{2} + 2a_{4} + \ldots + 2^{n - 1}a_{2^{n}} \\
 & = \frac{1}{2}(a_{1} + 2a_{2} + 2^{2}a_{4} + \ldots + 2^{n}a_{2^{n}}) = \frac{1}{2}\sigma_{n}
\end{aligned}$$

因此， $S_{2^{n}}$ 有界 $\Leftrightarrow \sigma_{n}$ 有界，而 $S_{n}$ 有界 $\Leftrightarrow S_{2^{n}}$ 有界，故 $S_{n}$ 有界 $\Leftrightarrow \sigma_{n}$ 有界．所以 $\sum_{n = 1}^{\infty}a_{n}$ 收敛的充分必要条件是 $\sum_{n = 1}^{\infty}2^{n}a_{2^{n}}$ 收敛.

评注 证明两正项级数有相同的敛散性最常用的方法是比较审敛法，即证明两级数通项的大小关系仅取决于不同的正常数因子，或两通项之比有非零极限。当两级数通项直接比较有困难时，可考虑其部分和的大小。

例 14 设 $\{ a_{n}\}$ 是实数序列，它满足不等式 $0 \leq a_{k} \leq 100a_{n}$ ，其中 $n \leq k \leq 2n,n = 1,2,\cdots$ 。又级数 $\sum_{n = 0}^{\infty}a_{n}$ 收敛，试证明 $\lim_{n \rightarrow \infty}na_{n} = 0$ .

分析 由级数 $\sum_{n = 0}^{\infty}a_{n}$ 收敛，知 $\lim_{n \rightarrow \infty}(S_{2n} - S_{n}) = \lim_{n \rightarrow \infty}(a_{n} + a_{n + 1} + \cdots + a_{2n - 1}) = 0$ ，所以只需证明有适当的 $k(n \leq k \leq 2n)$ 满足 $ka_{k} \leq A(a_{n} + a_{n + 1} + \cdots + a_{2n - 1})$ （ $A$ 为某个正常数）即可.

解 由于 $0 \leq a_{k} \leq 100a_{n}$ （ $n \leq k \leq 2n,n = 1,2,\cdots$ ），取 $k = 2n$ ，有

$$\begin{matrix}
0 \leq a_{2n} \leq 100a_{n} \\
0 \leq a_{2n} \leq 100a_{n + 1} \\
 \vdots \\
0 \leq a_{2n} \leq 100a_{2n - 1}
\end{matrix}$$

将以上不等式相加，有

$$0 \leq na_{2n} \leq 100(a_{n} + a_{n + 1} + \ldots + a_{2n - 1}),$$

由于级数 $\sum_{n = 0}^{\infty}a_{n}$ 收敛，则有 $\lim_{n \rightarrow \infty}(S_{2n} - S_{n}) = \lim_{n \rightarrow \infty}(a_{n} + a_{n + 1} + \cdots + a_{2n - 1}) = 0$ ，所以 $\lim_{n \rightarrow \infty}(2n)a_{2n} = 0$ 。另一方面，由于

$$0 \leq (2n - 1)a_{2n - 1} \leq 2na_{2n - 1} \leq 200\left( a_{n} + \ldots + a_{2n - 1} \right)$$

这是一系列不等式对 $k = 2n - 1$ 的应用，从而有 $\lim_{n \rightarrow \infty}(2n - 1)a_{2n - 1} = 0.$

这样，对于任何整数 $n$ ，有 $\lim_{n \rightarrow \infty}na_{n} = 0.$ ，从而问题得证

例15 设正项级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，证明：级数 $\sum_{n = 1}^{\infty}(a_{n})^{\frac{n}{n + 1}}$ 也收敛.

分析 由于 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，必有 $a_{n} \rightarrow 0$ ，所以当 $n$ 较大时有 $(a_{n})^{\frac{n}{n + 1}} \geq a_{n}$ ，这不利于直接使用比较法。为此，可将 $\{(a_{n})^{\frac{n}{n + 1}}\}$ 分为两类：一类满足 $(a_{n})^{\frac{n}{n + 1}} < 2a_{n}$ ，余下的为另一类。若能说明余下类对应的级数收敛，问题就得以解决。

解 设集合 $T = \{ n \in \mathbf{N} \mid (a_{n})^{\frac{n}{n + 1}} < 2a_{n}\}$ .

当 $n \notin T$ 时， $(a_{n})^{\frac{n}{n + 1}} \geq 2a_{n}$ ，则 $(a_{n})^{- \frac{1}{n + 1}} \geq 2$ ，进而 $\frac{1}{2} \geq (a_{n})^{\frac{1}{n + 1}}$ ，于是 $\frac{1}{2^{n}} \geq (a_{n})^{\frac{n}{n + 1}}$ .

所给级数

$$\sum_{n = 1}^{\infty}\left( a_{n} \right)^{\frac{n}{n + 1}} = \sum_{n \in T}^{}\left( a_{n} \right)^{\frac{n}{n + 1}} + \sum_{n \notin T}^{}\left( a_{n} \right)^{\frac{n}{n + 1}} \leq \sum_{n = 1}^{\infty}2a_{n} + \sum_{n = 1}^{\infty}\frac{1}{2^{n}}$$

不等式右边两级数均收敛，从而原级数收敛.

评注 注意正项级数任意交换各项的顺序，不改变其敛散性与和. 但这对任意项级数不成立.

例16 设 $a > 1$ ，数列 $\{ p_{n}\}$ 满足 $p_{n} > 0,p_{n + 1} \geq p_{n}$ 。证明：级数 $\sum_{n = 1}^{\infty}\frac{p_{n} - p_{n - 1}}{p_{n}p_{n - 1}^{a}}$ 收敛.

分析 若用比较审敛法，当 $p_{n} \rightarrow \infty$ 时，难以找到相比较的标准。将级数的通项视为两项和，则级数成为交错级数，由莱布尼茨法则可判定其收敛。

解 因为 $p_{n + 1} \geq p_{n} > 0$ ，则 $p_{n} \rightarrow A$ （ $A$ 为正数），或 $p_{n} \rightarrow \infty$ .

若 $p_{n} \rightarrow A$ ，则 $\exists N > 0$ ，当 $n > N$ 时，有 $p_{n} > \frac{A}{2}$ ，从而有

$$0 < \frac{p_{n} - p_{n - 1}}{p_{n}p_{n - 1}^{a}} < \left( \frac{2}{A} \right)^{a + 1}(p_{n} - p_{n - 1})$$

由于级数 $\sum_{n = 1}^{\infty}(p_{n} - p_{n - 1}) = A - p_{0}$ 收敛，所以原级数 $\sum_{n = 1}^{\infty}\frac{p_{n} - p_{n - 1}}{p_{n}p_{n - 1}^{a}}$ 收敛.
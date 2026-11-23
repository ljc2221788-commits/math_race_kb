chars=11687 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=2/14
解不等式 $u + (u - a)^{2} \leq a$ ，可得 $a - 1 \leq u \leq a$ 。因此只要 $a - 1 \leq u_{n} \leq a$ ，就有

$$a - 1 \leq u_{n} \leq u_{n + 1} = u_{n}^{2} + (1 - 2a)u_{n} + a^{2} \leq a$$

因此当 $a - 1 \leq u_{1} = b \leq a$ 时， $\{ u_{n}\}$ 就单增上有界，从而收敛.

18. 证明 首先，由条件有 $0 \leq \frac{x_{n}}{n} < x_{1}(n = 1,2,\cdots)$ ，这样 $\left\{ \frac{x_{n}}{n} \right\}$ 是一个有界序列，设其下确界是 $\alpha$ 。下面说明 $\alpha$ 就是其极值：

任给 $\varepsilon > 0$ ，则存在 $m$ ，使得 $\alpha \leq \frac{x_{m}}{m} < \alpha + \frac{\varepsilon}{2}$ ，对任一自然数 $n$ ，将其表示成 $n = qm + r$ ，其中 $0 \leq r < m$ ，由条件知， $x_{n} = x_{qm + r} \leq qx_{m} + x_{r}$ 。从而有

$$\frac{x_{n}}{n} \leq \frac{qx_{m} + x_{r}}{qm + r} = \frac{x_{m}}{m} \cdot \frac{qm}{qm + r} + \frac{x_{r}}{n}$$

故有（ $n$ 很大时）

$$\alpha - \frac{\varepsilon}{2} < \frac{x_{n}}{n} < \left( \alpha + \frac{\varepsilon}{2} \right) \cdot \frac{qm}{qm + r} + \frac{x_{r}}{n} < \alpha + \frac{\varepsilon}{2} + \frac{x_{r}}{n}$$

在上式中，令 $n \rightarrow \infty$ ，则有 $\alpha - \frac{\varepsilon}{2} \leq \frac{x_{n}}{n} \leq \alpha + \frac{\varepsilon}{2}$ ．由 $\varepsilon$ 的任意性，得 $\lim_{n \rightarrow \infty}\frac{x_{n}}{n} = \alpha$

19. 证明 由 $0 \leq x_{n + 1} \leq x_{1} + \sum_{k = 1}^{\infty}\frac{1}{k^{2}}(n = 1,2,\cdots)$ 知数列 $\{ x_{n}\}$ 有界，从而有下确界。令其下确界是 $s$ 则对任意给定的 $\varepsilon > 0$ ，存在 $N > 0$ ，使 $n \geq N$ 时，有

$$\sum_{k = N}^{\infty}\frac{1}{k^{2}} < \frac{\varepsilon}{2},x_{n} - s > - \frac{\varepsilon}{2},\text{且}x_{n} - s < \frac{\varepsilon}{2}$$

这样对于任意自然数 $p$ ，有

$$\begin{matrix}
 - \frac{\varepsilon}{2} < x_{N + p} - s = (x_{N + p} - x_{N + p - 1}) + \ldots + (x_{N + 1} - x_{N}) + x_{N} - s \\
 < \frac{1}{(N + P - 1)^{2}} + \ldots + \frac{1}{N^{2}} + \frac{\varepsilon}{2} < \varepsilon
\end{matrix}$$

由于 $\varepsilon$ 的任意性，令 $p \rightarrow \infty$ ，则有 $x_{n} \rightarrow s(n \rightarrow \infty)$ ，从而得证.

20. 证明 方法1 由于当 $n > 0$ 且 $1 + x/n > 0$ 时，有

$$\left( 1 + \frac{x}{n} \right)^{n} \leq e^{x},\text{且}\lim_{n \rightarrow \infty}\left( 1 + \frac{x}{n} \right)^{n} = e^{x}$$

令 $S_{n} = \sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n} = \sum_{r = 0}^{n - 1}\left( 1 + \frac{a - r}{n} \right)^{n}$ （ $r = n - s$ ），则

$$S_{n} \leq \sum_{r = 0}^{n - 1}\exp(a - r) < \sum_{r = 0}^{\infty}\exp(a - r) = \frac{e^{a + 1}}{e - 1},\text{所以}\lim_{n \rightarrow \infty}\sup S_{n} \leq \frac{e^{a + 1}}{e - 1}$$

又因为，对于固定的 $k$ 以及 $n > k$ ， $S_{n} > \sum_{r = 0}^{k}\left( 1 + \frac{a - r}{n} \right)^{n}$ ，由①式知，当 $n \rightarrow \infty$ 时右边的极限存在，故

$$\lim_{n \rightarrow \infty}\inf S_{n} \geq \sum_{r = 0}^{k}\exp(a - r)$$

由于 $k$ 是任意的，可得到

$$\lim_{n \rightarrow \infty}\inf S_{n} \geq \sum_{r = 0}^{\infty}\exp(a - r) = \frac{e^{a + 1}}{e - 1}$$

比较②式与③式得 $\lim_{n \rightarrow \infty}S_{n} = \frac{e^{a + 1}}{e - 1}$ ，显然 $1 < \frac{e}{e - 1} < e$ ，故 $e^{a} < \lim_{n \rightarrow \infty}S_{n} < e^{a + 1}$

方法2 因为 $\forall x \in ( - \infty, + \infty)$ ，有 $\mathfrak{e}^{x} \geq 1 + x$ ，所以 $e^{\frac{a + s}{n} - 1} \geq \frac{a + s}{n},e^{a + s - n} \geq \left( \frac{a + s}{n} \right)^{n},$

$$\sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n} \leq e^{a}\left( e^{1 - n} + e^{2 - n} + \ldots + e + e^{0} \right) = e^{a}\frac{e^{- n} - 1}{e^{- 1} - 1}$$

则有

$$\left( \frac{a + n}{n} \right)^{n} < \sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n} \leq e^{a}\frac{e^{- n} - 1}{e^{- 1} - 1}$$

令不等式三边取 $n \rightarrow \infty$ 得

$$e^{a} < \lim_{n \rightarrow \infty}\sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n} \leq \frac{e^{a + 1}}{e - 1} < e^{a + 1}\quad\left( \sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n}\text{单调递增上有界，极限存在} \right)$$

21. 解

$$\begin{aligned}
u_{n} & = \sum_{k = 1}^{n}\left( \frac{1}{3k - 2} + \frac{1}{3k - 1} - \frac{2}{3k} \right) = \sum_{k = 1}^{n}\left( \frac{1}{3k - 2} + \frac{1}{3k - 1} + \frac{1}{3k} - \frac{3}{3k} \right) \\
 & = \sum_{k = 1}^{n}\left( \frac{1}{3k - 2} + \frac{1}{3k - 1} + \frac{1}{3k} \right) - \sum_{k = 1}^{n}\frac{1}{k} = \frac{1}{n + 1} + \frac{1}{n + 2} + \ldots + \frac{1}{3n} = \sum_{k = 1}^{2n}\frac{1}{n + 1} = \sum_{k = 1}^{2n}\frac{1}{1 + \frac{k}{n}}\frac{1}{n}
\end{aligned}$$

所以

$$\lim_{n \rightarrow \infty}u_{n} = \int_{0}^{2}\frac{1}{1 + x}dx = \ln 3$$

22. 解 （1）令 $a_{n} = \frac{1}{n}\sqrt[n]{n(n + 1)(n + 2)\cdots(2n - 1)} = \sqrt[n]{\left( \frac{1}{n} + 1 \right)\left( \frac{2}{n} + 1 \right)\cdots\left( \frac{n - 1}{n} + 1 \right)}$

所以

$$\ln a_{n} = \frac{1}{n}\sum_{k = 1}^{n - 1}\ln\left( 1 + \frac{k}{n} \right) = \lim_{n \rightarrow \infty}\ln a_{n} = \lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n - 1}\ln\left( 1 + \frac{k}{n} \right) = \int_{0}^{1}\ln(1 + x)dx = 2\ln 2 - 1$$

故

$$\lim_{n \rightarrow \infty}\frac{1}{n}\sqrt[n]{n(n + 1)(n + 2)\cdots(2n - 1)} = e^{2\ln 2 - 1} = \frac{4}{e}.$$

（2）方法1 和式 $\sum_{k = 1}^{n}\frac{e^{\frac{k}{n}}}{n + \frac{1}{k}} = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} \cdot \frac{1}{1 + \frac{1}{nk}}$

由于当 $x > 0$ 时， $1 - x < \frac{1}{1 + x} < 1$ ，从而

$$\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}\left( 1 - \frac{1}{nk} \right) < \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} \cdot \frac{1}{1 + \frac{1}{nk}} < \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}$$

由定积分的定义知，不等式右端的极限 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} = \int_{0}^{1}e^{x}dx = e - 1$

不等式左端

$$\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}\left( 1 - \frac{1}{nk} \right) = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} - \frac{1}{n}\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{nk}$$

其中， $0 < \frac{1}{n}\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{nk} \leq \frac{1}{n}\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} \rightarrow 0(n \rightarrow \infty)$ . 因此不等式左端的极限也为 e-1. 由夹逼准则可知原极限为 e-1.

方法2 因为有皮亚诺形余项的泰勒公式 $\frac{1}{1 + x} = 1 + o(1)$ ，其中 $o(1)$ 是 $x \rightarrow 0$ 时的无穷小。因此原和式

$$\sum_{k = 1}^{n}\frac{e^{\frac{k}{n}}}{n + \frac{1}{k}} = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} \cdot \frac{1}{1 + \frac{1}{nk}} = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}(1 + o(1)) = \sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} + o(1)\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n}$$

由于 $\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} \rightarrow e - 1$ ， $o(1) \rightarrow 0(n \rightarrow \infty)$ ，所以 $o(1)\sum_{k = 1}^{n}e^{\frac{k}{n}} \cdot \frac{1}{n} \rightarrow 0(n \rightarrow \infty)$ .于是原极限为 $e - 1$

23. 证明 方法1 以 $(n + 1)$ 乘给定的关系式得

$$(n + 1)x_{n + 1} = nx_{n} + x_{n} - (n + 1)x_{n}^{2} = nx_{n} + x_{n}(1 - (n + 1)x_{n})$$

为了证明 $nx_{n}$ 递增，我们须证 $1 - (n + 1)x_{n} \geq 0$ ，即 $x_{n} \leq \frac{1}{n + 1}$

事实上

$$x_{2} = x_{1}\left( 1 - x_{1} \right) = - \left( x_{1} - \frac{1}{2} \right)^{2} + \frac{1}{4} \leq \frac{1}{4} \leq \frac{1}{3}$$

假设 $x_{n} \leq \frac{1}{n + 1} \leq \frac{1}{2}$ ，则有 $\left( \frac{1}{2} - x_{n} \right)^{2} \geq \left( \frac{1}{2} - \frac{1}{n + 1} \right)^{2}$ ，所以

$$\begin{aligned}
x_{n + 1} & = x_{n}(1 - x_{n}) = - \left( \frac{1}{2} - x_{n} \right)^{2} + \frac{1}{4} \leq - \left( \frac{1}{2} - \frac{1}{n + 1} \right)^{2} + \frac{1}{4} \\
 & = \frac{1}{n + 1}\left( 1 - \frac{1}{n + 1} \right) = \frac{n}{(n + 1)^{2}} \leq \frac{1}{n + 2}
\end{aligned}$$

这样，利用数学归纳法得 $(n + 1)x_{n} \leq 1$ ，进而 $nx_{n} < (n + 1)x_{n + 1} \leq 1$ ，故 $\{ nx_{n}\}$ 单调递增且以1为上界，所以 $\{ nx_{n}\}$ 收敛，设极限为 $a$ ，则有 $0 < nx_{n} < a \leq 1$ 。由式①递推，可得

$$1 \geq (n + 1)x_{n + 1} = 2x_{2} + x_{2}\left( 1 - 3x_{2} \right) + x_{3}\left( 1 - 4x_{3} \right) + \ldots + x_{n}(1 - (n + 1)x_{n})$$

因为 $(n + 1)x_{n + 1} \rightarrow a$ 收敛，所以 $\sum_{n = 2}^{\infty}x_{n}(1 - (n + 1)x_{n})$ 收敛

若 $a \neq 1$ ，则对所有足够大的 $n$ 有

$$(1 - (n + 1)x_{n}) \geq (1 - a)/2,x_{n}(1 - (n + 1)x_{n}) \geq \frac{1 - a}{2}x_{n}$$

由此可得 $\sum_{n = 2}^{\infty}x_{n}$ 收敛. 可是 $nx_{n} \geq x_{1}$ （因为 $\{ nx_{n}\}$ 单增），即 $x_{n} \geq x_{1}\frac{1}{n}$ ，而 $\sum_{n = 2}^{\infty}\frac{1}{n}$ 发散，所以 $\sum_{n = 2}^{\infty}x_{n}$ 发散，矛盾. 所以 $a = 1$ .

方法2 由 $0 < x_{1} < 1$ ， $x_{n + 1} = x_{n}(1 - x_{n})$ ，用归纳法易得 $0 < x_{n} < 1$ ，从而 $0 < \frac{x_{n + 1}}{x_{n}} = 1 - x_{n} < 1 \Rightarrow \{ x_{n}\}$ 单调递减下有界，设 $\lim_{n \rightarrow \infty}x_{n} = A$ ，则有 $A = A(1 - A) \Rightarrow A = 0$ ， $\lim_{n \rightarrow \infty}\frac{1}{1 - x_{n}} = 1$ ：

又

$$\frac{1}{x_{n + 1}} = \frac{1}{x_{n}\left( 1 - x_{n} \right)} = \frac{1}{x_{n}} + \frac{1}{1 - x_{n}} = \sum_{k = 1}^{n}\frac{1}{1 - x_{k}} + \frac{1}{x_{1}}$$

$$\frac{1}{nx_{n + 1}} = \frac{1}{n}\sum_{k = 1}^{n}\frac{1}{1 - x_{k}} + \frac{1}{nx_{1}}$$

两边取极限有 $\lim_{n \rightarrow \infty}\frac{1}{nx_{n + 1}} = \lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}\frac{1}{1 - x_{k}} + \lim_{n \rightarrow \infty}\frac{1}{nx_{1}} = 1$ （ $\lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}\frac{1}{1 - x_{k}} = 1$ ，所以 $\lim_{n \rightarrow \infty}nx_{n} = 1$

24. 解 将展开式 $(2 + \sqrt{3})^{n} = \sum_{k = 0}^{n}C_{n}^{k}(\sqrt{3})^{k}2^{n - k}$ 分成 $k$ 为偶数项的和 $A_{n}$ 及 $k$ 为奇数项的和 $B_{n}$ 两部分，即

$$(2 + \sqrt{3})^{n} = A_{n} + B_{n}$$

显见 $(2 - \sqrt{3})^{n} = A_{n} - B_{n}$ ，由于 $0 < 2 - \sqrt{3} < 1$ ，则 $A_{n} > B_{n}$ ，且 $A_{n} - B_{n} \rightarrow 0$ ， $(n \rightarrow \infty)$ 。注意 $C_{n}^{k}$ 为整数，故 $A_{n} > 1$ 且为整数，因此 $B_{n}/A_{n} \rightarrow 1$ ， $(n \rightarrow \infty)$ 。因为 $A_{n}$ 为整数，所以 $B_{n}$ 随着 $n$ 的增大也与整数相差很小，即 $\{ B_{n}\} = B_{n} - \lbrack B_{n}\rbrack \rightarrow 1$ ， $(n \rightarrow \infty)$ 。由此得

$$\{(2 + \sqrt{3})^{n}\} = \left\{ A_{n} + B_{n} \right\} = \left( A_{n} + B_{n} \right) - \left\lbrack A_{n} + B_{n} \right\rbrack = B_{n} - \left\lbrack B_{n} \right\rbrack \rightarrow 1.(n \rightarrow \infty)$$

25. 证明 给定 $\varepsilon > 0$ ，选取 $\delta$ 使得对于所有满足 $0 < x < \delta$ 的 $x$ 有

\$\$ \\left\| \\frac {1}{x} \[ f (x) - f (x / 2) \] \\right\| \< \\frac {1}{2} \\varepsilon , \\text {即} \\left\| f (x) - f (x / 2) \\right\| \< \\frac {1}{2} \\varepsilon x\\tag{①} \$\$

现在固定 $y,0 < y < \delta$ ，则

$$f(y) = \left\lbrack f(y) - f\left( \frac{y}{2} \right) \right\rbrack + \left\lbrack f\left( \frac{y}{2} \right) - f\left( \frac{y}{4} \right) \right\rbrack + \ldots + \left\lbrack f\left( \frac{y}{2^{n - 1}} \right) - f\left( \frac{y}{2^{n}} \right) \right\rbrack + f\left( \frac{y}{2^{n}} \right)$$

所以

$$|f(y)| \leq \sum_{i = 1}^{n}\left| f\left( \frac{y}{2^{i - 1}} \right) - f\left( \frac{y}{2^{i}} \right) \right| + \left| f\left( \frac{y}{2^{n}} \right) \right| \leq \sum_{i = 1}^{n}\frac{y}{2^{i}}\varepsilon + \left| f\left( \frac{y}{2^{n}} \right) \right| = y\varepsilon\left( 1 - \frac{1}{2^{n}} \right) + \left| f\left( \frac{y}{2^{n}} \right) \right|$$

此处用到了①式.

因为 $\lim_{x \rightarrow 0}f(x) = 0$ ，上式两边令 $n \rightarrow \infty$ ，有 $|f(y)/y| \leq \varepsilon$ .于是证明了：对 $\forall\varepsilon > 0$ ，存在一个 $\delta > 0$ 使得当 $0 < y < \delta$ 时有 $|f(y)/y| \leq \varepsilon$ .由定义知，这就是 $f(x) = o(x)$

26. 解 先证明 $D = \{(x,y)| - 1 \leq y \leq 1, - 1 - \sqrt{1 - y^{2}} \leq x \leq 1 + \sqrt{1 - y^{2}}\}$ .

设 $\lim_{n \rightarrow \infty}a_{n} = r$ ，则 r 满足方程 $r = (r^{2} + y^{2})/2$ ，它是一元二次方程 $r^{2} - 2r + y^{2} = 0$ 的根.

由根的判别式可知 $4 - 4y^{2} \geq 0$ ，即 $|y| \leq 1$ 。此时一元二次方程的两个根为 $1 \pm \sqrt{1 - y^{2}}$ ，它们是非负的。显然，如果 $a_{0} = - x$ 与 $a_{0} = x$ 所得的数列 $\{ a_{n},n \geq 1\}$ 是相同的，那么可见收敛区域关于 $y$ 轴对称。因此只需讨论收敛区域中 $x \geq 0$ 部分。

若有某个 $a_{n} \leq r_{0}$ ，其中 $r_{0} = 1 \pm \sqrt{1 - y^{2}}$ ，则 $a_{n + 1} = \frac{a_{n}^{2} + y^{2}}{2} \leq \frac{r_{0}^{2} + y^{2}}{2} = r_{0}$

同理若有某个 $a_{n} > r_{0}$ ，则 $a_{n + 1} > r_{0}$

如果 $a_{n}$ 位于区间 $\left\lbrack 1 - \sqrt{1 - y^{2}},1 + \sqrt{1 - y^{2}} \right\rbrack$ 上，则 $a_{n}^{2} - 2a_{n} + y^{2} \leq 0$ 。于是

$$a_{n + 1} - a_{n} = \frac{a_{n}^{2} - 2a_{n} + y^{2}}{2} \leq 0$$

从而 $\{ a_{n}\}$ 单调减少有下界，该数列收敛.

如果 $a_{n}$ 位于区间 $\left\lbrack 1 - \sqrt{1 - y^{2}},1 + \sqrt{1 - y^{2}} \right\rbrack$ 之外，则 $a_{n}^{2} - 2a_{n} + y^{2} > 0$ ，此时 $a_{n + 1} > a_{n}$ . 由此可以看到，
chars=11549 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=3/11
若 $p_{n} \rightarrow \infty$ ，则原级数 $= \sum_{n = 1}^{\infty}\left( \frac{1}{p_{n - 1}^{a}} - \frac{p_{n - 1}}{p_{n}} \cdot \frac{1}{p_{n - 1}^{a}} \right)$ .

考虑交错级数 $\frac{1}{p_{0}^{a}} - \frac{p_{0}}{p_{1}} \cdot \frac{1}{p_{0}^{a}} + \frac{1}{p_{1}^{a}} - \frac{p_{1}}{p_{2}} \cdot \frac{1}{p_{1}^{a}} + \cdots + \frac{1}{p_{n - 1}^{a}} - \frac{p_{n - 1}}{p_{n}} \cdot \frac{1}{p_{n - 1}^{a}} + \cdots$

(\*)

因 $\left( \frac{p_{n - 1}}{p_{n}} \cdot \frac{1}{p_{n - 1}^{a}}/\frac{1}{p_{n}^{a}} \right) = \left( \frac{p_{n - 1}}{p_{n}} \right)^{1 - a} > 1,$ 则 $\frac{p_{n - 1}}{p_{n}} \cdot \frac{1}{p_{n - 1}^{a}} \geq \frac{1}{p_{n}^{a}}$ ，并有 $\frac{1}{p_{n - 1}^{a}} \geq \frac{p_{n - 1}}{p_{n}} \cdot \frac{1}{p_{n - 1}^{a}}.$

这说明级数（*）的一般项是单减的. 又因* $\lim_{n \rightarrow \infty}\frac{1}{p_{n - 1}^{a}} = 0,\lim_{n \rightarrow \infty}\frac{p_{n - 1}}{p_{n}} \cdot \frac{1}{p_{n - 1}^{a}} = 0$ *，根据莱布尼茨判别法知交错级数（*）收敛，故原级数收敛.

评注 这里用到了"收敛级数任意添加括号也收敛"的法则，但去括号却不能保持收敛性.

例 17 设 $u_{n} > 0$ ，且 $S_{n} = u_{1} + u_{2} + \cdots + u_{n}$ ，证明：

（1）当 $\alpha > 1$ 时，级数 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}}$ 收敛；

（2）当 $\alpha \leq 1$ ，且 $S_{n} \rightarrow \infty(n \rightarrow \infty)$ 时，级数 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}}$ 发散.

分析 （1）用比较审敛法或部分和数列有界来证明. 为构造收敛的强级数，可利用等式 $u_{n} = S_{n} - S_{n - 1}$ 来减少通项中的变元个数，以利寻找相等或不等关系.

（2）先考虑 $\alpha = 1$ 的情况，证明级数发散；再用比较审敛法得到 $\alpha < 1$ 也发散.

证明 方法1

（1） $u_{n} > 0$ ，故 $\{ S_{n}\}$ 单调增加. 则 $S_{n} \rightarrow A$ （有限正数）或 $S_{n} \rightarrow \infty(n \rightarrow \infty)$ .

当 $\alpha > 1$ 时，对函数 $x^{1 - \alpha}$ 在区间 $\lbrack S_{n - 1},S_{n}\rbrack$ 上用拉格朗日中值定理，有

$$S_{n}^{1 - \alpha} - S_{n - 1}^{1 - \alpha} = (1 - \alpha)\xi^{- \alpha}(S_{n} - S_{n - 1}),(S_{n - 1} < \xi < S_{n})$$

即有

$$\frac{1}{S_{n - 1}^{\alpha - 1}} - \frac{1}{S_{n}^{\alpha - 1}} = (\alpha - 1)\frac{u_{n}}{\xi^{\alpha}} > (\alpha - 1)\frac{u_{n}}{S_{n}^{\alpha}}$$

而级数 $\sum_{n = 2}^{\infty}\left( \frac{1}{S_{n}^{\alpha - 1}} - \frac{1}{S_{n - 1}^{\alpha - 1}} \right) = \lim_{n \rightarrow \infty}\left( \frac{1}{S_{n}^{\alpha - 1}} - \frac{1}{u_{1}^{\alpha - 1}} \right)$ 收敛，由比较审敛法知，级数 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}}$ 收敛.

(2) 当 $\alpha = 1$ 时，由于

$$\sum_{k = n + 1}^{n + p}\frac{u_{k}}{S_{k}} \geq \frac{1}{S_{n + p}}\sum_{k = n + 1}^{n + p}u_{k} = \frac{S_{n + p} - S_{n}}{S_{n + p}} = 1 - \frac{S_{n}}{S_{n + p}}$$

因为 $S_{n} \rightarrow \infty(n \rightarrow \infty)$ ，故对任意的 $n$ ，当 $p$ 充分大时，有 $\frac{S_{n}}{S_{n + p}} < \frac{1}{2}$ ，于是

$$\sum_{k = n + 1}^{n + p}\frac{u_{k}}{S_{k}} > 1 - \frac{1}{2} = \frac{1}{2},$$

由柯西收敛准则知 $\sum_{n = 1}^{n}\frac{u_{n}}{S_{n}}$ 发散.

当 $\alpha < 1$ 时， $\frac{u_{n}}{S_{n}^{\alpha}} \geq \frac{u_{n}}{S_{n}}$ ，由 $\sum_{n = 1}^{n}\frac{u_{n}}{S_{n}}$ 发散及比较审敛法，知 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}}$ 发散.

综上，当 $\alpha \leq 1$ 且 $S_{n} \rightarrow \infty(n \rightarrow \infty)$ 时，级数 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}}$ 发散.

方法2 因为 $\forall x \in \lbrack S_{n - 1},S_{n}\rbrack$ ，所以有 $\frac{1}{S_{n}^{\alpha}} \leq \frac{1}{x^{\alpha}} \leq \frac{1}{S_{n - 1}^{\alpha}}$

（1）当 $\alpha > 1$ 时，由 $\frac{1}{S_{n}^{\alpha}} \leq \frac{1}{x^{\alpha}}$ ，得

$$\frac{u_{n}}{S_{n}^{\alpha}} = \frac{S_{n} - S_{n - 1}}{S_{n}^{\alpha}} = \int_{S_{n - 1}}^{S_{n}}\frac{dx}{S_{n}^{\alpha}} \leq \int_{S_{n - 1}}^{S_{n}}\frac{dx}{x^{\alpha}} \Rightarrow \sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}} \leq \int_{u_{1}}^{+ \infty}\frac{dx}{x^{\alpha}}$$

由于积分 $\int_{u_{1}}^{+ \infty}\frac{dx}{x^{\alpha}}$ 收敛，则级数 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}}$ 的部分和数列有界从而收敛.

（2）当 $\alpha \leq 1$ 时，由 $\frac{1}{x^{\alpha}} \leq \frac{1}{S_{n - 1}^{\alpha}}$ 及 $S_{n} \rightarrow \infty(n \rightarrow \infty)$ ，得

$$\frac{u_{n}}{S_{n - 1}^{\alpha}} = \frac{S_{n} - S_{n - 1}}{S_{n - 1}^{\alpha}} = \int_{S_{n - 1}}^{S_{n}}\frac{dx}{S_{n - 1}^{\alpha}} \geq \int_{S_{n - 1}}^{S_{n}}\frac{dx}{x^{\alpha}} \Rightarrow \sum_{n = 2}^{\infty}\frac{u_{n}}{S_{n - 1}^{\alpha}} \geq \int_{u_{1}}^{+ \infty}\frac{dx}{x^{\alpha}}$$

由于积分 $\int_{u_{1}}^{+ \infty}\frac{dx}{x^{\alpha}}$ 发散到 $+ \infty$ ，则级数 $\sum_{n = 2}^{\infty}\frac{u_{n}}{S_{n - 1}^{\alpha}}$ 发散.

若 $\lim_{n \rightarrow \infty}\frac{S_{n - 1}}{S_{n}} = 1$ ，则 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}}$ 与 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n - 1}^{\alpha}}$ 有相同的敛散性，因而级数 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}}$ 发散；

若 $\lim_{n \rightarrow \infty}\frac{S_{n - 1}}{S_{n}} \neq 1$ ，则 $\lim_{n \rightarrow \infty}\frac{u_{n}}{S_{n}} \neq 0 \Rightarrow \lim_{n \rightarrow \infty}\frac{u_{n}}{S_{n}^{\alpha}} \neq 0$ ，从而得级数 $\sum_{n = 1}^{\infty}\frac{u_{n}}{S_{n}^{\alpha}}$ 也发散.

评注 当一个级数的通项中同时出现 $u_{n}$ 与 $S_{n} = u_{1} + u_{2} + \cdots + u_{n}$ 时，常利用关系式 $u_{n} = S_{n} - S_{n - 1}$ 来统一符号，以利于进一步简化.

例 18 证明：若正项级数 $\sum_{n = 1}^{\infty}\frac{1}{p_{n}}$ 收敛，则级数 $\sum_{n = 1}^{\infty}\frac{n^{2}}{(p_{1} + p_{2} + \cdots + p_{n})^{2}}p_{n}$ 收敛.

分析 用比较审敛法难以找到有效的比较标准，考虑其部分和的有界性。为便于部分和的化简，可令 $q_{n} = p_{1} + p_{2} + \ldots + p_{n}$ ，则 $p_{n} = q_{n} - q_{n - 1}$ ，将部分和适当的变形有利于找出其上界。

解 令 $q_{n} = p_{1} + p_{2} + \ldots + p_{n}(q_{0} = 0)$ ，由级数 $\sum_{n = 1}^{\infty}\frac{1}{p_{n}}$ 收敛，设 $\sum_{n = 1}^{\infty}\frac{1}{p_{n}} = T$ ，则所讨论级数的部分和

$$\begin{aligned}
S_{N} & = \sum_{n = 1}^{N}\frac{n^{2}}{\left( p_{1} + p_{2} + \cdots + p_{n} \right)^{2}}p_{n} = \sum_{n = 1}^{N}\frac{n^{2}}{q_{n}^{2}}(q_{n} - q_{n - 1}) \\
 & \leq \frac{1}{p_{1}} + \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}q_{n - 1}}(q_{n} - q_{n - 1}) = \frac{1}{p_{1}} + \sum_{n = 2}^{N}\frac{n^{2}}{q_{n - 1}} - \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}} \\
 & = \frac{1}{p_{1}} + \sum_{n = 1}^{N}\frac{(n + 1)^{2}}{q_{n}} - \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}} \leq \frac{5}{p_{1}} + \sum_{n = 2}^{N}\frac{2n}{q_{n}} + \sum_{n = 2}^{N}\frac{1}{q_{n}}
\end{aligned}$$

由柯西不等式，得

$$\left( \sum_{n = 2}^{N}\frac{n}{q_{n}} \right)^{2} \leq \left( \sum_{n = 2}^{N}\frac{n^{2}}{q_{n}^{2}}p_{n} \right)\left( \sum_{n = 2}^{N}\frac{1}{p_{n}} \right)$$

因而 $S_{N} \leq \frac{5}{p_{1}} + 2\sqrt{S_{N}T} + T$ ，得 $\sqrt{S_{N}} \leq \sqrt{T} + \sqrt{2T + \frac{5}{p_{1}}}$ 。级数部分和有上界，收敛。

例19 证明当 $p \geq 1$ 时， $\sum_{n = 1}^{\infty}\frac{1}{(n + 1)\sqrt[p]{n}} < p$ .

分析 将级数的通项作适当的放大，得到能求出其和为 p 的级数.

$$u_{n} = \frac{1}{(n + 1)\sqrt[p]{n}} = n^{1 - \frac{1}{p}}\frac{1}{n(n + 1)} = n^{(p - 1)/p}\left( \frac{1}{n} - \frac{1}{n + 1} \right) = n^{(p - 1)/p}\left( \left( \frac{1}{\sqrt[p]{n}} \right)^{p} - \left( \frac{1}{\sqrt[p]{n + 1}} \right)^{p} \right)$$

由拉格朗日中值公式 $b^{p} - a^{p} = p\xi^{p - 1}(b - a)$ （ $\xi$ 在 $a$ 与 $b$ 之间），

$$u_{n} = n^{(p - 1)/p}p\xi^{p - 1}\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right)\quad\quad\left( \xi \in \left( \frac{1}{\sqrt[p]{n + 1}},\frac{1}{\sqrt[p]{n}} \right) \right)$$

$$\begin{matrix}
 = n^{(p - 1)/p}p\left( \frac{1}{\sqrt[p]{n + \theta}} \right)^{p - 1}\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right)(0 < \theta < 1) \\
 = \left( \frac{n}{n + \theta} \right)^{(p - 1)/p}p\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right) < p\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right) \\
\sum_{n = 1}^{\infty}\frac{1}{(n + 1)\sqrt[p]{n}} < p\sum_{n = 1}^{\infty}\left( \frac{1}{\sqrt[p]{n}} - \frac{1}{\sqrt[p]{n + 1}} \right) = p\lim_{n \rightarrow \infty}\left( 1 - \frac{1}{\sqrt[p]{n + 1}} \right) = p
\end{matrix}$$

故

例 20 设 $\sum_{n = 0}^{\infty}a_{n}$ 是收敛的正项级数，证明存在正数 $c_{0},c_{1},\cdots$ ，使得 $\lim_{n \rightarrow \infty}c_{n} = \infty$ ，并且级数 $\sum_{n = 0}^{\infty}c_{n}a_{n}$ 也是收敛的.

分析 由于 $\sum_{n = 0}^{\infty}a_{n}$ 收敛 $\Leftrightarrow$ 余项 $R_{n} = \sum_{k = n}^{\infty}a_{k} \rightarrow 0(n \rightarrow \infty)$ ，所以必存在正整数递增数列 $\{ N_{k}\}$ ，满足 $\sum_{n = N_{k}}^{\infty}a_{n} < \frac{1}{k^{3}}$ ，从而取 $c_{n} = \left\{ \begin{matrix}
1, & n < N_{1} \\
k, & N_{k} \leq n < N_{k + 1}
\end{matrix} \right.\$ 即可.

证明 由于 $\sum_{n = 0}^{\infty}a_{n}$ 收敛，则余项 $R_{n} = \sum_{k = n}^{\infty}a_{k} \rightarrow 0(n \rightarrow \infty)$ ，所以必存在正整数递增数列 $\{ N_{k}\}$ ，满足 $\sum_{n = N_{k}}^{\infty}a_{n} < \frac{1}{k^{3}}$ ，令

$$c_{n} = \left\{ \begin{matrix}
1, & n < N_{1} \\
k, & N_{k} \leq n < N_{k + 1}
\end{matrix} \right.\ $$

于是 $\lim_{n \rightarrow \infty}c_{n} = \infty$ ，且

$$\sum_{n = 0}^{\infty}c_{n}a_{n} \leq \sum_{n = 0}^{N_{1} - 1}a_{n} + \sum_{k = 1}^{\infty}k\sum_{n = N_{k}}^{N_{k + 1}}a_{n} \leq \sum_{n = 0}^{N_{1} - 1}a_{n} + \sum_{k = 1}^{\infty}\frac{k}{k^{3}} \leq \sum_{n = 0}^{N_{1} - 1}a_{n} + \sum_{k = 1}^{\infty}\frac{1}{k^{2}}$$

由于级数 $\sum_{k = 1}^{\infty}\frac{1}{k^{2}}$ 收敛，所以 $\sum_{n = 0}^{\infty}c_{n}a_{n}$ 的任一部分和均有上界，即级数是收敛的.

例21 固定一个整数 $b \geq 2$ 。令 $f(1) = 1,f(2) = 2$ 并且对每一个 $n \geq 3$ 定义 $f(n) = nf(d)$ ，其中 $d$ 是 $b$ 进制中 $n$ 的位数。试问对于怎样的 $b$ 值，级数 $\sum_{n = 0}^{\infty}\frac{1}{f(n)}$ 收敛？

分析 这是一个正项级数. 由于无法确定其通项的具体形式, 所以考虑用比较审敛法. 为利用题设条件找到比较标准, 需将级数的通项按 $b$ 进制相邻两位数的间隔区间 $\lbrack b^{d - 1},b^{d})(d = 1,2,\cdots)$ 从小到大分段加括号来讨论.

解 注意 $\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{f(n)} = \frac{1}{f(d)}\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{n}$ ，由于 $\sum_{n = A}^{B}\frac{1}{n} > \int_{A}^{B}\frac{dt}{t} = \ln\left( \frac{B}{A} \right)$ ，则有

$$\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{f(n)} > \frac{\ln b}{f(d)}.$$

对所有 $d \geq 1$ 求和，得到

$$\sum_{n \geq 1}^{}\frac{1}{f(n)} = \sum_{d \geq 1}^{}{\sum_{b^{d - 1} \leq n < b^{d}}^{}\frac{1}{f(n)}} > \ln b\sum_{d \geq 1}^{}\frac{1}{f(d)}$$

由于 $\ln 3 > 1$ ，这最后的不等式对于 $b \geq 3$ 是无意义的，除非 $\sum_{n \geq 1}^{}\frac{1}{f(n)}$ 发散.

对于 $b = 2$ ，我们注意，当 $d \geq 2$ 时

$$\sum_{2^{d - 1} \leq n < 2^{d}}^{}\frac{1}{n} = \frac{1}{2^{d - 1}} + \frac{1}{2^{d - 1} + 1} + \ldots + \frac{1}{2^{d} - 1} \leq \frac{2^{d - 2}}{2^{d - 1}} + \frac{2^{d - 2}}{2^{d - 1} + 2^{d - 2}} = \frac{1}{2} + \frac{1}{3} = \frac{5}{6}$$

因而 $\sum_{2^{d - 1} \leq n < 2^{d}}^{}\frac{1}{f(n)} = \frac{1}{f(d)}\sum_{2^{d - 1} \leq n < 2^{d}}^{}\frac{1}{n} \leq \frac{5}{6} \cdot \frac{1}{f(n)}.$

令 $a_{1} = 4$ ，并且对 $k = 1,2,3,\cdots$ 令 $a_{k + 1} = 2^{a_{k} - 1}$ ，由归纳法即得

$$\sum_{a_{k} \leq n < a_{k + 1}}^{}\frac{1}{f(n)} \leq \left( \frac{5}{6} \right)^{k} \cdot \frac{1}{f(d)} \leq \left( \frac{5}{6} \right)^{k} \cdot \frac{1}{f(3)}$$

这导致 $\sum_{n \geq 4}^{}\frac{1}{f(n)} \leq \sum_{n \geq 1}^{}\left( \frac{5}{6} \right)^{k} \cdot \frac{1}{f(3)} = \frac{5}{f(3)}$ ，所以级数收敛.

评注 证明中用到了对级数添加括号的方法，注意正项级数任意添加（或去掉）括号，不改变其敛散性与和。但这对任意项级数不成立。

例22 设 $B(n)$ 为正整数 $n$ 的二进制表达式中1的数目. 例如 $B(6) = B(110_{2}) = 2$ , 而 $B(15) = B(1111_{2}) = 4$ . 判定 $\exp\left( \sum_{n = 1}^{\infty}\frac{B(n)}{n(n + 1)} \right)$ 是否为一个有理数.

分析 若能算出级数 $\sum_{n = 1}^{\infty}\frac{B(n)}{n(n + 1)}$ 的和, 问题则自然解决. 要求出级数的和必须要知道 $B(n)$ 与 $n$ 的关系或者 $B(n)$ 的递推式.

解 首先证明级数是收敛的.

如果在二进制表示中 n 共有 d 位，那么 $2^{d - 1} \leq n$ ，因而 $B(n) \leq d \leq 1 + \ln_{2}n$ ，由比较审敛法知，级数 $\sum_{n = 1}^{\infty}\frac{B(n)}{n(n + 1)}$ 收敛.

下面用两种方法来计算级数的和:

方法 1 每个 n 都可以唯一的表示为 $n_{0} + 2n_{1} + 2^{2}n_{2} + \cdots$ ，其中 $n_{i} \in \{ 0,1\}$ 。（除了有限多个 i 以外， $n_{i} = 0$ ）.

由于 $1 + 2 + 2^{2} + \cdots + 2^{i - 1} = 2^{i} - 1$ ，可知，当且仅当 n 具有 $k + 2^{i} + 2^{i + 1}j$ 的形状时， $n_{i} = 1$ （这里 k 是 $\{ 0,1,2,\cdots,2^{i} - 1\}$ 中的某个数，而 $j \in \{ 0,1,2,\cdots\}$ ）

于是

$$\begin{matrix}
S = \sum_{n = 1}^{\infty}\frac{1}{n(n + 1)}\sum_{i = 1}^{\infty}n_{i} = \sum_{i = 0}^{\infty}{\sum_{j = 0}^{\infty}{\sum_{k = 0}^{2^{i} - 1}\frac{1}{(k + 2^{i} + 2^{i + 1}j)(1 + k + 2^{i} + 2^{i + 1}j)}}} \\
 = \sum_{i = 0}^{\infty}{\sum_{j = 0}^{\infty}\left( \frac{1}{2^{i}(1 + 2j)} - \frac{1}{2^{i}(2 + 2j)} \right)} = \sum_{i = 0}^{\infty}\frac{1}{2^{i}}\sum_{j = 1}^{\infty}( - 1)^{j - 1}\frac{1}{j}
\end{matrix}$$
chars=11640 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=4/11
由于 $1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots = \ln 2$ ，所以 $S = \ln 2\sum_{i = 0}^{\infty}\frac{1}{2^{i}} = 2\ln 2 = \ln 4$ ，故 $e^{s} = 4$ 是有理数.

方法2 由于 $B(2m) = B(m)$ ， $B(2m + 1) = 1 + B(2m) = 1 + B(m)$ ，于是

$$\begin{matrix}
S = \sum_{n = 1}^{\infty}\frac{B(n)}{n(n + 1)} = \sum_{m = 0}^{\infty}\frac{B(2m + 1)}{(2m + 1)(2m + 2)} + \sum_{m = 1}^{\infty}\frac{B(2m)}{2m(2m + 1)} \\
 = \sum_{m = 0}^{\infty}\frac{1 + B(m)}{(2m + 1)(2m + 2)} + \sum_{m = 1}^{\infty}\frac{B(m)}{2m(2m + 1)} \\
 = \sum_{m = 0}^{\infty}\frac{1}{(2m + 1)(2m + 2)} + \sum_{m = 1}^{\infty}B(m)\left( \frac{1}{2m(2m + 1)} + \frac{1}{(2m + 1)(2m + 2)} \right) \\
 = \ln 2 + \frac{1}{2}\sum_{m = 1}^{\infty}\frac{B(m)}{m(m + 1)} = \ln 2 + \frac{1}{2}S
\end{matrix}$$

所以 $S = \ln 4$ ， $e^{s} = 4$ 是有理数.

评注 方法2中的计算必须要有级数收敛为前提，所以先证明级数收敛是必要的.

例 23 证明：任意正有理数必为调和级数中有限项之和.

分析 对于正有理数 $\frac{A}{B}$ ，必有 $\sum_{k = 1}^{n_{0}}\frac{1}{k} \leq \frac{A}{B} < \sum_{k = 1}^{n_{0} + 1}\frac{1}{k}$ （ $n_{0}$ 为某自然数），若等号成立，则得证。否则 $\frac{C}{D} = \frac{A}{B} - \sum_{k = 1}^{n_{0}}\frac{1}{k}$ 是一个真分数，必有 $\frac{1}{n_{1} + 1} \leq \frac{C}{D} < \frac{1}{n_{1}}$ ，再令 $\frac{E}{F} = \frac{C}{D} - \frac{1}{n_{1} + 1}$ ，...。以此类推，能说明到某一步真分数的分子为 1 即可。

解 设 $\frac{A}{B} \in \mathbf{Q}_{+}$ （正有理数），而 $A,B \in \mathbf{N}$ 且 $B \neq 0$ 。若 $\frac{A}{B} > 1$ ，由于调和级数 $\sum_{k = 1}^{\infty}\frac{1}{k}$ 是发散于 $+ \infty$ ，必存在唯一的 $n_{0} \in \mathbf{N}_{+}$ （ $\mathbf{N}_{+}$ 为不含 0 的自然数集），使得

$$\sum_{k = 1}^{n_{0}}\frac{1}{k} \leq \frac{A}{B} < \sum_{k = 1}^{n_{0} + 1}\frac{1}{k}.$$

（1）若式①中等号成立，则命题已经得证，即 $\frac{A}{B} = \sum_{k = 1}^{n_{0}}\frac{1}{k}$ 。否则令 $\frac{C}{D} = \frac{A}{B} - \sum_{k = 1}^{n_{0}}\frac{1}{k}$ ，于是 $0 < \frac{C}{D} < \frac{1}{n_{0} + 1}$ ， $\frac{C}{D}$ 是一个真分数，此时必存在唯一的 $n_{1} \in \mathbf{N}_{+}$ 使得

$$\frac{1}{n_{1} + 1} \leq \frac{C}{D} < \frac{1}{n_{1}}$$

（2）若式②中等号成立，则命题已经得证，即 $\frac{A}{B} = \frac{1}{n_{1} + 1} + \sum_{k = 1}^{n_{0}}\frac{1}{k}.$ 否则有

$$\frac{1}{n_{1} + 1} < \frac{C}{D} < \frac{1}{n_{1}}$$

再令 $\frac{E}{F} = \frac{C}{D} - \frac{1}{n_{1} + 1} > 0$ ，因为 $\frac{C}{D} < \frac{1}{n_{1}}$ ，所以 $0 < C(n_{1} + 1) - D < C.$

$$\frac{E}{F} = \frac{C(n_{1} + 1) - D}{D(n_{1} + 1)} < \frac{C}{D(n_{1} + 1)} < \frac{1}{n_{1}(n_{1} + 1)},$$

所以 $\frac{E}{F}$ 也是一个分数，此时又存在唯一的 $n_{2} \in \mathbf{N}_{+}$ ，使得

$$\frac{1}{n_{2} + 1} \leq \frac{E}{F} < \frac{1}{n_{2}}$$

（3）同上考虑，若式③中等号成立，则命题已经得证，且有

$$\frac{A}{B} = \frac{1}{n_{2} + 1} + \frac{1}{n_{1} + 1} + \sum_{k = 1}^{n_{0}}\frac{1}{k}$$

否则按以上方法继续进行，如此下去有

$$\frac{C}{D} > \frac{E}{F} > \ldots,\text{且}C > E > \ldots$$

所以上述分数的分子经有限步后减少为 1，命题得证.

## 2. 任意项级数

任意项级数敛散性的判定常按以下步骤进行:

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId129.jpg){width="6.0in" height="4.644786745406824in"}

例24 讨论级数的 $\sum_{n = 1}^{\infty}a^{n}\cos n\theta$ 的敛散性，并求级数的和.

分析 这是任意项级数，其敛散性可按上面提供的方法判别。本级数求和有两种方法：一是化简部分和求极限；二是用欧拉公式将三角函数转化为指数函数，利用等比级数求和公式。

解 当 $|a| \geq 1$ 时，级数的通项不趋于0，级数发散.

当 $|a| < 1$ 时，因为 $|a^{n}\cos n\theta| \leq |a|^{n}$ ，且级数 $\sum_{n = 1}^{\infty}|a|^{n}$ 收敛，所以原级数绝对收敛.

下面求级数的和:

方法1 当 $|a| < 1$ 时，记部分和为 $S_{n} = \sum_{k = 1}^{n}a^{k}\cos k\theta$ ，则

$$\begin{aligned}
2a\cos\theta S_{n} & = \sum_{k = 1}^{n}2a^{k + 1}\cos\theta\cos k\theta = \sum_{k = 1}^{n}a^{k + 1}\lbrack\cos(k + 1)\theta + \cos(k - 1)\theta\rbrack \\
 & = \lbrack a^{n + 1}\cos(n + 1)\theta + S_{n} - a\cos\theta\rbrack + \lbrack a^{2} + a^{2}S_{n} - a^{n + 2}\cos n\theta\rbrack \\
S_{n} & = \frac{a^{n + 2}\cos n\theta - a^{n + 1}\cos(n + 1)\theta + a\cos\theta - a^{2}}{1 - 2a\cos\theta + a^{2}} \rightarrow \frac{a\cos\theta - a^{2}}{1 - 2a\cos\theta + a^{2}}(n \rightarrow \infty)
\end{aligned}$$

解出

方法2 设 $S = \sum_{n = 1}^{\infty}a^{n}\cos n\theta$ ， $T = \sum_{n = 1}^{\infty}a^{n}\sin n\theta$ ， $(|a| < 1)$ .

则

$$S + iT = \sum_{n = 1}^{\infty}a^{n}e^{in\theta} = \frac{ae^{i\theta}}{1 - ae^{i\theta}} = \frac{ae^{i\theta} - a^{2}}{1 - 2a\cos\theta + a^{2}}(i = \sqrt{- 1}).$$

比较等式两边的实部与虚部可得

$$S = \frac{a\cos\theta - a^{2}}{1 - 2a\cos\theta + a^{2}}(|a| < 1)$$

例25 判断级数 $\sum_{n = 1}^{\infty}( - 1)^{n}\frac{n^{n + 1}}{(n + 1)!}$ 的敛散性.

分析 交错级数，先考虑绝对收敛性.

解 考察 $\sum_{n = 1}^{\infty}|u_{n}| = \sum_{n = 1}^{\infty}\frac{n^{n + 1}}{(n + 1)!}$ .

因

$$\lim_{n \rightarrow \infty}\frac{\left| u_{n + 1} \right|}{\left| u_{n} \right|} = \lim_{n \rightarrow \infty}\frac{(n + 1)^{n + 2}}{(n + 2)!} \cdot \frac{(n + 1)!}{n^{n + 1}} = \lim_{n \rightarrow \infty}\left( 1 + \frac{1}{n} \right)^{n}\frac{(n + 1)^{2}}{n(n + 2)} = e > 1$$

故原级数不绝对收敛.

由 $\lim_{n \rightarrow \infty}\frac{|u_{n + 1}|}{|u_{n}|} > 1$ 知，当 n 充分大时有 $|u_{n + 1}| > |u_{n}| > 0$ ，故 $\lim_{n \rightarrow \infty}|u_{n}| \neq 0$ ，即 $\lim_{n \rightarrow \infty}u_{n} \neq 0$ 。所以原级数发散。 评注 一般来说，若 $\sum_{n = 1}^{\infty}|u_{n}|$ 发散， $\sum_{n = 1}^{\infty}u_{n}$ 未必发散；但如果是用比值法或根值法判定 $\sum_{n = 1}^{\infty}|u_{n}|$ 发散，则 $\sum_{n = 1}^{\infty}u_{n}$ 必发散.

例 26 设数列 $\{ a_{n}\}$ 单调减少，且 $\lim_{n \rightarrow \infty}a_{n} = 0$ ，试证 $\sum_{n = 1}^{\infty}( - 1)^{n}\frac{a_{1} + a_{2} + \cdots + a_{n}}{n}$ 收敛.

分析 这是交错级数，考虑用莱布尼茨准则，关键是证明 $\frac{a_{1} + a_{2} + \cdots + a_{n}}{n}$ 的单调性.

证明 由于 $\{ a_{n}\}$ 单调减少，且 $\lim_{n \rightarrow \infty}a_{n} = 0$ ，故 $a_{n} \geq 0$ ．即所证级数是交错级数

令 $b_{n} = \frac{a_{1} + a_{2} + \cdots + a_{n}}{n}$ ，由于 $\lim_{n \rightarrow \infty}a_{n} = 0$ ，所以 $\lim_{n \rightarrow \infty}b_{n} = 0$ 。由 $\{ a_{n}\}$ 单调减少，知 $b_{n} \geq a_{n}$ ，又

$$\begin{aligned}
nb_{n} - nb_{n + 1} & = nb_{n} - (n + 1)b_{n + 1} + b_{n + 1} \\
 & = \left( a_{1} + \ldots + a_{n} \right) - \left( a_{1} + \ldots + a_{n} + a_{n + 1} \right) + b_{n + 1} = b_{n + 1} - a_{n + 1} \\
 & b_{n} - b_{n + 1} = \frac{b_{n + 1} - a_{n + 1}}{n} \geq 0
\end{aligned}$$

所以 $\{ b_{n}\}$ 单调减少，由莱布尼茨准则知， $\sum_{n = 1}^{\infty}( - 1)^{n}b_{n}$ 收敛，即 $\sum_{n = 1}^{\infty}( - 1)^{n}\frac{a_{1} + a_{2} + \cdots + a_{n}}{n}$ 收敛.

例27 判定级数 $\sum_{n = 1}^{\infty}\sin(\pi\sqrt{n^{2} + 1})$ 的敛散性. 并确定是绝对收敛还是条件收敛.

分析 由三角诱导公式 $\sin(n\pi + \alpha) = ( - 1)^{n}\sin\alpha$ ，易知这是一个交错级数．再用莱布尼茨准则判断敛散性.

$$\begin{aligned}
\text{解} & u_{n} = \sin(\pi\sqrt{n^{2} + 1}) = \sin\lbrack n\pi + \pi(\sqrt{n^{2} + 1} - n)\rbrack \\
 & \quad\quad = ( - 1)^{n}\sin\lbrack\pi(\sqrt{n^{2} + 1} - n)\rbrack = ( - 1)^{n}\sin\frac{\pi}{\sqrt{n^{2} + 1} + n}
\end{aligned}$$

所以此级数为交错级数.

考察其绝对收敛性.

由 $\lim_{n \rightarrow \infty}\left( \sin\frac{\pi}{\sqrt{n^{2} + 1} + n}/\frac{1}{n} \right) = \lim_{n \rightarrow \infty}\left( \frac{\pi}{\sqrt{n^{2} + 1} + n}/\frac{1}{n} \right) = \frac{\pi}{2}$ ，知 $\sum_{n = 1}^{\infty}|u_{n}|$ 发散.

$$\sin\frac{\pi}{\sqrt{n + 1} + n} > \sin\frac{\pi}{\sqrt{n + 1 + 1} + (n + 1)},\lim_{n \rightarrow \infty}\sin\frac{\pi}{\sqrt{n + 1} + n} = 0$$

由莱布尼茨准则知，原级数条件收敛.

例 28 设 $a_{n} = \int_{n}^{n + 1}\frac{\sin\pi x}{1 + x^{p}}dx\quad(n = 1,2,\cdots)$ ，p\>0，证明：

（1）当 $p > 1$ 时，级数 $\sum_{n = 1}^{\infty}a_{n}$ 绝对收敛；（2）当 $0 < p \leq 1$ 时，级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛.

分析 （1） $a_{n}$ 的积分式难以算出，要判定级数的绝对收敛性可利用定积分的不等式性质对 $\left| a_{n} \right|$ 作估计。（2）先说明 $\sum_{n = 1}^{\infty}a_{n}$ 是交错级数，再利用莱布尼茨准则确定其收敛性.

证明 （1）当 p \> 1 时，有 $\left| a_{n} \right| \leq \int_{n}^{n + 1}\frac{1}{1 + x^{p}}\, dx \leq \frac{1}{n^{p}}$ ，所以 $\sum_{n = 1}^{\infty}a_{n}$ 绝对收敛.

(2) 当 $0 < p \leq 1$ 时, 由积分第一中值定理知

$a_{n} = \int_{n}^{n + 1}\frac{\sin\pi x}{1 + x^{p}}dx = \frac{1}{1 + \xi_{n}^{p}}\int_{n}^{n + 1}\sin\pi xdx = \frac{2( - 1)^{n}}{\pi(1 + \xi_{n}^{p})}$ ，其中 $n < \xi_{n} < n + 1$

因此 $\sum_{n = 1}^{\infty}a_{n}$ 是交错级数. 记 $a_{n} = ( - 1)^{n}b_{n}$ ，则

$$0 < b_{n + 1} = \frac{2}{\pi(1 + \xi_{n + 1}^{p})} < \frac{2}{\pi(1 + \xi_{n}^{p})} = b_{n}$$

所以 $\{ b_{n}\}$ 单调递减；又因为 $0 < b_{n} < \frac{2}{\pi(1 + n^{p})}$ ，所以 $\lim_{n \rightarrow \infty}b_{n} = 0$ 。由莱布尼茨准则知，原级数收敛。例29 判断下列级数的敛散性：

(1) $\sum_{n = 2}^{\infty}\frac{( - 1)^{n}}{\sqrt{n} + ( - 1)^{n}}$ ; (2) $\frac{1}{\sqrt{2} - 1} - \frac{1}{\sqrt{2} + 1} + \frac{1}{\sqrt{3} - 1} - \frac{1}{\sqrt{3} + 1} + \cdots + \frac{1}{\sqrt{n} - 1} - \frac{1}{\sqrt{n} + 1} + \cdots$

分析 两个都是交错级数，易看出都不绝对收敛. 又因为其通项都不单调，所以也不适用莱布尼茨准则. 因此考虑用级数的性质来判断.

解（1） $\sum_{n = 2}^{\infty}\frac{( - 1)^{n}}{\sqrt{n} + ( - 1)^{n}} = \sum_{n = 2}^{\infty}( - 1)^{n}\frac{\sqrt{n} - ( - 1)^{n}}{n - 1} = \sum_{n = 2}^{\infty}\left\lbrack ( - 1)^{n}\frac{\sqrt{n}}{n - 1} - \frac{1}{n - 1} \right\rbrack$

考察级数 $\sum_{n = 2}^{\infty}\frac{( - 1)^{n}\sqrt{n}}{n - 1}$ 的收敛性:

因为 $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}\frac{\sqrt{n}}{n - 1} = 0$ ；而 $\left( \frac{\sqrt{x}}{x - 1} \right)' = \frac{- (1 + x)}{2\sqrt{x}(x - 1)^{2}} < 0(x \geq 2)$ ，故函数 $\frac{\sqrt{x}}{x - 1}$ 单调递减，由莱布尼茨准则，级数 $\sum_{n = 2}^{\infty}( - 1)^{n}\frac{\sqrt{n}}{n - 1}$ 收敛.

而级数 $\sum_{n = 2}^{\infty}\frac{1}{n - 1}$ 发散，所以原级数发散.

（2）考虑每两项加一括号所成的级数 $\sum_{n = 2}^{\infty}\left( \frac{1}{\sqrt{n} - 1} - \frac{1}{\sqrt{n} + 1} \right)$ ，这是正项级数。由于 $\frac{1}{\sqrt{n} - 1} - \frac{1}{\sqrt{n} + 1} = \frac{2}{n - 1}$ ，因为级数 $\sum_{n = 2}^{\infty}\frac{2}{n - 1}$ 发散，所以原级数也发散。

评注（1）关于两级数和的敛散性有以下结论：

$1^{0}$ 若两级数均收敛，则其和也收敛；若两个都绝对收敛，则和也绝对收敛；若一个绝对收敛一个条件收敛，则和条件收敛.

$2^{0}$ 若两级数仅一个收敛，则其和是发散的.

(2) 级数添加与去掉括号的敛散性有以下结论:

$1^{0}$ 收敛级数任意添加括号也收敛.

$2^{0}$ 若收敛级数去掉括号后的通项仍以 0 为极限，则去掉括号后的级数也收敛，且和不变.

对去括号情况的证明如下:

设 $(a_{1} + \cdots + a_{n_{1}}) + (a_{n_{1} + 1} + \cdots + a_{n_{2}}) + \cdots + (a_{n_{k - 1} + 1} + \cdots + a_{n_{k}}) + \cdots$ 收敛于S，且 $\lim_{n \rightarrow \infty}a_{n} = 0$ 。记该级数的部分和为 $T_{k}$ ， $\sum_{n = 1}^{\infty}a_{n}$ 的部分和为 $S_{n}$ ，则 $T_{k} = S_{n_{k}}$ ， $\lim_{k \rightarrow \infty}S_{n_{k}} = \lim_{k \rightarrow \infty}T_{k} = S$ 。

由于 $\lim_{n \rightarrow \infty}a_{n} = 0$ ，对 $\forall i \in \{ 1,2,\cdots,n_{k + 1} - n_{k} - 1\}$ ，有

$$\lim_{k \rightarrow \infty}S_{n_{k} + i} = \lim_{k \rightarrow \infty}\left( T_{k} + a_{n_{k} + 1} + \ldots + a_{n_{k} + i} \right) = S$$

所以 $\lim_{n \rightarrow \infty}S_{n} = S$ ，即 $\sum_{n = 1}^{\infty}a_{n}$ 也收敛于 $S$ ：

例30 讨论级数 $\sum_{n = 2}^{\infty}\frac{( - 1)^{n}}{\lbrack n + ( - 1)^{n}\rbrack^{p}}(p > 0)$ 的敛散性.

分析 这是交错级数，且通项趋于 0，但通项不单调，不适用莱布尼茨准则。可考虑用添加括号的方式来证明。也可采用交换相邻两项顺序的方式使通项满足单调性。

解 $|a_{n}| = \left| \frac{( - 1)^{n}}{\left\lbrack n + ( - 1)^{n} \right\rbrack^{p}} \right| = \frac{1}{n^{p}} \cdot \frac{1}{\left\lbrack 1 + \frac{( - 1)^{n}}{n} \right\rbrack^{p}} \sim \frac{1}{n^{p}}(n \rightarrow \infty)$

当 p \> 1 时，级数绝对收敛；当 $0 < p \leq 1$ 时，级数不绝对收敛.

下面讨论 $0 < p \leq 1$ 时，级数的收敛性.

首先，级数的通项 $a_{n} \rightarrow 0$ .

方法 1 将原级数按如下方式添加括号

$$\left( \frac{1}{3^{p}} - \frac{1}{2^{p}} \right) + \left( \frac{1}{5^{p}} - \frac{1}{4^{p}} \right) + \ldots + \left( \frac{1}{(2n + 1)^{p}} - \frac{1}{(2n)^{p}} \right) + \ldots$$

记 $b_{n} = \frac{1}{(2n + 1)^{p}} - \frac{1}{(2n)^{p}}$ ，则 $b_{n} < 0$ ， $\sum_{n = 2}^{\infty}( - b_{n})$ 是正项级数.由于

$$- b_{n} = \frac{1}{(2n)^{p}} - \frac{1}{(2n + 1)^{p}} = \frac{1}{(2n + 1)^{p}}\left\lbrack \left( 1 + \frac{1}{2n} \right)^{p} - 1 \right\rbrack \sim \frac{1}{(2n + 1)^{p}} \cdot \frac{p}{2n} \sim \frac{p}{(2n)^{p + 1}}$$

而 $p + 1 > 1$ ，所以 $\sum_{n = 2}^{\infty}( - b_{n})$ 收敛，由上例评注中去括号的讨论知，原级数收敛.

方法2 同样考虑方法1中的级数 $\sum_{n = 2}^{\infty}( - b_{n})$ ，其部分和为

$$\begin{aligned}
S_{n} & = \left( \frac{1}{2^{p}} - \frac{1}{3^{p}} \right) + \left( \frac{1}{4^{p}} - \frac{1}{5^{p}} \right) + \ldots + \left( \frac{1}{(2n)^{p}} - \frac{1}{(2n + 1)^{p}} \right) \\
 & = \frac{1}{2^{p}} - \left( \frac{1}{3^{p}} - \frac{1}{4^{p}} \right) - \left( \frac{1}{5^{p}} - \frac{1}{6^{p}} \right) - \ldots - \left( \frac{1}{(2n - 1)^{p}} - \frac{1}{(2n)^{p}} \right) - \frac{1}{(2n + 1)^{p}} < \frac{1}{2^{p}}
\end{aligned}$$

正项级数部分和数列有界，级数收敛，从而原级数收敛.

方法3 原级数是

$$\frac{1}{3^{p}} - \frac{1}{2^{p}} + \frac{1}{5^{p}} - \frac{1}{4^{p}} + \ldots + \frac{1}{(2n + 1)^{p}} - \frac{1}{(2n)^{p}} + \ldots$$

奇偶项互换后的新级数为
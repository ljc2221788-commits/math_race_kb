chars=11477 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=5/11
$$\frac{1}{2^{p}} - \frac{1}{3^{p}} + \frac{1}{4^{p}} - \frac{1}{5^{p}} + \ldots + \frac{1}{(2n)^{p}} - \frac{1}{(2n + 1)^{p}} + \ldots$$

记 $c_{n} = \frac{1}{n^{p}}$ ，该级数为 $\sum_{n = 2}^{\infty}( - 1)^{n - 1}c_{n}$ ，由于 $c_{n}$ 单减趋于0，由莱布尼茨判别法知，该交错级数收敛，从而原级数收敛.

评注 "方法 3" 用到了收敛级数的性质：收敛级数交换相邻两项的位置后的级数仍收敛，且和不变.

证明如下:

设 $a_{1} + a_{2} + a_{3} + a_{4} + \cdots + a_{2n - 1} + a_{2n} + \cdots$ 收敛于 S，其部分和为 $S_{n}$ ．交换相邻两项的位置后的级数为 $a_{2} + a_{1} + a_{4} + a_{3} + \cdots + a_{2n} + a_{2n - 1} + \cdots$ ，其部分和为 $T_{n}$ ．则

$T_{2n} = S_{2n} \Rightarrow \lim_{n \rightarrow \infty}T_{2n} = \lim_{n \rightarrow \infty}S_{2n} = S$ ， $\lim_{n \rightarrow \infty}T_{2n + 1} = \lim_{n \rightarrow \infty}T_{2n} + \lim_{n \rightarrow \infty}a_{2n + 2} = S$ ，所以 $\lim_{n \rightarrow \infty}T_{n} = S$

例31 判断级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{\sqrt{n + ( - 1)^{n}}}$ 的敛散性，确定是绝对收敛还是条件收敛.

分析 这是交错级数. 通项趋于 0，但不单调，可考虑上例中的方法，也可以考虑其部分和的极限.

解 先判断绝对收敛性:

因为 $|u_{n}| = \frac{1}{\sqrt{n + ( - 1)^{n}} > \frac{1}{\sqrt{n + 1}}}$ ，所以原级数不绝对收敛.

下面讨论条件收敛性:

用与上例完全类似的三种方法都可证明该级数收敛（请读者自行完成）。下面再介绍两种解法：

方法 1 $S_{2n} = \left( \frac{1}{\sqrt{3}} - \frac{1}{\sqrt{2}} \right) + \left( \frac{1}{\sqrt{5}} - \frac{1}{\sqrt{4}} \right) + \cdots + \left( \frac{1}{\sqrt{2n + 1}} - \frac{1}{\sqrt{2n}} \right)$ ，括号中各项均小于 0，所以 $\{ S_{2n}\}$ 单调递减；又

$$S_{2n} > \left( \frac{1}{\sqrt{4}} - \frac{1}{\sqrt{2}} \right) + \left( \frac{1}{\sqrt{6}} - \frac{1}{\sqrt{4}} \right) + \ldots + \left( \frac{1}{\sqrt{2n + 2}} - \frac{1}{\sqrt{2n}} \right) = - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2n + 2}} > - \frac{1}{\sqrt{2}},$$

$\{ S_{2n}\}$ 有下界，数列 $\{ S_{2n}\}$ 收敛，记 $\lim_{n \rightarrow \infty}S_{2n} = S$

又 $\lim_{n \rightarrow \infty}S_{2n + 1} = \lim_{n \rightarrow \infty}(S_{2n} + u_{2n + 1}) = \lim_{n \rightarrow \infty}S_{2n} + \lim_{n \rightarrow \infty}\frac{- 1}{\sqrt{2n}} = S$ .所以 $\lim_{n \rightarrow \infty}S_{n} = S$ ，原级数条件收敛

方法2 由泰勒公式 $(1 + x)^{- \frac{1}{2}} = 1 - \frac{1}{2}x + o(x)$ ，得

$$\begin{aligned}
u_{n} & = \frac{( - 1)^{n}}{\sqrt{n + ( - 1)^{n}}} = \frac{( - 1)^{n}}{\sqrt{n}}\left( 1 + \frac{( - 1)^{n}}{n} \right)^{- \frac{1}{2}} = \frac{( - 1)^{n}}{\sqrt{n}}\left( 1 - \frac{( - 1)^{n}}{2n} + o\left( \frac{1}{n} \right) \right) \\
 & = \frac{( - 1)^{n}}{\sqrt{n}} - \frac{1}{2n\sqrt{n}} + o\left( \frac{1}{n\sqrt{n}} \right)
\end{aligned}$$

原级数 $= \sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{\sqrt{n}} - \sum_{n = 1}^{\infty}\frac{1}{2n\sqrt{n}} + \sum_{n = 1}^{\infty}o\left( \frac{1}{n\sqrt{n}} \right)$ 为三个收敛级数的和，从而收敛

评注 方法2中的级数为两个绝对收敛级数与一个条件收敛级数之和，因而是条件收敛的.

例32 判别级数 $\sum_{n = 1}^{\infty}( - 1)^{\lbrack\sqrt{n}\rbrack} \cdot \frac{1}{n}$ 的收敛性，其中 $\lbrack \cdot \rbrack$ 是取整函数.

分析 这不是交错级数，但如果通过加括号的方式，将 $\lbrack\sqrt{n}\rbrack$ 等于同一自然数 $k$ 的项合并，级数就化成了交错级数。再用莱布尼茨准则判定即可。

解 当取 $n = k^{2},k^{2} + 1,\cdots,k^{2} + 2k$ 时， $\lbrack\sqrt{n}\rbrack = k$ ，加括号得交错级数 $\sum_{k = 1}^{\infty}( - 1)^{k}\sum_{j = 0}^{2k}\frac{1}{k^{2} + j}$

记 $u_{k} = \sum_{j = 0}^{2k}\frac{1}{k^{2} + j}$ ，则有 $0 < u_{k} < \frac{2k + 1}{k^{2}} \rightarrow 0$ ，即 $\lim_{k \rightarrow \infty}u_{k} = 0$ .又

$$\begin{aligned}
u_{k} - u_{k + 1} & = \sum_{j = 0}^{2k}\frac{1}{k^{2} + j} - \sum_{j = 0}^{2k + 2}\frac{1}{(k + 1)^{2} + j} \\
 & = \sum_{j = 0}^{2k}\left( \frac{1}{k^{2} + j} - \frac{1}{(k + 1)^{2} + j} \right) - \frac{1}{(k + 1)^{2} + 2k + 1} - \frac{1}{(k + 1)^{2} + 2k + 2} \\
 & = \sum_{j = 0}^{2k}\frac{2k + 1}{(k^{2} + j)(k^{2} + 2k + j + 1)} - \frac{1}{(k^{2} + 4k + 2)(k^{2} + 4k + 3)} \\
 & \geq \frac{(2k + 1)^{2}}{(k^{2} + 2k)(k^{2} + 4k + 1)} - \frac{1}{(k^{2} + 4k + 2)(k^{2} + 4k + 3)} > 0
\end{aligned}$$

所以 $u_{k}$ 单调下降，故 $\sum_{k = 1}^{\infty}( - 1)^{k}u_{k}$ 收敛.

由于原级数的通项趋于0，由例29"评注（2）"可知，原级数 $\sum_{n = 1}^{\infty}( - 1)^{\lbrack\sqrt{n}\rbrack} \cdot \frac{1}{n}$ 收敛.

该级数显然不绝对收敛.

例33 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 上连续，且满足 $f(x) = \sin x + \int_{0}^{x}tf(x - t)\, dt$ . 试判定级数 $\sum_{n = 1}^{\infty}( - 1)^{n}f\left( \frac{1}{n} \right)$ 的收敛性.

分析 有两种思考方式：一是将题设条件化为微分方程，解出 $f(x)$ 的表达式，再判定级数的敛散性；二是利用所给方程容易得到 $f(0) = 0,f'(0) = 1$ ，由此可知 $f\left( \frac{1}{n} \right) \sim \frac{1}{n}$ ，从而可确定级数的敛散性.

解 由 $f(x) = \sin x + \int_{0}^{x}tf(x - t)\, dt\overset{x - t = u}{=}\sin x + x\int_{0}^{x}f(u)\, du - \int_{0}^{x}uf(u)\, du$

求导得

\$\$ f \^ {\\prime} (x) = \\cos x + \\int\_ {0} \^ {x} f (u) d u\\tag{\*} \$\$

且有 $f(0) = 0$ ， $f'(0) = 1$ .

方法1 对上面（\*）式再求导得微分方程 $f''(x) - f(x) = - \sin x$ .

满足初值的特解为 $f(x) = \frac{1}{4}(e^{x} - e^{- x}) + \frac{1}{2}\sin x$ . 则原级数为

$$\sum_{n = 1}^{\infty}( - 1)^{n}f\left( \frac{1}{n} \right) = \sum_{n = 1}^{\infty}( - 1)^{n}\left\lbrack \frac{1}{4}\left( e^{1/n} - e^{- 1/n} \right) + \frac{1}{2}\sin\frac{1}{n} \right\rbrack$$

易知 $e^{1/n} - e^{- 1/n} > 0,\quad\sin\frac{1}{n} > 0$ ，级数为交错级数.

因为

$$\lim_{n \rightarrow \infty}\left\lbrack \left( \frac{1}{4}\left( e^{1/n} - e^{- 1/n} \right) + \frac{1}{2}\sin\frac{1}{n} \right)/\frac{1}{n} \right\rbrack = \lim_{n \rightarrow \infty}\frac{1}{4}e^{- 1/n}\left( e^{2/n} - 1 \right)n + \frac{1}{2} = \frac{1}{2} + \frac{1}{2} = 1$$

所以级数不绝对收敛.

由莱布尼茨准则易判定级数 $\sum_{n = 1}^{\infty}( - 1)^{n}\left( e^{1/n} - e^{- 1/n} \right)$ 与 $\sum_{n = 1}^{\infty}( - 1)^{n}\sin\frac{1}{n}$ 都是收敛的，所以原级数条件收敛. 方法2 记 $u_{n} = ( - 1)^{n}f\left( \frac{1}{n} \right)$ ，则

$$\lim_{n \rightarrow \infty}\frac{\left| u_{n} \right|}{\frac{1}{n}} = = \lim_{n \rightarrow \infty}\frac{\left| f\left( \frac{1}{n} \right) - f(0) \right|}{\frac{1}{n}} = |f'(0)| = 1,$$

故原级数不绝对收敛.

由上面的 (\*) 式知 $f'(x)$ 为连续函数，由于 $f'(0) = 1 > 0$ ，故存在 a\>0，当 $x \in \lbrack - a,a\rbrack$ 时， $f'(x) > 0$ ，即 $f(x)$ 在 $\lbrack - a,a\rbrack$ 内单调增加，于是 $f(x) > f(0) = 0(x > 0)$ 。可见， $\exists N > 0$ ，当 n\>N 时， $f\left( \frac{1}{n} \right) > 0$ 。且有 $f\left( \frac{1}{n + 1} \right) < f\left( \frac{1}{n} \right),\quad\lim_{n \rightarrow \infty}f\left( \frac{1}{n} \right) = f(0) = 0$

于是原级数是交错级数且条件收敛.

评注 由 $f(0) = 0,f'(0) = 1$ ，利用泰勒公式就可写出 $f\left( \frac{1}{n} \right)$ 的局部表达式： $f\left( \frac{1}{n} \right) = \frac{1}{n} + o\left( \frac{1}{n} \right)$ . 级数 $\sum_{n = 1}^{\infty}( - 1)^{n}f\left( \frac{1}{n} \right)$ 的敛散性就已经很清楚了，没必要求出函数 $f$ 的具体表达式.

例 34 已知函数 $y = y(x)$ 满足 $y' = x + y$ 及 $y(0) = 1$ .

（1）试证 $y\left( - \frac{1}{n} \right) > 1 - \frac{1}{n}(n = 1,2,\cdots)$ ;

（2）判别级数 $\sum_{n = 1}^{\infty}( - 1)^{n - 1}\left\lbrack ny\left( - \frac{1}{n} \right) - n + 1 \right\rbrack$ 的收敛性.

分析 解微分方程可得到函数 $y(x)$ 的表达式，从而（1）中的不等式就容易得到证明；由（1）知

(2) 中的级数是交错级数, 因此只需判定是否满足莱布尼茨准则; 也可由 $y(x)$ 的局部表达式来判断.

解 （1）方程 $y' - y = x$ 的通解为

$$y = e^{- \int - dx}\left( C + \int xe^{\int - dx}dx \right) = Ce^{x} - x - 1$$

由 $y(0) = 1$ 得 $C = 2$ ，从而 $y(x) = 2e^{x} - x - 1.$ 当 $x > 0$ ，有

$$\begin{aligned}
y( - x) - 1 + x & = (2e^{- x} + x - 1) - 1 + x = 2(e^{- x} - 1 + x) \\
 & = 2\left\lbrack \left( 1 - x + \frac{e^{- \xi}}{2!}x^{2} \right) - 1 + x \right\rbrack = e^{- \xi}x^{2} > 0\quad(\text{其中}\xi \in (0,x))
\end{aligned}$$

所以

$$y\left( - \frac{1}{n} \right) > 1 - \frac{1}{n}(n = 1,2,\ldots).$$

（2）方法1由（1）可知 $\sum_{n = 1}^{\infty}( - 1)^{n - 1}\left\lbrack ny\left( - \frac{1}{n} \right) - n + 1 \right\rbrack = \sum_{n = 1}^{\infty}( - 1)^{n - 1}n\left\lbrack y\left( - \frac{1}{n} \right) - 1 + \frac{1}{n} \right\rbrack$ 是交错级数.

记 $a_{n} = n\left\lbrack y\left( - \frac{1}{n} \right) + \frac{1}{n} - 1 \right\rbrack,f(x) = \frac{1}{x}\lbrack y( - x) + x - 1\rbrack = 2\left( \frac{e^{- x} - 1}{x} + 1 \right)$ ，则 $a_{n} = f\left( \frac{1}{n} \right)$ .

由 $\lim_{x \rightarrow 0^{+}}f(x) = \lim_{x \rightarrow 0^{+}}2\left( \frac{e^{- x} - 1}{x} + 1 \right) = 0,$ 知 $\lim_{n \rightarrow \infty}a_{n} = 0;$

又 $f'(x) = 2 \cdot \frac{- xe^{- x} - e^{- x} + 1}{x^{2}}$ ，且 $\lim_{x \rightarrow 0^{+}}f'(x) = 2\lim_{x \rightarrow 0^{+}}\frac{- e^{- x} + xe^{- x} + e^{- x}}{2x} = 1 > 0.$

所以当 $n$ 充分大时，数列 $a_{n}$ 单调减少. 由莱布尼茨准则知 $\sum_{n = 1}^{\infty}( - 1)^{n - 1}a_{n}$ 收敛.

此外， $\lim_{n \rightarrow \infty}\frac{a_{n}}{\frac{1}{n}} = \lim_{n \rightarrow \infty}\frac{\left( 2e^{- \frac{1}{n}} + \frac{1}{n} - 1 \right) - 1 + \frac{1}{n}}{\frac{1}{n^{2}}} = 2\lim_{n \rightarrow \infty}\frac{e^{- \frac{1}{n}} + \frac{1}{n} - 1}{\frac{1}{n^{2}}} = 1$ （因为 $\lim_{x \rightarrow 0^{+}}\frac{e^{- x} + x - 1}{x^{2}} = \frac{1}{2}$

由正项级数比较法知 $\sum_{n = 1}^{\infty}a_{n}$ 发散. 综上所述, 所讨论的级数条件收敛.

方法 2 级数的敛散性也可由 $y(x)$ 的局部表达式而得到.

由条件 $y' = x + y$ ， $y(0) = 1$ 知，函数 $y(x)$ 任意阶可导，且有 $y'(0) = 1,y''(0) = 2$ .

由泰勒公式，有

$$y(x) = 1 + x + 2x^{2} + o\left( x^{2} \right)$$

由此得

$$a_{n} = ny\left( - \frac{1}{n} \right) - n + 1 = n\left( 1 - \frac{1}{n} + \frac{2}{n^{2}} + o\left( \frac{1}{n^{2}} \right) \right) - n + 1 = \frac{2}{n} + o\left( \frac{1}{n} \right) \sim \frac{2}{n}$$

故级数 $\sum_{n = 1}^{\infty}( - 1)^{n - 1}a_{n}$ 不绝对收敛.

又 $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}\left\lbrack \frac{2}{n} + o\left( \frac{1}{n} \right) \right\rbrack = 0$ ，记 $f(x) = \frac{1}{x}\lbrack y( - x) + x - 1\rbrack$ ，则 $a_{n} = f\left( \frac{1}{n} \right)$ .由于

$$f'(x) = - \frac{y( - x) + xy'( - x) - 1}{x^{2}}$$

$$\lim_{x \rightarrow 0}f'(x) = - \lim_{x \rightarrow 0}\frac{y( - x) + xy'( - x) - 1}{x^{2}} = \lim_{x \rightarrow 0}\frac{xy^{''}( - x)}{2x} = \frac{1}{2}y^{''}(0) = 1 > 0$$

故 $f(x)$ 在 $x = 0$ 的某去心邻域内单增，从而 $a_{n} = f\left( \frac{1}{n} \right)$ 单减，故 $\sum_{n = 1}^{\infty}( - 1)^{n - 1}a_{n}$ 条件收敛.

评注 借助于函数导数的符号来判断数列的单调性是很常用也很有效的方法.

例 35 证明：若 $\left\{ p_{n} \right\}$ 是一严格递增的自然数列，则 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{p_{0}p_{1}\cdots p_{n}}$ 是无理数.

分析 用反证法，对级数的求和脚标 n 作归纳.

证明 由莱布尼茨准则易知级数收敛.

假设 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{p_{0}p_{1}\cdots p_{n}} = \frac{\alpha}{\beta}$ 是一个有理数，由交错级数和的估计知

$$\frac{1}{p_{0}} - \frac{1}{p_{0}p_{1}} < \frac{\alpha}{\beta} < \frac{1}{p_{0}}$$

由于

$$\frac{1}{p_{0}} - \frac{1}{p_{0}p_{1}} - \frac{1}{p_{0} + 1} = \frac{p_{1} - p_{0} - 1}{p_{0}p_{1}(p_{0} + 1)} \geq 0$$

知

$$\frac{1}{p_{0} + 1} < \frac{\alpha}{\beta} < \frac{1}{p_{0}}$$

因而 $\beta - \alpha p_{0} < \alpha$ 。注意到 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{p_{1}p_{2}\cdots p_{n}} = 1 - \frac{\alpha p_{0}}{\beta}$ ，而 $1 - \frac{\alpha p_{0}}{\beta} = \frac{\beta - \alpha p_{0}}{\beta} < \frac{\alpha}{\beta}$ ，由此递推下去，可知 $\sum_{n = \alpha}^{\infty}\frac{( - 1)^{n - \alpha}}{p_{\alpha}p_{\alpha + 1}\cdots p_{n}} \leq 0$ ，这与结论 $\frac{1}{p_{\alpha} + 1} < \sum_{n = \alpha}^{\infty}\frac{( - 1)^{n - \alpha}}{p_{\alpha}p_{\alpha + 1}\cdots p_{n}} < \frac{1}{p_{\alpha}}$ 相矛盾。因而结论得证。

例36 证明积分 $\int_{0}^{\infty}\sin(x^{2})dx$ 收敛.

分析 直接判断积分的敛散性有些困难，若将积分区间按被积函数的取值正负分段，则积分可转化为一个交错级数，利用莱布尼茨准则就可判断级数的敛散性.

解 当 $n \geq 0$ 时，令 $u_{n} = \int_{\sqrt{n\pi}}^{\sqrt{(n + 1)\pi}}\sin(x^{2})\, dx$ ，显然，如果 $\sum_{n = 0}^{\infty}u_{n}$ 收敛，则原积分收敛.

不难知道 $u_{n}$ 的符号是交错的，令 $t = x^{2}$ ，得

$$2\left| u_{n} \right| = \left| \int_{n\pi}^{(n + 1)\pi}\frac{\sin t}{\sqrt{t}}dt \right| > \left| \int_{n\pi}^{(n + 1)\pi}\frac{\sin t}{\sqrt{t + \pi}}dt \right| = \left| \int_{(n + 1)\pi}^{(n + 2)\pi}\frac{\sin t}{\sqrt{t}}dt \right| = 2\left| u_{n + 1} \right|$$

又 $2|u_{n}| = \left| \int_{n\pi}^{(n + 1)\pi}\frac{\sin t}{\sqrt{t}}dt \right| < \sqrt{\frac{\pi}{n}}$ ，所以 $|u_{n}|$ 单调递减且趋于0.由莱布尼茨准则知 $\sum_{n = 0}^{\infty}u_{n}$ 收敛.所以 $\int_{0}^{\infty}\sin(x^{2})dx = \sum_{n = 0}^{\infty}u_{n}$ 收敛.

评注 无穷级数与反常积分在基本性质与审敛方法上有很多类似之处，请读者注意比较总结。同时两者之间又有紧密的联系，常常借助其中一个去研究另一个。正项级数的积分判别法就是一个很好的例证。

例 37 令 $a_{n} = 1 - \frac{1}{2} + \frac{1}{3} - \cdots + \frac{( - 1)^{n - 1}}{n} - \ln 2$ ，证明级数 $\sum_{n = 1}^{\infty}a_{n}$ 是收敛的，并求出它的和.

分析 只需求出部分和的极限，首先需要将通项转化为有限运算形式，这可将 $a_{n}$ 中的各项转化为幂函数在\[0,1\]上的积分来实现.

解
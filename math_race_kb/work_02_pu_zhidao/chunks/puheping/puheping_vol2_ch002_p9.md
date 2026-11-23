chars=11630 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=9/11
$$\begin{aligned}
\frac{x}{x^{2} - 5x + 4} & = \frac{x}{(x - 4)(x - 1)} = \frac{x}{3}\left( \frac{1}{x - 4} - \frac{1}{x - 1} \right) \\
 & = \frac{(x - 5) + 5}{3}\left\lbrack \frac{1}{1 + (x - 5)} - \frac{1}{4 + (x - 5)} \right\rbrack \\
 & = \frac{5 + (x - 5)}{3}\left\lbrack \sum_{n = 0}^{\infty}( - 1)^{n}(x - 5)^{n} - \frac{1}{4}\sum_{n = 0}^{\infty}( - 1)^{n}\left( \frac{x - 5}{4} \right)^{n} \right\rbrack \\
 & = \frac{5 + (x - 5)}{3}\sum_{n = 0}^{\infty}( - 1)^{n}\left( 1 - \frac{1}{4^{n + 1}} \right)(x - 5)^{n} \\
 & = \frac{5}{4} + \frac{1}{3}\sum_{n = 1}^{\infty}( - 1)^{n}\left( 4 - \frac{1}{4^{n + 1}} \right)(x - 5)^{n}
\end{aligned}$$

上式成立的范围为 $\left\{ \begin{matrix}
|x - 5| < 1 \\
\frac{|x - 5|}{4} < 1
\end{matrix} \right.\  \Rightarrow |x - 5| < 1$ ，收敛区间为4\<x\<6；当x=4,6时，级数均发散，所以

$$f(x) = \frac{5}{4} + \frac{1}{3}\sum_{n = 1}^{\infty}( - 1)^{n}\left( 4 - \frac{1}{4^{n + 1}} \right)(x - 5)^{n},\quad(4 < x < 6)$$

例23 设 $f(x) = e^{x^{2}}$ ，求 $f^{(n)}(x)$

分析 将 $f(x + h)$ 展开为 $h$ 的幂级数，由幂级数展开式的唯一性可得 $f^{(n)}(x)$

解 由于

$$f(x + h) = e^{(x + h)^{2}} = e^{x^{2}}e^{2xh}e^{h^{2}} = e^{x^{2}}\sum_{k = 0}^{\infty}\frac{(2xh)^{k}}{k!}\sum_{m = 0}^{\infty}\frac{h^{2m}}{m!} = e^{x^{2}}\sum_{n = 0}^{\infty}\left( \sum_{2m + k = n}^{}\frac{(2x)^{k}}{k!m!} \right)h^{n}$$

由幂级数展开式的唯一性，得

$$f^{(n)}(x) = n!e^{x^{2}}\sum_{2m + k = n}^{}\frac{(2x)^{k}}{k!m!},(n = 1,2,\ldots)$$

例 24 将级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{2^{n - 1}} \cdot \frac{x^{2n - 1}}{(2n - 1)!}$ 的和函数展开成 $(x - 1)$ 的幂级数.

分析 利用 $\sin x$ 的展开式很容易求得级数的和函数，展开时需作必要的恒等变形.

解 由于 $\sin x = \sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{x^{2n - 1}}{(2n - 1)!}$ , $x \in ( - \infty, + \infty)$ . 则

$$\begin{matrix}
\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{2^{n - 1}} \cdot \frac{x^{2n - 1}}{(2n - 1)!} = \sqrt{2}\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}}{(2n - 1)!}\left( \frac{x}{\sqrt{2}} \right)^{2n - 1} = \sqrt{2}\sin\frac{x}{\sqrt{2}} = \sqrt{2}\sin\frac{x - 1 + 1}{\sqrt{2}} \\
 = \sqrt{2}\sin\frac{1}{\sqrt{2}}\cos\frac{x - 1}{\sqrt{2}} + \sqrt{2}\cos\frac{1}{\sqrt{2}}\sin\frac{x - 1}{\sqrt{2}} \\
 = \sqrt{2}\sin\frac{1}{\sqrt{2}}\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{(2n)!}\left( \frac{x - 1}{\sqrt{2}} \right)^{2n} + \sqrt{2}\cos\frac{1}{\sqrt{2}}\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{(2n + 1)!}\left( \frac{x - 1}{\sqrt{2}} \right)^{2n + 1} \\
 = \sqrt{2}\sin\frac{1}{\sqrt{2}}\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2^{n} \cdot (2n)!}(x - 1)^{2n} + \cos\frac{1}{\sqrt{2}}\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2^{n}(2n + 1)!}(x - 1)^{2n + 1},x \in ( - \infty, + \infty)
\end{matrix}$$

例 25 已知 $f_{n}(x)$ 满足 $f_{n}'(x) = f_{n}(x) + x^{n - 1}e^{x}$ ，且 $f_{n}(1) = \frac{e}{n}(n = 1,2,\cdots)$ 。求

（1）级数 $\sum_{n = 1}^{\infty}f_{n}(x)$ 的和函数 $f(x)$

(2) $f(x)$ 的麦克劳林展开式.

分析 需先解微分方程，求得 $f_{n}(x)$ ，再求和函数及其展开式.

解（1）解方程 $f_{n}'(x) - f_{n}(x) = x^{n - 1}e^{x}$ ，得

$$f_{n}(x) = e^{\int dx}\left( C_{n} + \int x^{n - 1}e^{x}e^{- \int dx}dx \right) = C_{n}e^{x} + \frac{1}{n}x^{n}e^{n}$$

利用 $f_{n}(1) = \frac{e}{n}$ 得 $C_{n} = 0$ ，所以 $f_{n}(x) = \frac{1}{n}x^{n}e^{x}(n = 1,2,\cdots)$ .

从而

$$f(x) = \sum_{n = 1}^{\infty}f_{n}(x) = \sum_{n = 1}^{\infty}\frac{1}{n}x^{n}e^{x} = e^{x}\sum_{n = 1}^{\infty}\frac{1}{n}x^{n} = - e^{x}\ln(1 - x),(x \in \lbrack - 1,1))$$

(2) 对 $x \in \lbrack - 1,1)$ ，有

$$f(x) = e^{x}\sum_{n = 1}^{\infty}\frac{1}{n}x^{n} = \left( \sum_{n = 0}^{\infty}\frac{1}{n!}x^{n} \right)\left( \sum_{n = 1}^{\infty}\frac{1}{n}x^{n} \right) = \sum_{n = 1}^{\infty}\left\lbrack \sum_{k = 0}^{n - 1}\frac{1}{k!(n - k)} \right\rbrack x^{n}$$

评注 本题（2）若用以下方法求解，则不能完全确定函数 $f(x)$ .

由 $f_{n}'(x) = f_{n}(x) + x^{n - 1}\mathsf{e}^{x}$ 得 $\sum_{n = 1}^{\infty}f_{n}'(x) = \sum_{n = 1}^{\infty}f_{n}(x) + \sum_{n = 1}^{\infty}x^{n - 1}\mathsf{e}^{x}$ ，所以

$$f'(x) - f(x) = \frac{e^{x}}{1 - x}\left( \text{这需要}\sum_{n = 1}^{\infty}f_{n}'(x)\text{一致收敛} \right)$$

解此一阶线性微分方程得通解

$$f(x) = e^{\int dx}\left( C + \int\frac{e^{x}}{1 - x}e^{- \int dx}dx \right) = e^{x}\lbrack C - \ln(1 - x)\rbrack$$

但无法利用 $f_{n}(1) = \frac{e}{n}(n = 1,2,\cdots)$ 确定上式中的常数 C （这是因为 $\sum_{n = 1}^{\infty}f_{n}(1) = + \infty$ ）.

例26 设 $f(x) = \frac{1}{1 - x - x^{2}},a_{n} = \frac{1}{n!}f^{(n)}(0)$ ，求证：级数 $\sum_{n = 0}^{\infty}\frac{a_{n + 1}}{a_{n}a_{n + 2}}$ 收敛，并求其和.

分析 要求级数的和需计算其部分和数列 $S_{n}$ 的极限. 将所给函数 $f(x)$ 按幂级数形式展开, 可得到 $a_{n}$ 的表达式或递推公式, 进一步将 $S_{n}$ 化简（有限和形式), 才便于其极限的计算.

解 因为 $f(x) = \frac{1}{1 - x - x^{2}}$ ，所以 $1 = (1 - x - x^{2})f(x)$ 。将 $f(x)$ 按麦克劳林级数展开有

则

$$\begin{matrix}
f(x) = \sum_{k = 0}^{\infty}a_{k}x^{k},\text{其中}a_{k} = \frac{1}{k!}f^{(k)}(0). \\
1 = (1 - x - x^{2})\left( a_{0} + a_{1}x + \sum_{k = 2}^{\infty}a_{k}x^{k} \right) \\
 = a_{0} + (a_{1} - a_{0})x + \left( - a_{0}x^{2} - a_{1}x^{2} - a_{1}x^{3} + \sum_{k = 2}^{\infty}a_{k}x^{k} - \sum_{k = 2}^{\infty}a_{k}x^{k + 1} - \sum_{k = 2}^{\infty}a_{k}x^{k + 2} \right) \\
1 = a_{0} + (a_{1} - a_{0})x + \sum_{m = 0}^{\infty}(a_{m + 2} - a_{m + 1} - a_{m})x^{m + 2}
\end{matrix}$$

即有

比较两边系数，可得

$$a_{0} = a_{1} = 1,a_{m + 2} - a_{m + 1} - a_{m} = 0 \Rightarrow a_{m + 1} = a_{m + 2} - a_{m}$$

且知 $a_{2} = a_{1} + a_{0} \geq 2,\quad a_{3} = a_{2} + a_{1} \geq 3,\quad\cdots$ ，由归纳法知， $a_{n} \geq n$ ，故当 $n \rightarrow \infty$ 时，有 $a_{n} \rightarrow \infty$

于是级数的部分和

$$\begin{matrix}
S_{n} = \sum_{k = 0}^{n}\frac{a_{k + 1}}{a_{k}a_{k + 2}} = \sum_{k = 0}^{n}\frac{a_{k + 2} - a_{k}}{a_{k}a_{k + 2}} = \sum_{k = 0}^{n}\left( \frac{1}{a_{k}} - \frac{1}{a_{k + 2}} \right) \\
 = \sum_{k = 0}^{n}\left( \frac{1}{a_{k}} - \frac{1}{a_{k + 1}} \right) + \sum_{k = 0}^{n}\left( \frac{1}{a_{k + 1}} - \frac{1}{a_{k + 2}} \right) \\
 = \frac{1}{a_{0}} - \frac{1}{a_{n + 1}} + \frac{1}{a_{1}} - \frac{1}{a_{n + 2}}
\end{matrix}$$

因为当 $n \rightarrow \infty$ 时， $\frac{1}{a_{n + 1}} \rightarrow 0,\frac{1}{a_{n + 2}} \rightarrow 0$ ，故 $S_{n} \rightarrow \frac{1}{a_{0}} + \frac{1}{a_{1}} = 2$ （当 $n \rightarrow \infty$ 时）。即所给级数收敛，且收敛到和为2.

例 27 将 $f(x) = \frac{\arcsin x}{\sqrt{1 - x^{2}}}$ 展开为麦克劳林级数.

分析 有两种展开方式：一是求得 $\frac{1}{\sqrt{1 - x^{2}}}$ 与 $\arcsin x$ 的展开式再作乘积；二是作直接展开，即先计算 $f^{(n)}(0),(n = 1,2,\ldots)$ ，再写出展开式.

解 用直接法.

由于

$$f'(x) = \frac{1}{1 - x^{2}} + \frac{x\arcsin x}{(1 - x^{2})\sqrt{1 - x^{2}}} = \frac{1}{1 - x^{2}} + \frac{x}{(1 - x^{2})}f(x)$$

于是，得到微分方程 $(1 - x^{2})f'(x) - xf(x) = 1$ ，对这个方程两边求 $n$ 阶导数，得

$$\left\lbrack (1 - x^{2})f^{(n + 1)}(x) - 2nxf^{(n)}(x) - n(n - 1)f^{(n - 1)}(x) \right\rbrack - \left\lbrack xf^{(n)}(x) + nf^{(n - 1)}(x) \right\rbrack = 0$$

令 $x = 0$ ，得到 $f^{(n + 1)}(0) = n^{2}f^{(n - 1)}(0)$ .其奇数阶导数

$$f^{(2n + 1)}(0) = (2n)^{2}f^{(2n - 1)}(0) = \ldots = \lbrack(2n)!!\rbrack^{2}f'(0) = 4^{n}(n!)^{2}$$

由于 $f(x)$ 是奇函数，则其偶数阶导数 $f^{(2n)}(0) = 0$ .

考虑 $f(x) = \frac{1}{\sqrt{1 - x^{2}}} \cdot \arcsin x$ 能够表示为两个幂级数的乘积，因此它可以表示为幂级数。由幂级数表达式的唯一性可知

$$f(x) = \sum_{n = 0}^{\infty}\frac{4^{n}(n!)^{2}}{(2n + 1)!}x^{2n + 1},x \in ( - 1,1)$$

在 $x = \pm 1$ 端点处 $f(x)$ 是间断的，故该幂级数的收敛域为区间 $( - 1,1)$ .

评注 在最后写出 $f(x)$ 的展开式时，利用了" $f(x)$ 能够表示为两个幂级数的乘积，因此它可以表示为幂级数"这样一个间接的手段。否则，需要证明 $f(x)$ 的泰勒公式的余项在区间 $( - 1,1)$ 上趋于0，这是很困难的。

例28 将 $f(x) = \frac{1 - x^{2}}{(1 - x)^{4}} + x\ln(\sqrt{x^{2} + 1} - x)$ 展开为 $x$ 的幂级数.

分析 由于 $f(x)$ 中的两项没法通过统一的求导或积分运算来化简, 所以可分别用先积分再求导与先求导再积分等恒等变形的方法来化简, 分别展开.

解

$$\begin{matrix}
f(x) = \left\lbrack \frac{x}{(1 - x)^{2}} \right\rbrack' - x\int_{0}^{x}\frac{dt}{\sqrt{t^{2} + 1}} \\
 = \left\lbrack x\left( \frac{1}{1 - x} \right)' \right\rbrack' - x\int_{0}^{x}\left\lbrack 1 + \sum_{n = 1}^{\infty}\frac{( - 1/2)( - 1/2 - 1)\cdots( - 1/2 - n + 1)}{n!}t^{2n} \right\rbrack dt \\
 = \left( x\sum_{n = 1}^{\infty}nx^{n - 1} \right)' - x\int_{0}^{x}\left\lbrack 1 + \sum_{n = 1}^{\infty}( - 1)^{n}\frac{(2n - 1)!!}{(2n)!!}t^{2n} \right\rbrack dt \\
 = \sum_{n = 0}^{\infty}(n + 1)^{2}x^{n} - x^{2} + \sum_{n = 2}^{\infty}( - 1)^{n}\frac{(2n - 3)!!}{(2n - 2)!!}\frac{x^{2n}}{2n - 1},(|x| < 1)
\end{matrix}$$

例29 已知 $\sum_{n = 1}^{\infty}\frac{1}{n^{2}} = \frac{\pi^{2}}{6}$ ,

（1）设 $f(x) = \sum_{n = 1}^{\infty}\frac{1}{n^{2}}x^{n}$ ，试证明 $f(x) + f(1 - x) + \ln x\ln(1 - x) = \frac{\pi^{2}}{6}(x \in (0,1))$ ；

(2) 计算积分 $I = \int_{0}^{1}\frac{1}{2 - x}\ln\frac{1}{x}dx$ .

分析 （1）记 $F(x) = f(x) + f(1 - x) + \ln x\ln(1 - x)$ ，只需验证 $F'(x) = 0$ ， $F( + 0) = \frac{\pi^{2}}{6}$

(2) 将被积函数作幂级数展开, 再逐项积分.

解（1）记 $F(x) = f(x) + f(1 - x) + \ln x\ln(1 - x)$ ，则

$$\begin{aligned}
F'(x) & = f'(x) - f'(1 - x) - \frac{\ln x}{1 - x} + \frac{\ln(1 - x)}{x} \\
 & = \frac{1}{x}\sum_{n = 1}^{\infty}\frac{x^{n}}{n} - \frac{1}{1 - x}\sum_{n = 1}^{\infty}\frac{(1 - x)^{n}}{n} - \frac{\ln x}{1 - x} + \frac{\ln(1 - x)}{x} \\
 & = - \frac{\ln(1 - x)}{x} + \frac{\ln x}{1 - x} - \frac{\ln x}{1 - x} + \frac{\ln(1 - x)}{x} = 0,
\end{aligned}$$

故

$F(x) = f(x) + f(1 - x) + \ln x\ln(1 - x) \equiv C$ (C为常数).

$$\text{又}f(0) = 0,f(1) = \sum_{n = 1}^{\infty}\frac{1}{n^{2}} = \frac{\pi^{2}}{6},\lim_{x \rightarrow 0^{+}}\ln x\ln(1 - x) = \lim_{x \rightarrow 0^{+}}( - x)\ln x = 0,$$

所以

$$f(x) + f(1 - x) + \ln x\ln(1 - x) = \frac{\pi^{2}}{6}$$

(2) 方法1 由于

$$f'(x) = \sum_{n = 1}^{\infty}\frac{x^{n - 1}}{n} = - \frac{1}{x}\ln(1 - x),f'\left( \frac{x}{2} \right) = - \frac{2}{x}\ln\left( 1 - \frac{x}{2} \right) = \frac{2}{x}\ln 2 - \frac{2}{x}\ln(2 - x),$$

则

$$I = \int_{0}^{1}\frac{1}{2 - x}\ln\frac{1}{x}dx\overset{2 - x = y}{=} - \int_{1}^{2}\frac{1}{y}\ln(2 - y)dy = \int_{1}^{2}\left\lbrack \frac{1}{2}f'\left( \frac{y}{2} \right) - \frac{1}{y}\ln 2 \right\rbrack dy = f(1) - \ln^{2}2 - f\left( \frac{1}{2} \right)$$

在①式中取 $x = \frac{1}{2}$ ，得

$$f\left( \frac{1}{2} \right) + f\left( \frac{1}{2} \right) + \left( \ln\frac{1}{2} \right)^{2} = \frac{\pi^{2}}{6},\quad f\left( \frac{1}{2} \right) = \frac{\pi^{2}}{12} - \frac{\ln^{2}2}{2},$$

所以

$$I = \int_{0}^{1}\frac{1}{2 - x}\ln\frac{1}{x}dx = \frac{\pi^{2}}{12} - \frac{\ln^{2}2}{2}$$

方法2

$$\begin{matrix}
I = \int_{0}^{1}\frac{1}{2 - x}\ln\frac{1}{x}dx\overset{2 - x = y}{=}\int_{2}^{1}\frac{1}{y}\ln(2 - y)dy = - \int_{1}^{2}\frac{\ln 2}{y}dy - \int_{1}^{2}\frac{\ln\left( 1 - \frac{y}{2} \right)}{y}dy \\
 = - \ln^{2}2 + \int_{1}^{2}{\sum_{n = 1}^{\infty}\frac{y^{n - 1}}{2^{n}n}}dy = - \ln^{2}2 + \sum_{n = 1}^{\infty}\frac{y^{n}}{2^{n}n^{2}}|_{1}^{2} \\
 = - \ln^{2}2 + \sum_{n = 1}^{\infty}\frac{1}{n^{2}} - \sum_{n = 1}^{\infty}\frac{(1/2)^{n}}{n^{2}} = - \ln^{2}2 + f(1) - f\left( \frac{1}{2} \right) = \frac{\pi^{2}}{12} - \frac{\ln^{2}2}{2}
\end{matrix}$$

评注 问题（2）中的两种解法没有本质上的差异，只是第二种方法更容易理解.

例 30 将 $f(x) = \ln(1 - 2x\cos\alpha + x^{2})$ 展开为 x 的幂级数.

分析 直接展开很困难，但 $f'(x)$ 是一个有理函数，可用待定系数法作展开；也可利用欧拉公式将 $f'(x)$ 拆分为部分分式再展开.

解 方法1 $f'(x) = \frac{- 2\cos\alpha + 2x}{1 - 2x\cos\alpha + x^{2}}$ ，设 $f'(x) = \sum_{n = 0}^{\infty}a_{n}x^{n}$ ，则

$$\begin{aligned}
 - 2\cos\alpha + 2x & = (1 - 2x\cos\alpha + x^{2}n)\sum_{n = 0}^{\infty}a_{n}x^{n} = \sum_{n = 0}^{\infty}a_{n}x^{n} - 2\cos\alpha\sum_{n = 0}^{\infty}a_{n}x^{n + 1} + \sum_{n = 0}^{\infty}a_{n}x^{n + 2} \\
 & = \sum_{n = 0}^{\infty}a_{n}x^{n} - 2\cos\alpha\sum_{n = 1}^{\infty}a_{n - 1}x^{n} + \sum_{n = 2}^{\infty}a_{n - 2}x^{n} \\
 & = a_{0} + (a_{1} - 2a_{0}\cos\alpha)x + \sum_{n = 2}^{\infty}(a_{n} - 2a_{n - 1}\cos\alpha + a_{n - 2})x^{n}
\end{aligned}$$

比较等式两边 x 同次幂的系数，得

$$\begin{matrix}
a_{0} = - 2\cos\alpha, \\
a_{1} - 2a_{0}\cos\alpha = 2, \\
a_{n} - 2a_{n - 1}\cos\alpha + a_{n - 2} = 0,(n \geq 2)
\end{matrix}$$

归纳可得

$$a_{n} = - 2\cos(n + 1)\alpha$$

对级数 $- \sum_{n = 0}^{\infty}2x^{n}\cos(n + 1)\alpha$ ，因为 $|x^{n}\cos(n + 1)\alpha| \leq |x|^{n}$ ， $|x| < 1$ 时级数绝对收敛；又 $x = \pm 1$ 时， $a_{n} \neq 0$ ，所以级数的收敛半径 $R = 1$ ，收敛域为 $( - 1,1)$ 。

这就证明了： $(1 - 2x\cos\alpha + x^{2})\sum_{n = 0}^{\infty}a_{n}x^{n} = - 2\cos\alpha + 2x$ ，（ $a_{n} = - 2\cos(n + 1)\alpha$ ）

所以
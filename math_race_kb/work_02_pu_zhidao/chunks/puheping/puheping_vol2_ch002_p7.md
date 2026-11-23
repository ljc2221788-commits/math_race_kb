chars=11676 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=7/11
解（1）因 $\sum_{n = 1}^{\infty}a_{n}^{2}$ 收敛， $\sum_{n = 1}^{\infty}\frac{1}{n^{2}}$ 收敛，而 $\left| \frac{a_{n}}{n} \right| \leq \frac{1}{2}\left( a_{n}^{2} + \frac{1}{n^{2}} \right)$ ，由比较判别法得 $\sum_{n = 1}^{\infty}\left| \frac{a_{n}}{n} \right|$ 收敛，故 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x^{n}$ 在 $x = \pm 1$ 时（绝对）收敛.

下面证明： $\forall x_{0},|x_{0}| > 1$ ，级数 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x_{0}^{n}$ 发散.

（反证）设 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x_{0}^{n}$ 收敛，则对 $\forall r$ ，只要 $|r| < |x_{0}|$ ，则 $\sum_{n = 1}^{\infty}\left| \frac{a_{n}}{n}r^{n} \right|$ 收敛，取 $r_{1}$ 使得 $1 < |r_{1}| < |r| < |x_{0}|$ . 由于 $\lim_{n \rightarrow \infty}a_{n}^{2} = 0,\lim_{n \rightarrow \infty}n\left| \frac{r_{1}}{r} \right|^{n} = 0$ ，所以 $n$ 充分大时， $|a_{n}| < 1,n\left| \frac{r_{1}}{r} \right|^{n} < 1$ 。于是

$$\left| a_{n}^{2}r_{1}^{n} \right| = \left| \frac{a_{n}}{n}r^{n} \right|\left| a_{n} \right|n\left| \frac{r_{1}}{r} \right|^{n} \leq \left| \frac{a_{n}}{n}r^{n} \right|,$$

故 $\sum_{n = 1}^{\infty}a_{n}^{2}r_{1}^{n}$ 收敛，此与 $\sum_{n = 1}^{\infty}a_{n}^{2}x^{n}$ 在 $|x| > 1$ 时发散矛盾，所以 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x^{n}$ 的收敛域为 $\lbrack - 1,1\rbrack$ .

（2）命题（1）的逆命题不成立. 反例 $a_{n} = \frac{1}{\sqrt{n}}$ ，则 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n}x^{n} = \sum_{n = 1}^{\infty}\frac{1}{n^{3/2}}x^{n}$ ，其收敛域为 $\lbrack - 1,1\rbrack$ ，但 $\sum_{n = 1}^{\infty}a_{n}^{2}x^{n} = \sum_{n = 1}^{\infty}\frac{1}{n}x^{n}$ 的收敛域为 $\lbrack - 1,1)$ .

例8 求幂级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}x^{2n + 1}}{n(2n - 1)}$ 的收敛域与和函数.

分析 这是幂级数缺项的情况（无偶次幂项），不能直接用收敛半径的计算公式，可用正项级数的比值判别法讨论其绝对收敛性，再确定收敛域；和函数可采用逐项求导与逐项积分的方法来计算.

解 由于 $\lim_{n \rightarrow \infty}\left| \frac{u_{n + 1}(x)}{u_{n}(x)} \right| = \lim_{n \rightarrow \infty}\left| \frac{\frac{( - 1)^{n}x^{2n + 3}}{(n + 1)(2n + 1)}}{\frac{( - 1)^{n - 1}x^{2n + 1}}{n(2n - 1)}} \right| = x^{2}$ ，所以当 $x^{2} < 1$ 时，级数收敛，当 $x^{2} > 1$ 时，级数发散.

易知 $x = \pm 1$ 时，级数均收敛，所以收敛域为\[-1,1\].

记 $S(x) = \sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}x^{2n}}{2n(2n - 1)},\quad x \in ( - 1,1)$ ，则

$$S'(x) = \sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}x^{2n - 1}}{2n - 1},\quad S^{''}(x) = \sum_{n = 1}^{\infty}( - 1)^{n - 1}x^{2n - 2} = \frac{1}{1 + x^{2}},$$

又 $S(0) = 0,S'(0) = 0$ ，所以

$$S'(x) = \int_{0}^{x}S^{''}(t)dt = \int_{0}^{x}\frac{1}{1 + t^{2}}dt = \arctan x,\quad S(x) = \int_{0}^{x}\arctan tdt = x\arctan x - \frac{1}{2}\ln\left( 1 + x^{2} \right)$$

原级数

$$\sum_{n = 1}^{\infty}\frac{( - 1)^{n - 1}x^{2n + 1}}{n(2n - 1)} = 2xS(x) = 2x\left\lbrack x\arctan x - \frac{1}{2}\ln\left( 1 + x^{2} \right) \right\rbrack$$

评注 （1）若幂级数有缺项，最好用正项级数的比值法或根值法讨论其绝对收敛性来确定收敛区间.

（2）用逐项求导或逐项积分的方法求幂级数的和函数时，可不必先确定其收敛区间，只要逐项求导或逐项积分后的幂级数（通常是几何级数）的收敛区间易求得，就可知道原级数的收敛区间（因为它们有相同的收敛区间）。例如该题中 $S''(x) = \sum_{n = 1}^{\infty}( - 1)^{n - 1}x^{2n - 2}$ 就是一个几何级数，其收敛区间为 $( - 1,1)$ ，只需确定在 $x = \pm 1$ 处原级数的敛散性，就可确定其收敛域。

例 9 设 $y = f(x)$ 由方程组 $\left\{ \begin{aligned}
x & = \sum_{n = 1}^{\infty}\frac{(t - 1)^{n}}{n} \\
y & = \sum_{n = 1}^{\infty}\frac{nl^{n - 1}}{2^{n}}
\end{aligned} \right.\$ 所确定，求 $\left. \ \frac{dy}{dx} \right|_{t = 1}$ .

分析 这是参数式函数的求导问题. 如果级数的和函数容易求得，则求出和函数后再求导；否则，应先求导再求和函数.

解 $\dot{x} = \sum_{n = 1}^{\infty}(t - 1)^{n - 1} = \frac{1}{1 - (t - 1)} = \frac{1}{2 - t}\quad(0 < t < 2)$

$$y = \sum_{n = 1}^{\infty}\frac{nt^{n - 1}}{2^{n}} = \left( \sum_{n = 1}^{\infty}\left( \frac{t}{2} \right)^{n} \right)_{t}' = \left( \frac{t/2}{1 - t/2} \right)_{t}' = \frac{2}{(2 - t)^{2}}( - 2 < t < 2) \Rightarrow \dot{y} = \frac{4}{(2 - t)^{3}}$$

则 $\frac{dy}{dx}|_{t = 1} = \frac{\dot{y}}{\dot{x}}|_{t = 1} = \frac{4}{(2 - t)^{2}}|_{t = 1} = 4.$

例 10 设函数 $F(x)$ 是函数 $f(x)$ 的一个原函数，且 $F(0) = 1,\quad F(x)f(x) = \cos 2x,\quad a_{n} = \int_{0}^{n\pi}|f(x)|$ $dx,(n = 1,2,\cdots)$ ，求幂级数 $\sum_{n = 2}^{\infty}\frac{a_{n}}{n^{2} - 1}x^{n}$ 的收敛域与和函数.

分析 计算积分得到 $a_{n}$ 的表达式，再讨论收敛域与和函数.

解 $F'(x) = f(x),F(x)F'(x) = \cos 2x,\int F(x)F'(x)dx = \int\cos 2xdx,F^{2}(x) = \sin 2x + C$ ，由 $F(0) = 1$ 知 $C = 1$ ， $F(x) = \sqrt{1 + \sin 2x} = |\cos x + \sin x|$

$$|f(x)| = \frac{|\cos 2x|}{|F(x)|} = \frac{|\cos^{2}x - \sin^{2}x|}{|\cos x + \sin x|} = |\cos x - \sin x|$$

$$\int_{0}^{\pi}|f(x)|dx = \int_{0}^{\frac{\pi}{4}}(\cos x - \sin x)dx + \int_{\frac{\pi}{4}}^{\pi}(\sin x - \cos x)dx = 2\sqrt{2}$$

因为 $|f(x)|$ 的周期为 $\pi$ ，则

$$a_{n} = \int_{0}^{n\pi}|f(x)|dx = n\int_{0}^{\pi}|f(x)|dx = 2n\sqrt{2}$$

于是， $\sum_{n = 2}^{\infty}\frac{a_{n}}{n^{2} - 1}x^{n} = 2\sqrt{2}\sum_{n = 2}^{\infty}\frac{n}{n^{2} - 1}x^{n}$ ，其收敛域为\[-1,1).

当 $x \neq 0$ 时，有

$$S(x) = \sum_{n = 2}^{\infty}\frac{a_{n}}{n^{2} - 1}x^{n} = \sqrt{2}\sum_{n = 2}^{\infty}\left( \frac{1}{n - 1} + \frac{1}{n + 1} \right)x^{n} = \sqrt{2}\left( x\sum_{n = 1}^{\infty}\frac{x^{n}}{n} + \frac{1}{x}\sum_{n = 3}^{\infty}\frac{x^{n}}{n} \right)$$

且 $S(0) = 0$ 。又因为 $\sum_{n = 1}^{\infty}\frac{x^{n}}{n} = - \ln(1 - x), - 1 \leq x < 1$ ，故当 $x \neq 0$ 时，

$$S(x) = \sqrt{2}\left\lbrack - x\ln(1 - x) + \frac{1}{x}\left( - \ln(1 - x) - x - \frac{x^{2}}{2} \right) \right\rbrack = - \sqrt{2}\left( \frac{1 + x^{2}}{x}\ln(1 - x) + 1 + \frac{x}{2} \right)$$

所以

$$S(x) = \left\{ \begin{matrix}
 - \sqrt{2}\left( \frac{1 + x^{2}}{x}\ln(1 - x) + 1 + \frac{x}{2} \right), & - 1 \leq x < 1 \\
0, & x = 0
\end{matrix}. \right.\ $$

例11 求级数 $\sum_{n = 3}^{\infty}\frac{1}{(n - 2)n2^{n}}$ 的和.

分析 比较常见的方法是构造适当的幂级数，将所求级数的值作为幂级数和函数的值来计算. 构造幂级数的方式可能不止一种，要以和函数容易计算为佳.

解 $\sum_{n = 3}^{\infty}\frac{1}{(n - 2)n2^{n}} = \sum_{n = 3}^{\infty}\left( \frac{1}{n - 2} - \frac{1}{n} \right)\frac{1}{2^{n + 1}} = \frac{1}{2^{3}}\sum_{n = 3}^{\infty}\frac{1}{n - 2} \cdot \frac{1}{2^{n - 2}} - \frac{1}{2}\sum_{n = 3}^{\infty}\frac{1}{n} \cdot \frac{1}{2^{n}}$

令 $S(x) = \frac{1}{2^{3}}\sum_{n = 3}^{\infty}\frac{1}{n - 2}x^{n - 2} - \frac{1}{2}\sum_{n = 3}^{\infty}\frac{1}{n}x^{n}$ ，则

$$S'(x) = \frac{1}{2^{3}}\sum_{n = 3}^{\infty}x^{n - 3} - \frac{1}{2}\sum_{n = 3}^{\infty}x^{n - 1} = \frac{1}{2^{3}} \cdot \frac{1}{1 - x} - \frac{1}{2} \cdot \frac{x^{2}}{1 - x} = \frac{3}{2^{3}} \cdot \frac{1}{1 - x} + \frac{1}{2}(1 + x),(|x| < 1)$$

积分，并注意 $S(0) = 0$ 得

所以

$$\begin{matrix}
S(x) = \frac{3}{2^{3}}\int_{0}^{x}\frac{dt}{1 - t} + \frac{1}{2}\int_{0}^{x}(1 + t)dt = - \frac{3}{2^{3}}\ln(1 - x) + \frac{1}{2}\left( x + \frac{1}{2}x^{2} \right) \\
\sum_{n = 3}^{\infty}\frac{1}{(n - 2)n2^{n}} = S\left( \frac{1}{2} \right) = \frac{5}{16} - \frac{3}{8}\ln 2
\end{matrix}$$

例 12 求 $\frac{1 + \frac{\pi^{4}}{5!} + \frac{\pi^{8}}{9!} + \frac{\pi^{12}}{13!} + \cdots}{\frac{1}{3!} + \frac{\pi^{4}}{7!} + \frac{\pi^{8}}{11!} + \frac{\pi^{12}}{15!} + \cdots}$ 之值.

分析 要分别求分子、分母的级数和是较困难的，但将分子与分母作适当的线性组合，使之容易求和，则原分式的值也就容易计算了.

解 易判定其分子、分母所对应的级数均收敛，设 p,q 分别是分子与分母的和，则

$$\begin{aligned}
p\pi - q\pi^{3} & = \left( \pi + \frac{\pi^{5}}{5!} + \frac{\pi^{9}}{9!} + \frac{\pi^{13}}{13!} + \ldots \right) - \left( \frac{\pi^{3}}{3!} + \frac{\pi^{7}}{7!} + \frac{\pi^{11}}{11!} + \frac{\pi^{15}}{15!} + \ldots \right) \\
 & = \pi - \frac{\pi^{3}}{3!} + \frac{\pi^{5}}{5!} - \frac{\pi^{7}}{7!} + \frac{\pi^{9}}{9!} - \frac{\pi^{11}}{11!} + \frac{\pi^{13}}{13!} - \frac{\pi^{15}}{15!} + \ldots = \sin\pi = 0
\end{aligned}$$

故 $p = q\pi^{2}$ ，即 $p/q = \pi^{2}$

评注 几个常见函数的泰勒展开式可参见本节"2. 函数的幂级数展开".

例 13 求证级数 $\sum_{n = 1}^{\infty}\frac{1 + \frac{1}{2} + \cdots + \frac{1}{n}}{(n + 1)(n + 2)}$ 收敛，并求其和.

分析 据 1.2 例 24 知 $1 + \frac{1}{2} + \cdots + \frac{1}{n}$ 与 $\ln n$ 是同阶无穷大，所以级数的收敛性由比较审敛法容易判定；级数的和可借助于幂级数的和函数来计算，也可利用其通项分母的特点作分式的拆分，化简部分和求极限.

解（1）证明级数收敛.

方法1 记 $a_{n} = 1 + \frac{1}{2} + \ldots + \frac{1}{n},u_{n} = \frac{a_{n}}{(n + 1)(n + 2)}$ ，则

$a_{n} = \ln n + C + \varepsilon_{n}$ ，其中 $C$ 为欧拉常数， $\lim_{n \rightarrow \infty}\varepsilon_{n} = 0.$ （见1.2例24）

因为 $\lim_{n \rightarrow \infty}\frac{u_{n}}{\frac{1}{n^{3/2}}} = \lim_{n \rightarrow \infty}\frac{a_{n}}{n^{\frac{1}{2}}\left( 1 + \frac{1}{n} \right)\left( 1 + \frac{2}{n} \right)} = 0$ ，而 $\sum_{n = 1}^{\infty}\frac{1}{n^{3/2}}$ 收敛，故 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

方法2 因为 $n$ 充分大时

$$0 < a_{n} = 1 + \frac{1}{2} + \ldots + \frac{1}{n} < 1 + \int_{1}^{n}\frac{1}{x}dx = 1 + \ln n < \sqrt{n},$$

所以 $u_{n} \leq \frac{\sqrt{n}}{(n + 1)(n + 2)} < \frac{1}{n^{3/2}}$ ，而 $\sum_{n = 1}^{\infty}\frac{1}{n^{3/2}}$ 收敛，所以 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

(2) 求级数的和.

方法1 令 $S(x) = \sum_{n = 1}^{\infty}\frac{a_{n}}{(n + 1)(n + 2)}x^{n + 2}$ ，显然级数在 $|x| \leq 1$ 时收敛。且有

$$\begin{matrix}
S^{''}(x) = \sum_{n = 1}^{\infty}a_{n}x^{n} = \sum_{n = 1}^{\infty}\left( \frac{x}{1} \cdot x^{n - 1} + \frac{x^{2}}{2} \cdot x^{n - 2} + \ldots + \frac{x^{n}}{n} \cdot 1 \right) = \left( \sum_{n = 1}^{\infty}\frac{x^{n}}{n} \right) \cdot \left( \sum_{n = 0}^{\infty}x^{n} \right) \\
 = \int_{0}^{x}\left( \sum_{n = 1}^{\infty}x^{n - 1} \right)dx \cdot \frac{1}{1 - x} = \frac{1}{1 - x}\int_{0}^{x}\frac{1}{1 - x}dx = - \frac{\ln(1 - x)}{1 - x},(|x| < 1)
\end{matrix}$$

由于 $S(0) = S'(0) = 0$ ，则

$$\begin{matrix}
S'(x) = - \int_{0}^{x}\frac{\ln(1 - t)}{1 - t}dt = \frac{1}{2}\lbrack\ln(1 - x)\rbrack^{2} \\
S(x) = \frac{1}{2}\int_{0}^{x}\lbrack\ln(1 - t)\rbrack^{2}dt = - \frac{1}{2}(1 - x)\lbrack\ln(1 - x)\rbrack^{2} + (1 - x)\ln(1 - x) + x \\
\text{原级数} = S(1 - 0) = 1
\end{matrix}$$

所以

方法2 对任意自然数 $n \geq 2$ ，级数的部分和

$$\begin{matrix}
S_{n} = \sum_{k = 1}^{n}\frac{1 + \frac{1}{2} + \cdots + \frac{1}{k}}{(k + 1)(k + 2)} = \sum_{k = 1}^{n}\frac{a_{k}}{(k + 1)(k + 2)} = \sum_{k = 1}^{n}\left( \frac{a_{k}}{k + 1} - \frac{a_{k}}{k + 2} \right) \\
 = \left( \frac{a_{1}}{2} - \frac{a_{1}}{3} \right) + \left( \frac{a_{2}}{3} - \frac{a_{2}}{4} \right) + \ldots + \left( \frac{a_{n - 1}}{n} - \frac{a_{n - 1}}{n + 1} \right) + \left( \frac{a_{n}}{n + 1} - \frac{a_{n}}{n + 2} \right) \\
 = \frac{1}{2}a_{1} + \frac{1}{3}(a_{2} - a_{1}) + \frac{1}{4}(a_{3} - a_{2}) + \ldots + \frac{1}{n + 1}(a_{n} - a_{n - 1}) - \frac{1}{n + 2}a_{n} \\
 = \left( \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \ldots + \frac{1}{n \cdot (n - 1)} \right) - \frac{1}{n + 2}a_{n} = 1 - \frac{1}{n} - \frac{1}{n + 2}a_{n}
\end{matrix}$$

因为 $0 < a_{n} < 1 + \ln n$ ，所以 $0 < \frac{a_{n}}{n + 2} < \frac{1 + \ln n}{n + 2}$ 且 $\lim_{n \rightarrow \infty}\frac{1 + \ln n}{n + 2} = 0.$

所以 $\lim_{n \rightarrow \infty}\frac{a_{n}}{n + 2} = 0$ ，于是 $S = \lim_{n \rightarrow \infty}S_{n} = 1 - 0 - 0 = 1$

评注 上面的（\*）式应用了两绝对收敛级数乘积的柯西法则：

$$\left( \sum_{n = 1}^{\infty}a_{n} \right)\left( \sum_{n = 1}^{\infty}b_{n} \right) = \sum_{n = 1}^{\infty}\left( a_{1}b_{n} + a_{2}b_{n - 1} + \ldots + a_{n}b_{1} \right)$$

例 14 求级数 $1 + \frac{x^{3}}{3!} + \frac{x^{6}}{6!} + \frac{x^{9}}{9!} + \cdots + \frac{x^{3n}}{(3n)!} + \cdots$ 的和函数.

分析 需先求级数的收敛区间，在收敛区间内逐项求导建立和函数所满足的微分方程，解方程可得和函数.

解 易求得级数的收敛区间为 $( - \infty, + \infty)$ .

记 $y(x) = 1 + \frac{x^{3}}{3!} + \frac{x^{6}}{6!} + \frac{x^{9}}{9!} + \cdots + \frac{x^{3n}}{(3n)!} + \cdots,$

则

$$y'(x) = \frac{x^{2}}{2!} + \frac{x^{5}}{5!} + \frac{x^{8}}{8!} + \ldots + \frac{x^{3n - 1}}{(3n - 1)!} + \ldots,\quad y^{''}(x) = x + \frac{x^{4}}{4!} + \frac{x^{7}}{7!} + \ldots + \frac{x^{3n - 2}}{(3n - 2)!} + \ldots$$

得

$$y^{''} + y' + y = \sum_{n = 0}^{\infty}\frac{x^{n}}{n!} = e^{x}$$

则有

$$\left\{ \begin{matrix}
y^{''} + y' + y = e^{x} \\
y(0) = 1,y'(0) = 0
\end{matrix} \right.\ $$

解该初值问题得

$$y = \frac{2}{3}e^{- \frac{1}{2}x}\cos\frac{\sqrt{3}}{2}x + \frac{1}{3}e^{x},x \in ( - \infty, + \infty).$$

评注（1）对 $y(x)$ 求 3 阶导数可得微分方程 $y'''(x) = y(x)$ ，对应的初值条件为 $y(0) = 1,\quad y'(0) = 0,$ $y''(0) = 0$ ，读者可验证该初值问题的解与上面的求解结果是一致的；

(2) 若幂级数的系数为分式, 且分母为阶乘形式, 求和函数问题往往能化为微分方程求解.

例15 设 $a_{1} = 1,a_{2} = 1,a_{n + 2} = 2a_{n + 1} + 3a_{n},n \geq 1$ ，求 $\sum_{n = 1}^{\infty}a_{n}x^{n}$ 的收敛半径及和函数.

分析 由 $a_{n}$ 所满足的递推式求出 $a_{n}$ 的表达式，再求级数的收敛半径与和函数；另一种方法是直接求极限 $\lim_{n \rightarrow \infty}\frac{a_{n + 1}}{a_{n}}$ 来得到收敛半径，由 $a_{n}$ 的递推式来建立和函数所满足的方程.
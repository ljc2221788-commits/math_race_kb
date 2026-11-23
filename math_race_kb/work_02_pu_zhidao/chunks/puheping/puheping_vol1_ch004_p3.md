chars=11660 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 3 章 一元函数积分学 | part=3/12
同理有 $\lim_{x \rightarrow x_{0}^{+}}f(x) = f(x_{0})$ ，从而f( )x 在 $x_{0}$ 点连续，矛盾.

例 22 计算 $\int\lbrack x\rbrack|\sin\pi x|dx(x \geq 0)$ ，其中\[x\]为取整函数.

分析 被积函数是分段函数，分段点是全体整数，但被积函数在这些点均连续，所以有原函数. 由$\int\lbrack x\rbrack\left| \sin\pi x \right|dx = \int_{0}^{x}\lbrack t\rbrack\left| \sin\pi t \right|dt + C$ ，将区间\[0, x\]内插入整数点，再分段积分即可.

$$\begin{aligned}
\text{解} & \int\lbrack x\rbrack|\sin\pi x|dx = \int_{0}^{x}\lbrack t\rbrack|\sin\pi t|dt + C \\
 & = \int_{0}^{1}\lbrack t\rbrack|\sin\pi t|dt + \int_{1}^{2}\lbrack t\rbrack|\sin\pi t|dt + \int_{2}^{3}\lbrack t\rbrack|\sin\pi t|dt + \ldots + \int_{\lbrack x\rbrack - 1}^{\lbrack x\rbrack}\lbrack t\rbrack|\sin\pi t|dt + \int_{\lbrack x\rbrack}^{x}\lbrack t\rbrack|\sin\pi t|dt + C \\
 & = 0 - \int_{1}^{2}\sin\pi tdt + 2\int_{2}^{3}\sin\pi tdt + \ldots + ( - 1)^{\lbrack x\rbrack - 1}(\lbrack x\rbrack - 1)\int_{\lbrack x\rbrack - 1}^{\lbrack x\rbrack}\sin\pi tdt + ( - 1)^{\lbrack x\rbrack}\lbrack x\rbrack\int_{\lbrack x\rbrack}^{x}\sin\pi tdt + C \\
 & = \frac{1}{\pi} \cdot 2 + \frac{2}{\pi} \cdot 2 + \ldots + \frac{( - 1)^{\lbrack x\rbrack}(\lbrack x\rbrack - 1)}{\pi} \cdot 2( - 1)^{\lbrack x\rbrack} + \frac{( - 1)^{\lbrack x\rbrack + 1}\lbrack x\rbrack}{\pi}(\cos\pi x - ( - 1)^{\lbrack x\rbrack}) + C \\
 & = \frac{\lbrack x\rbrack}{\pi}(\lbrack x\rbrack - ( - 1)^{\lbrack x\rbrack}\cos x\pi) + C
\end{aligned}$$

例 23 设 $y(x - y)^{2} = x$ ，求 $\int\frac{1}{x - 3y}dx$

分析 由所给的隐函数方程难以得到函数 $y = y(x)(\sharp\sharp x = x(x))$ 的显表达式，可将隐函数化为参数式函数，代入积分式化为对参变量的积分. 积分后再消去参数.

解 已知 $y(x - y)^{2} = x$ ，令 $x - y = t$ ，则 $y = x - t$ ，代入前式，得 $(x - t)t^{2} = x$ ，可得

$$x = \frac{t^{3}}{t^{2} - 1},y = \frac{t}{t^{2} - 1},dx = \frac{t^{2}(t^{2} - 3)}{(t^{2} - 1)^{2}}dt,$$

$$\begin{matrix}
\int\frac{dx}{x - 3y} = \int\frac{1}{\frac{t^{3}}{t^{2} - 1} - \frac{3t}{t^{2} - 1}} \cdot \frac{t^{2}(t^{2} - 3)}{(t^{2} - 1)^{2}}dt = \int\frac{t^{2} - 1}{t(t^{2} - 3)} \cdot \frac{t^{2}(t^{2} - 3)}{(t^{2} - 1)^{2}}dt = \int\frac{t}{t^{2} - 1}dt \\
 = \frac{1}{2}\ln|t^{2} - 1| + C = \frac{1}{2}\ln|(x - y)^{2} - 1| + C.
\end{matrix}$$

评注 该题所用方法的本质仍是换元积分法.

例 24 已知 $\int\frac{x^{2}dx}{\sqrt{1 - x^{2}}} = (Ax + B)\sqrt{1 - x^{2}} + K\int\frac{dx}{\sqrt{1 - x^{2}}}$ ，试确定常数 $A,B,K.$

分析 方程两边求导去掉积分号再作比较. 求导前考察函数的奇偶性会更为简单.

解 由于 $\frac{x^{2}}{\sqrt{1 - x^{2}}}$ 是(-1,1)内的偶函数，它的原函数除常数项外为奇函数，于是由已知等式知 $B = 0$

对已知等式两边关于x求导，得 $\frac{x^{2}}{\sqrt{1 - x^{2}}} = \frac{1}{\sqrt{1 - x^{2}}}(A + K - 2Ax^{2})$

比较方程两边同类项的系数得 $\left\{ \begin{matrix}
A + K = 0 \\
 - 2A = 1
\end{matrix} \right.\  \Rightarrow A = - \frac{1}{2},K = \frac{1}{2}.$

习题 3.1

1.计算积分：（1） $\int\frac{dx}{1 + \sin x + \cos x};$ （2） $\int\frac{dx}{\sqrt{2} + \sqrt{1 + x} + \sqrt{1 - x}}.$

2.计算积分：（1） $\int\frac{\ln(\tan x)}{\sin x\cos x}dx$ ； （2） $\int\frac{1 - \ln x}{\left( x - \ln x \right)^{2}}dx$

3.计算积分 $\int\max\{ x^{3},x^{2},1\} dx$

4.设不定积分 $\int xf(x)dx = \arcsin x + C$ ，求 $\int\frac{1}{f(x)}dx$

5.设不定积分 $\int\frac{x^{2} + ax + 2}{(x + 1)(x^{2} + 1)}dx$ 的结果中不含反正切函数，计算该不定积分.

6.计算积分：（1） $\int\frac{1}{x(x^{5} + 1)^{2}}$ dx ；（2） $\int\frac{x^{4} + 1}{x^{6} + 1}dx$

7.计算积分：（1） $\int\frac{1}{x\sqrt{x^{4} + 2x^{2} - 1}}dx$ ；（2） $\int\frac{1}{(1 + x^{4})^{4}\sqrt{1 + x^{4}}}dx$

8.计算积分 $\int\frac{\cos^{2}x}{\sin x + \sqrt{3}\cos x}dx$

9.计算下列积分

（1） $\int\frac{xe^{\arctan x}}{(1 + x^{2})^{\frac{3}{2}}}dx$ ；（2） $\int e^{\sin x}\frac{x\cos^{3}x - \sin x}{\cos^{2}x}dx$ ；（3） $\int\frac{\arcsin x}{x^{2}} \cdot \frac{1 + x^{2}}{\sqrt{1 - x^{2}}}dx.$

10.计算积分 $\int\ln\left( 1 + \sqrt{\frac{1 + x}{x}} \right)dx(x > 0)$

11.设F( )x 为f( )x 的原函数，当 $x \geq 0$ 时， $f(x)F(x) = \frac{xe^{x}}{2(1 + x)^{2}}$ ，已知 $F(0) = 1$ ，求 f ( ) x .

12.设y是由方程 $y^{3}(x + y) = x^{3}$ 所确定的隐函数，求 $\int\frac{dx}{y^{3}}$

## 3.2 定积分

## 1.变限积分函数及其导数

变限积分给出了函数与其原函数的关系，是一种很重要的函数形式. 在应用中以抽象函数形式居多，并且常涉及其导数的计算. 由于这类函数是以定积分形式呈现的，所以它又具有定积分的各种性质.

基本定理：设函数f( )x 在区间I上有定义， ${\mathit{Φ}}(x) = \int_{x_{0}}^{x}f(t)dt(x_{0} \in I)$ . 若f( )x 在区间I上可积，则 $\phi(x)$ 在区间I上连续；若f( )x 在I上连续，则Φ( )x 在I上可导，且 $\phi'(x) = f(x)$

例1 设函数f( )x 连续，且 $\int_{0}^{x}tf(2x - t)dt = \frac{1}{2}\arctan x^{2}$ ，已知 $f(1) = 1$ ，求 $\int_{1}^{2}f(x)dx$

分析 无论是想解出f( )x 或找到计算 $\int_{1}^{2}f(x)$ dx的方法都需对所给方程两端关于变量 x 求导数由于被积函数中含有变量x，需先作积分变量代换将其从被积函数中置换出来

解 令 $u = 2x - t,dt = - du$ ，则右端积分为

原等式为

$$\begin{aligned}
\int_{0}^{x}tf(2x - t)dt & = - \int_{2x}^{x}(2x - u)f(u)dt = 2x\int_{x}^{2x}f(u)du - \int_{x}^{2x}uf(u)du. \\
2x\int_{x}^{2x}f(u)du - \int_{x}^{2x}uf(u)du & = \frac{1}{2}\arctan x^{2}
\end{aligned}$$

等式两边对x求导，得 $2\overset{}{x}f(u)du + 2x\lbrack 2f(2x) - f(x)\rbrack - \lbrack 4xf(2x) - xf(x)\rbrack = \frac{x}{1 + x^{4}}$

即

$$2\int_{x}^{2x}f(u)du = \frac{x}{1 + x^{4}} + xf(x)$$

取x =1，可求得

$$\int_{1}^{2}f(x)dx = \frac{3}{4}.$$

评注 （1）变限积分函数的求导公式：

设 f ( ) x 连续， $\varphi(x),\psi(x)$ 可导，则

$$\left( \int_{\psi(x)}^{\varphi(x)}f(t)dt \right)' = f\lbrack\varphi(x)\rbrack \cdot \varphi'(x) - f\lbrack\psi(x)\rbrack \cdot \psi'(x)$$

（2）函数 $F(x) = \int_{\psi(x)}^{\varphi(x)}f(t,x)dt$ 的导数常有以下两种计算方式：

$1^{0}$ 作积分变量替换，使被积函数中不含有参变量x，再求导；

$2^{0}$ 若f( , )t x 与 ( , )f t x 在所讨论的区域内连续，则有

$$F'(x) = \int_{\psi(x)}^{\varphi(x)}f_{x}(t,x)dt + f(\varphi(x),x)\varphi'(x) - f(\psi(x),x)\psi'(x).$$

本例是按第1种方法来求的，若按第2种方法中的求导公式，则有

$$\frac{d}{dx}\int_{0}^{x}tf(2x - t)dt = 2\int_{0}^{x}tf'(2x - t)dt + xf(x)$$

例 2 设 f( )x 在 $( - \infty, + \infty)$ 连续，如果f( )x 为单调增加的奇函数，且 $F(x) = \int_{0}^{x}(2t - x)f(x - t)dt$ 试讨论F( )x 的奇偶性与单调性.

分析 考虑先换元，使被积函数中不含有变量x，再讨论函数的奇偶性与单调性

解 令 $x - t = u$ ，则

\$\$ F (x) = \\int\_ {x} \^ {0} (2 x - 2 u - x) f (u) \\mathrm{d} (- u) = x \\int\_ {0} \^ {x} f (u) \\mathrm{d} u - 2 \\int\_ {0} \^ {x} u f (u) \\mathrm{d} u\\tag{①} \$\$

f( )x 是奇函数，则

$$\begin{aligned}
F( - x) & = - x\int_{0}^{- x}f(u)du - 2\int_{0}^{- x}uf(u)du\overset{\text{令}u = - t}{=}x\int_{0}^{x}f( - t)dt - 2\int_{0}^{x}tf( - t)dt \\
 & = - x\int_{0}^{x}f(t)dt + 2\int_{0}^{x}tf(t)dt = - F(x)
\end{aligned}$$

F( )x 也是奇函数.

$$F'(x) = \int_{0}^{x}f(u)du + xf(x) - 2xf(x) = \int_{0}^{x}f(u)du - xf(x) = xf(\xi) - xf(x) < 0\quad(x > 0,0 < \xi < x)$$

所以F( )x 是单调减少函数.

评注 $\phi(x) = \int_{a}^{x}f(t)dt$ 与f( )t 的奇偶关系如下：

$1^{0}$ 若f (x)为奇函数，则Φ( )x 为偶函数（f (x)的全体原函数均为偶函数）；

$2^{0}$ 若函数f (x)为偶函数，则Φ( )x 为奇函数的充分必要条件为 $\phi(0) = 0$ ，即 $\int_{0}^{a}f(t)dt = 0$

根据这两条性质，本例中函数F( )x 的奇偶性也可直接由①式看出.

例3 设f (x)是以T为周期的连续函数，试证 $F(x) = \int_{a}^{x}\left( Tf(t) - \int_{0}^{T}f(t)dt \right)dt$ 也是以T为周期的函数.

分析 只需验证 $F(x + T) = F(x)$ . 推导中要抓住定积分 $\int_{0}^{T}f(t)dt$ 是常数这一概念，并注意周期函数在任意一个周期区间上的积分都相等

解 由于 $\int_{0}^{T}f(t)$ dt是一个常数，为书写简便记为k，则 $F(x) = \int_{a}^{x}\lbrack Tf(t) - k\rbrack dt$

从而

$$F(x + T) = \int_{a}^{x + T}\lbrack Tf(t) - k\rbrack dt = \int_{a}^{x}\lbrack Tf(t) - k\rbrack dt + \int_{x}^{x + T}\lbrack Tf(t) - k\rbrack dt$$

不难验证， $\varphi(t) = Tf(t) - k$ 也以T为周期，利用 $\int_{a}^{a + T}\varphi(t)dt = \int_{0}^{T}\varphi(t)dt$ ，得

$$F(x + T) = F(x) + \int_{0}^{T}\lbrack Tf(t) - k\rbrack dt = F(x)$$

因此，F( )x 以T为周期.

评注 设f (x)是以T为周期的连续函数， $F(x) = \int_{0}^{x}f(t)dt$ ，则F( )x 的周期性如下：

$1^{0}F(x)$ 是以T为周期的连续函数的充分必要条件为 $\int_{0}^{T}f(t)dt = 0$

$2^{0}$ 如果 $\int_{0}^{T}f(t)dt \neq 0$ 则F( )x 可表示成一线性函数与以T为周期的周期函数之和. 即

$$F(x) = \int_{0}^{x}f(t)dt = \int_{0}^{x}\left( f(t) - \frac{k}{T} \right)dt + \frac{k}{T}x$$

其中 $k = \int_{0}^{T}f(t)$ dt

例 4 设 $F(x) = - \frac{1}{2}(1 + \mathbf{e}^{- 1}) + \int_{- 1}^{1}|x - t|\mathbf{e}^{- t^{2}}dt$ ，判断函数F( )x 在区间(-1, 1)内有几个零点.

分析 用介值定理判断函数零点的存在性，用单调性判断零点的个数. 为判断函数值与导数的符号，需将积分化简. 为此，需将被积函数的分段点t x= 插入积分区间作分段积分.

解

$$\begin{aligned}
F(x) & = - \frac{1}{2}(1 + e^{- 1}) + \int_{- 1}^{x}(x - t)e^{- t^{2}}dt + \int_{x}^{1}(t - x)e^{- t^{2}}dt \\
 & = - \frac{1}{2}(1 + e^{- 1}) + x\int_{- 1}^{x}e^{- t^{2}}dt - \int_{- 1}^{x}te^{- t^{2}}dt + \int_{x}^{1}te^{- t^{2}}dt - x\int_{x}^{1}te^{- t^{2}}dt \\
 & = - \frac{1}{2} - \frac{3}{2}e^{- 1} + e^{- x^{2}} + x\int_{- 1}^{0}e^{- t^{2}}dt + x\int_{1}^{0}e^{- t^{2}}dt + 2x\int_{0}^{x}e^{- t^{2}}dt \\
 & = - \frac{1}{2} - \frac{3}{2}e^{- 1} + e^{- x^{2}} + 2x\int_{0}^{x}e^{- t^{2}}dt
\end{aligned}$$

由于 $e^{- x^{2}}$ 是偶函数，所以 $\int_{0}^{x}\ e^{- t^{2}}dt$ 是奇函数， $2x\int_{0}^{x}\mathbf{e}^{- t^{2}}dt$ 是偶函数，于是知F( )x 为偶函数

又注意到： $F(0) = \frac{1}{2} - \frac{3}{2}e^{- 1} = \frac{e - 3}{2e} < 0,$

$$F(1) = - \left( \frac{1}{2} + \frac{1}{2e} \right) + 2\int_{0}^{t}e^{- t^{2}}dt > - \left( \frac{1}{2} + \frac{1}{2e} \right) + 2\int_{0}^{t}e^{- t}dt = \frac{3}{2} - \frac{5}{2e} > 0$$

$$F'(x) = - 2xe^{- x^{2}} + 2xe^{- x^{2}} + 2\int_{0}^{x}e^{- t^{2}}dt = 2\int_{0}^{x}e^{- t^{2}}dt > 0(\text{当}x > 0\text{时}).$$

因此，函数F( )x 在区间(0, 1)内有且仅有一个零点；又F( )x 为偶函数，所以F( )x 在区间(-1, 0)内同样有且仅有一个零点. 于是知函数F( )x 在区 $\dot{\left. \ \overline{H} \right.\ }( - 1,1)$ 内有且仅有两个零点.

例 5 设f (x)对任意 x 及 a 满足 $\frac{1}{2a}\int_{x - a}^{x + a}f(t)dt = f(x)(a \neq 0)$ ，证明f (x)是线性函数.

分析 只需证f′( )x =常数. 要得到f (x)可导，由所给关系式须证f (x)连续.

证明 首先，若f (x)在区间I上可积，则 $F(x) = \int_{a}^{x}f(t)dt$ 在区间I上连续

因为可积函数一定有界，则存在常数 $M > 0$ ，使得 $\forall x \in I$ $\left| f(x) \right| < M$

所以，当 $\Delta x > 0$ 时，有

$$\begin{aligned}
|\Delta F| & = \left| F(x + \Delta x) - F(x) \right| = \left| \int_{a}^{x + \Delta x}f(t)dt - \int_{a}^{x}f(t)dt \right| \\
 & = \left| \int_{x}^{x + \Delta x}f(t)dt \right| \leq \int_{x}^{x + \Delta x}|f(t)|dt < M\Delta x
\end{aligned}$$

得到 $\lim_{\Delta x \rightarrow 0}\Delta F = 0$

当 $\Delta x < 0$ 时，只需将积分 $\left. \parallel\int_{x}^{x + \Delta x}f(t)dt \right.\parallel$ 中的上下限交换即可，仍有 $\lim_{\Delta x \rightarrow 0}\Delta F = 0$ .从而函数$\int_{x - a}^{x + a}f(t)dt$ 连续，由所给等式得到f (x)连续并且可导.

由 $\int_{x - a}^{x + a}f(t)dt = 2af(x)$ ，两边对a求导得

$$f(x + a) + f(x - a) = 2f(x),$$

再对a求导得

$$f'(x + a) - f'(x - a) = 0,$$

取 $a = x$ 得 $f'(2x) = f'(0)$ ，所以 $f'(x)$ 为常数，记 $f'(x) = k$ ，则 $f(x) = kx + c$

例6 求极限 $\lim_{x \rightarrow 0}\frac{\int_{0}^{x}\left\lbrack \int_{0}^{u^{2}}\arctan(1 + t)dt \right\rbrack du}{\sin x\int_{0}^{1}\tan(xt)^{2}dt}$

分析 极限是 $\frac{0}{0}$ 型，可用洛必达法则. 为便于分母求导，需作积分变量代换.

解 令 $\nu = xt$ ，则 $\int_{0}^{1}\tan(xt)^{2}dt = \frac{1}{x}\int_{0}^{x}\tan\nu^{2}d\nu$

$$\begin{aligned}
\text{原式} & = \lim_{x \rightarrow 0}\frac{\int_{0}^{x}\left\lbrack \int_{0}^{u^{2}}\arctan(1 + t)dt \right\rbrack du}{\frac{\sin x}{x}\int_{0}^{x}\tan v^{2}dv} = \lim_{x \rightarrow 0}\frac{\int_{0}^{x}\left\lbrack \int_{0}^{u^{2}}\arctan(1 + t)dt \right\rbrack du}{\int_{0}^{x}\tan v^{2}dv} \\
 & = \lim_{x \rightarrow 0}\frac{\int_{0}^{x^{2}}\arctan(1 + t)dt}{\tan x^{2}} = \lim_{x \rightarrow 0}\frac{2x\arctan(1 + x^{2})}{2x\sec^{2}x^{2}} = \frac{\pi}{4}
\end{aligned}$$

例7 计算极限 $\lim_{x \rightarrow + \infty}\frac{\int_{0}^{x}\left| \sin t \right|dx}{x}$

分析 由于 $\lim_{x + \infty}\frac{|\sin x|}{1}$ 不存在， 故不能用洛必达法则. 注意到\|sinx\|是以π为周期的函数，可将积分作适当的放大与缩小再用夹逼准则求极限.

解 对任意 $x > 0,\exists n \in \mathbf{N}$ ，使 $n\pi \leq x < (n + 1)\pi$ ，于是

$$\int_{0}^{n\pi}|\sin t|dt \leq \int_{0}^{x}|\sin t|dt \leq \int_{0}^{(n + 1)\pi}|\sin t|dt$$

由于 $\int_{0}^{n\pi}\left| \sin t \right|dt = n\int_{0}^{\pi}\sin tdt = 2n$ ，由上式得 $2n \leq \int_{0}^{x}|\sin t|dt \leq 2(n + 1)$ ，从而

$$\frac{2n}{(n + 1)\pi} \leq \frac{\int_{0}^{x}|\sin t|dx}{x} \leq \frac{2(n + 1)}{n\pi}$$

利用夹逼原理得

$$\lim_{x \rightarrow + \infty}\frac{\int_{0}^{x}|\sin t|dx}{x} = \frac{2}{\pi}.$$

评注 涉及积分变限函数的极限问题，通常有以下三种处理方式：

（1）用洛必达法则计算极限；

（2）用积分中值定理去掉积分号求极限；

（3）将积分作放大与缩小，利用夹逼原理求极限.

例 8 设 $f(x) \in C\lbrack - 1,1\rbrack$ ，求 $\lim_{h0^{+}}\int_{- 1}^{1}\frac{h}{h^{2} + x^{2}}f(x)$ dx .

分析 由于 $f(x)$ 为抽象函数，无法先作积分运算，可考虑用积分中值定理去掉积分号再求极限.

解 若直接利用积分中值定理，则无法确定其极限过程中中值的变化规律，极限也就无法确定. 为此可作以下运算

$$\int_{- 1}^{1}\frac{h}{h^{2} + x^{2}}f(x)dx = \int_{- 1}^{- \sqrt{h}}\frac{h}{h^{2} + x^{2}}f(x)dx + \int_{- \sqrt{h}}^{\sqrt{h}}\frac{h}{h^{2} + x^{2}}f(x)dx + \int_{\sqrt{h}}^{1}\frac{h}{h^{2} + x^{2}}f(x)dx$$

由于 $f(x) \in C\lbrack - 1,1\rbrack$ ，当 $h > 0$ 时，利用积分第一中值定理得
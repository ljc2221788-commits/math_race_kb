chars=11549 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 3 章 一元函数积分学 | part=4/12
$$\begin{aligned}
 & \int_{- 1}^{1}\frac{h}{h^{2} + x^{2}}f(x)dx = f(\xi_{1})\int_{- 1}^{- \sqrt{h}}\frac{h}{h^{2} + x^{2}}dx + f(\xi_{2})\int_{- \sqrt{h}}^{\sqrt{h}}\frac{h}{h^{2} + x^{2}}dx + f(\xi_{3})\int_{\sqrt{h}}^{1}\frac{h}{h^{2} + x^{2}}dx \\
 & \quad\quad = f(\xi_{1})\arctan\frac{x}{h}|_{- 1}^{- \sqrt{h}} + f(\xi_{2})\arctan\frac{x}{h}|_{- \sqrt{h}}^{\sqrt{h}} + f(\xi_{3})\arctan\frac{x}{h}|_{\sqrt{h}}^{1} \\
 & \quad\quad(\text{其中} - 1 \leq \xi_{1} \leq - \sqrt{h} \leq \xi_{2} \leq \sqrt{h} \leq \xi_{3} \leq 1)
\end{aligned}$$

利用f( )x 在\[-1, 1\]上的连续性与有界性，有

$$\lim_{h \rightarrow 0^{+}}f(\xi_{1})\arctan\frac{x}{h}|_{- 1}^{- \sqrt{h}} = \lim_{h \rightarrow 0^{+}}f(\xi_{1})\left\lbrack \arctan\frac{1}{h} - \arctan\frac{1}{\sqrt{h}} \right\rbrack = 0,$$

$$\lim_{h \rightarrow 0^{+}}f\left( \xi_{3} \right)\arctan\frac{x}{h}|_{\sqrt{h}}^{1} = \lim_{h \rightarrow 0^{+}}f\left( \xi_{3} \right)\left\lbrack \arctan\frac{1}{h} - \arctan\frac{1}{\sqrt{h}} \right\rbrack = 0,$$

$$\lim_{h \rightarrow 0^{+}}f(\xi_{2})\arctan\frac{x}{h}|_{- \sqrt{h}}^{\sqrt{h}} = \lim_{h \rightarrow 0^{+}}f(\xi_{2})2\arctan\frac{1}{\sqrt{h}} = \pi f(0).$$

所以

$$\lim_{h \rightarrow 0^{+}}\int_{- 1}^{1}\frac{h}{h^{2} + x^{2}}f(x)dx = \pi f(0)$$

评注 要注意，该题的以下做法是错误的：

$$\lim_{h \rightarrow 0^{+}}\int_{- 1}^{1}\frac{h}{h^{2} + x^{2}}f(x)dx = \int_{- 1}^{1}\lim_{h \rightarrow 0^{+}}\frac{h}{h^{2} + x^{2}}f(x)dx = \int_{- 1}^{1}0dx = 0.$$

原因是被积函数函数 $g(x,h) = \frac{h}{h^{2} + x^{2}}f(x)$ 在点(0,0)不连续，所以不能直接将极限符号与积分号作交换.

关于极限符号与积分号的可交换性，有以下相关的"含参变量积分"结论：

定理 记 $D = \lbrack a,b\rbrack \times \lbrack c,d\rbrack$ ，若 $f \in C(D)$ ，则 $F(y) = \int_{a}^{b}f(x,y)$ d x 在 $\lbrack c,d\rbrack$ 上连续.

从而 $\lim_{y \rightarrow y_{0}}\int_{a}^{b}f(x,y)dx = \int_{a}^{b}\lim_{y \rightarrow y_{0}}f(x,y)dx,\forall y_{0} \in \lbrack c,d\rbrack.$

例 9 设 $f(x)$ 是正值连续函数，且

$$g(x) = \left\{ \begin{matrix}
\frac{\int_{0}^{x}tf(t)dt}{\int_{0}^{x}f(t)dt}, & x \neq 0 \\
0, & x = 0
\end{matrix}, \right.\ $$

求 $g'(x)$ ，并问 $g'(x)$ 是否是连续函数？

分析 分段函数在分段点的导数要用定义作计算. $g'(x)$ 在x = 0的连续性只需考察 $\lim_{x \rightarrow 0}g'(x) = g'(0)$ 是否成立.

解 当x ≠ 0时，

$$g'(x) = \frac{xf(x)\int_{0}^{x}f(t)dt - f(x)\int_{0}^{x}tf(t)dt}{\left\lbrack \int_{0}^{x}f(t)dt \right\rbrack^{2}}$$

又

$$\begin{aligned}
 & g'(0) = \lim_{x \rightarrow 0}\frac{g(x) - g(0)}{x - 0} = \lim_{x \rightarrow 0}\frac{\int_{0}^{x}tf(t)dt}{x\int_{0}^{x}f(t)dt} = \lim_{x \rightarrow 0}\frac{xf(x)}{xf(x) + \int_{0}^{x}f(t)dt} \\
 & \quad\quad = \lim_{x \rightarrow 0}\frac{xf(x)}{xf(x) + xf(\xi_{1})} = \frac{1}{2}\quad(0 < \xi_{1} < x) \\
 & \lim_{x \rightarrow 0}g'(x) = \lim_{x \rightarrow 0}\frac{xf(x)\int_{0}^{x}f(t)dt - f(x)\int_{0}^{x}tf(t)dt}{\left\lbrack \int_{0}^{x}f(t)dt \right\rbrack^{2}} \\
 & \quad\quad = \lim_{x \rightarrow 0}\frac{x^{2}f(x)f(\xi_{1}) - f(x)f(\xi_{2})\int_{0}^{x}tdt}{x^{2}f^{2}(\xi_{1})}\quad(\xi_{1},\xi_{2}\text{在}0\text{与}x\text{之间}) \\
 & \quad\quad = \lim_{x \rightarrow 0}\frac{x^{2}f(x)f(\xi_{1}) - \frac{1}{2}x^{2}f(x)f(\xi_{2})}{x^{2}f^{2}(\xi_{1})} = \frac{1}{2}.
\end{aligned}$$

所以， $g'(x) = \frac{xf(x)\int_{0}^{x}f(t)dt - f(x)\int_{0}^{x}tf(t)dt}{\left\lbrack \int_{0}^{x}f(t)dt \right\rbrack^{2}},\ x \neq 0\ ;\ g'(0) = \frac{1}{2}$ . 且 $g'(x)$ 是连续的.

例 10 设 $f(x) = \int_{0}^{x}\left( 1 + \frac{(x - t)}{1!} + \frac{(x - t)^{2}}{2!} + \cdots + \frac{(x - t)^{n - 1}}{(n - 1)!} \right)e^{nt}dt$ ，求 $f^{(n)}(x)$

分析 记 $\varphi_{k}(x) = \int_{0}^{x}\frac{(x - t)^{k}}{k!}e^{nt}dt$ ，易发现 $\varphi_{k}'(x) = \varphi_{k - 1}(x)$ . 因此，问题归结为 $\varphi_{0}(x)$ 的导数计算.解 设 $\varphi_{k}(x) = \int_{0}^{x}\frac{(x - t)^{k}}{k!}e^{nt}dt$ ，当 $k > 0$ 时，

$$\varphi_{k}'(x) = \int_{0}^{x}\frac{\partial}{\partial x}\left( \frac{(x - t)^{k}}{k!}e^{nt} \right)dt = \int_{0}^{x}\frac{(x - t)^{k - 1}}{(k - 1)!}e^{nt}dt = \varphi_{k - 1}(x),$$

而 $\varphi_{0}(x) = \int_{0}^{x}e^{nt}dt = \frac{e^{nx} - 1}{n}$ . 所以对于 $n > k$ ，有

$$\lbrack\varphi_{k}(x)\rbrack^{(n)} = \lbrack\varphi_{k - 1}(x)\rbrack^{(n - 1)} = \ldots = \lbrack\varphi_{0}(x)\rbrack^{(n - k)} = n^{n - k - 1}e^{nx}.$$

由此可得

$$f^{(n)}(x) = \left\lbrack \varphi_{0}(x) + \varphi_{1}(x) + \ldots + \varphi_{n - 1}(x) \right\rbrack^{(n)} = \left( n^{n - 1} + n^{n - 2} + \ldots + n + 1 \right)e^{nx} = \left\{ \begin{matrix}
\frac{n^{n} - 1}{n - 1}e^{nx}, & \text{当}n \neq 1 \\
e^{x}, & \text{当}n = 1
\end{matrix}. \right.\ $$

评注 题中 $\varphi_{k}'(x)$ 的计算用到了例1评注（2）中的公式.

## 2.定积分的计算

一般来说，定积分的计算只要求出被积函数的一个原函数，再用牛顿-莱布尼茨公式即可得出结果.在不定积分部分我们已较详尽的介绍了各种寻找原函数的方法（积分法），但定积分还有它的一些特殊性. 如：积分对区间的可加性；积分与积分变量的选取无关；换元积分要同时改变积分限等. 这些特性进一步丰富了定积分的计算，使我们在处理分段函数的积分，对称区间上奇偶函数的积分，周期函数的积分等就更为方便；同时利用换元积分还可导出许多有意义的积分恒等式. 学习中，我们要留意这些不同于不定积分的地方.

例 11 设 $f(x) \in C\lbrack - \pi,\pi\rbrack$ ，且 $f(x) = \frac{x}{1 + \cos^{2}x} + \int_{- \pi}^{\pi}f(x)\sin xdx$ ，求 $f(x)$

分析 只需算出 f(x)表达式中的常数 $\int_{- \pi}^{\pi}f(x)\sin xdx$ . 因而在函数表达式两边乘以sinx后，在$\lbrack - \pi,\pi\rbrack$ 上积分即可求得.

解 记 $\int_{- \pi}^{\pi}f(x)\sin xdx = l$ ，将 $f(x) = \frac{x}{1 + \cos^{2}x} + l$ 两边乘以sin x后，在 $\lbrack - \pi,\pi\rbrack$ 上积分，有

$$\begin{aligned}
\int_{- \pi}^{\pi}f(x)\sin xdx & = \int_{- \pi}^{\pi}\frac{x\sin x}{1 + \cos^{2}x}dx + \int_{- \pi}^{\pi}l \cdot \sin xdx = 2\int_{0}^{\pi}\frac{x\sin x}{1 + \cos^{2}x}dx + 0 \\
 & = 2 \cdot \frac{\pi}{2}\int_{0}^{\pi}\frac{\sin x}{1 + \cos^{2}x}dx = - \pi\arctan(\cos x)|_{0}^{\pi} = \frac{\pi^{2}}{2} \\
f(x) & = \frac{x}{1 + \cos^{2}x} + \frac{\pi^{2}}{2}
\end{aligned}$$

故

评注 在确定区间或区域上的积分（如定积分、重积分、线面积分等）都是一个常数，明确这一点有助于问题的解决.

例12 已知f( )x 是微分方程 $xf'(x) - f(x) = \sqrt{2x - x^{2}}$ 满足初始条件f(1) 0= 的特解. 求 $\int_{0}^{1}f(x)dx$

分析 先求出f( )x 再积分，这是基本思路，但求f( )x 需解微分方程，比较麻烦. 若利用所给条件作分部积分就容易计算了.

解 $\int_{0}^{1}{f(x)dx} = xf(x){|_{0}}^{1} - \int_{0}^{1}{xf'(x)dx} = - \int_{0}^{1}\left\lbrack f(x) + \sqrt{2x - x^{2}} \right\rbrack dx$

于是 $\int_{0}^{1}f(x)dx = - \frac{1}{2}\int_{0}^{1}\sqrt{2x - x^{^{2}}}dx = - \frac{1}{2}\int_{0}^{1}\sqrt{1 - (x - 1)^{^{2}}}dx\overset{x - 1 = \sin x}{= -} - \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\cos^{2} \cdot xdx = - \frac{\pi}{8}.$

例 13 设 f ( ) x 在 $\left\lceil 0,\frac{\pi}{2} \right\rceil$ 上连续，求 $\int_{0}^{\frac{\pi}{2}}\frac{f(\sin x)}{f(\cos x) + f(\sin x)}dx$

分析 由于f( )x 是一个抽象函数形式，没法直接计算积分，而sinx与cosx 互为余函数，通过变量代换 $x = \frac{\pi}{2} - t$ 可以做到相互转换，转换后的积分式与原积分式相加就可化简被积函数从而算出积分.

解 因为 $\int_{0}^{\frac{\pi}{2}}\frac{f(\sin x)}{f(\cos x) + f(\sin x)}dx\frac{\sin^{\frac{\pi}{2} - u}}{2} - \int_{\frac{\pi}{2}}^{0}\frac{f(\cos u)}{f(\cos u) + f(\sin u)}dx = \int_{0}^{\frac{\pi}{2}}\frac{f(\cos x)}{f(\cos x) + f(\sin x)}dx,$ 以 $I = \frac{1}{2}\left\lbrack \int_{0}^{\frac{\pi}{2}}\frac{f(\sin x)}{f(\cos x) + f(\sin x)}dx + \int_{0}^{\frac{\pi}{2}}\frac{f(\cos x)}{f(\cos x) + f(\sin x)}dx \right\rbrack = \frac{\pi}{4}.$

所以

评注 （1）赋予f( )x 的具体形式可得到一些相关的积分结果. 如

$$\begin{aligned}
 & \int_{0}^{\frac{\pi}{2}}\frac{e^{\sin x}}{e^{\sin x} + e^{\cos x}}dx = \frac{\pi}{4};\int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + (\tan x)^{\alpha}} = \int_{0}^{\frac{\pi}{2}}\frac{(\cos x)^{\alpha}}{(\cos x)^{\alpha} + (\sin x)^{\alpha}}dx = \frac{\pi}{4}; \\
 & \quad\quad\int_{0}^{+ \infty}\frac{dx}{(1 + x^{2})(1 + x^{\alpha})}\overset{\text{令}x = \tan t}{=}\int_{0}^{\frac{\pi}{2}}\frac{dt}{1 + (\tan t)^{\alpha}} = \frac{\pi}{4}.\text{等}
\end{aligned}$$

（2）该题的特点是，被积函数的分母有两项，分子是分母中的一项. 作积分变量代换时，要善于

设计，使分子变为分母中的另一项，而分母与积分区间均不变（上、下限可能互换）. 其一般情况为：

因此

$$\begin{aligned}
\int_{a}^{b}\frac{f(x)dx}{f(x) + f(a + b - x)} & \overset{a + b - x = t}{=}\int_{a}^{b}\frac{f(a + b - t)}{f(t) + f(a + b - t)}dt, \\
I = \frac{1}{2}\int_{a}^{b}dx = \frac{b - a}{2}.
\end{aligned}$$

例14 计算积分 $\int_{0}^{\frac{\pi}{4}}\frac{1 - \sin 2x}{1 + \sin 2x},$ dx .

分析 作变量代换 $x = \frac{\pi}{4} - t$ 可保持积分区间 $\left\lbrack 0,\frac{\pi}{4} \right\rbrack$ 不变，将被积函数化为余弦形式再用半角公式化简积分；也可直接用半角公式来化简积分.

解 方法 1 令 $x = \frac{\pi}{4} - t$ ，则

$$\begin{aligned}
\text{原式} & = \int_{0}^{\frac{\pi}{4}}\frac{1 - \sin 2\left( \frac{\pi}{4} - x \right)}{1 + \sin 2\left( \frac{\pi}{4} - x \right)}dx = \int_{0}^{\frac{\pi}{4}}\frac{1 - \cos 2x}{1 + \cos 2x}dx = \int_{0}^{\frac{\pi}{4}}\frac{\sin^{2}x}{\cos^{2}x}dx \\
 & = \int_{0}^{\frac{\pi}{4}}(\sec^{2}x - 1)dx = (\tan x - x)|_{0}^{\frac{\pi}{4}} = 1 - \frac{\pi}{4}.
\end{aligned}$$

$$\begin{aligned}
\int_{0}^{\frac{\pi}{4}}\frac{1 - \sin 2x}{1 + \sin 2x}dx & = \int_{0}^{\frac{\pi}{4}}\frac{(\sin x - \cos x)^{2}}{(\sin x + \cos x)^{2}}dx = \int_{0}^{\frac{\pi}{4}}(\sin x - \cos x)d\left( \frac{1}{\sin x + \cos x} \right) \\
 & = \left. \ \frac{\sin x - \cos x}{\sin x + \cos x} \right|_{0}^{\frac{\pi}{4}} - \int_{0}^{\frac{\pi}{4}}dx = 1 - \frac{\pi}{4}.
\end{aligned}$$

评注 方法1中的代换比较常见（它特别适用于三角函数式的积分），其一般形式为：

$$\int_{0}^{a}f(x)dx = = = \int_{0}^{a}f(a - t)dt$$

由此还可得到较常用的积分公式：

$$\int_{0}^{a}f(x)dx = \frac{1}{2}\int_{0}^{a}\lbrack f(x) + f(a - x)\rbrack dx.$$

例15 计算积分 $\int_{0}^{1}\frac{\arcsin\sqrt{x}}{\sqrt{x(1 - x)}}$ dx .

分析 容易想到作变量代换 $t = \arcsin\sqrt{x}$ ，但用上题给出的积分公式会更简单.

解

$$\begin{matrix}
I = \frac{1}{2}\int_{0}^{1}\frac{\arcsin\sqrt{x} + \arcsin\sqrt{1 - x}}{\sqrt{x(1 - x)}}dx \\
 = \frac{\pi}{4}\int_{0}^{1}\frac{1}{\sqrt{x(1 - x)}}dx\left( \because\arcsin t + \arcsin\sqrt{1 - t^{2}} = \frac{\pi}{2} \right) \\
 = \frac{\pi^{2}}{4}.
\end{matrix}$$

评注 该题最简单的方法是作凑微分

$$I = 2\int_{0}^{1}\arcsin\sqrt{x}darcsin\sqrt{x}.$$

例 16 计算 $\int_{0}^{1}\frac{\ln(1 + x)}{1 + x^{2}}dx$

分析 由被积函数分母的形式会想到作变量代换 \$x = t \$ ，将被积函数化为三角函数形式后再根据对应的积分区间作适当的换元，得到计算积分的方法；也可直接利用例14题评注中的公式作计算

解 方法 1 令 \$x = t \$ ，则 $dx = \sec^{2}tdt$ ，于是

$$I = \int_{0}^{\frac{\pi}{4}}\frac{\ln(1 + \tan t)}{1 + \tan^{2}t}\sec^{2}tdt = \int_{0}^{\frac{\pi}{4}}\ln(1 + \tan t)dt$$

令 $t = \frac{\pi}{4} - u$ ，得

$$I = \int_{\frac{\pi}{4}}^{0}\ln\left( 1 + \tan\left( \frac{\pi}{4} - u \right) \right)( - du) = \int_{0}^{\frac{\pi}{4}}\ln\left( 1 + \frac{1 - \tan u}{1 + \tan u} \right)dt = \int_{0}^{\frac{\pi}{4}}\ln\left( \frac{2}{1 + \tan u} \right)du = \int_{0}^{\frac{\pi}{4}}\ln 2du - I$$

移项、合并，两边除以系数，有 $I = \frac{\pi}{8}\ln 2.$

方法 2 令 $x = \frac{1 - t}{1 + t}$ ，则

得

$$\begin{aligned}
I & = \int_{0}^{1}\frac{\ln\frac{2}{1 + t}}{\frac{2(1 + t^{2})}{(1 + t)^{2}}}\left( - \frac{2}{(1 + t)^{2}} \right)dt = \int_{0}^{1}\frac{\ln 2 - \ln(1 + t)}{1 + t^{2}}dt \\
 & = \int_{0}^{1}\frac{\ln 2}{1 + t^{2}}dt - \int_{0}^{1}\frac{\ln(1 + t)}{1 + t^{2}}dt = \ln 2 \cdot \arctan t|_{0}^{1} - I. \\
 & I = \frac{1}{2}\ln 2 \cdot (\arctan 1 - \arctan 0) = \frac{\pi}{8}\ln 2.
\end{aligned}$$

方法3 利用例14评注中的公式，有

$$I = \int_{0}^{\frac{\pi}{4}}\ln(1 + \tan t)dt = \frac{1}{2}\int_{0}^{\frac{\pi}{4}}\ln\left\lbrack (1 + \tan t)\left( 1 + \tan\left( \frac{\pi}{4} - t \right) \right) \right\rbrack dt = \frac{1}{2}\int_{0}^{\frac{\pi}{4}}\ln 2dt = \frac{\pi}{8}\ln 2.$$

例 17 计算 $\int_{0}^{\frac{\pi}{4}}\ln\sin 2xdx$

分析 直接计算积分很困难. 作变量代换 $2x = t$ 被积函数为 lnsint ；另一方面$\ln\sin 2x = \ln 2 + \ln\cos x + \ln\sin x$ ，也会出现lnsinx的积分，由此可找到计算积分的方法

解 令 $2x = t$ ，则 $\int_{0}^{\frac{\pi}{4}}\ln\sin 2xdx = \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\ln\sin tdt$

又

$$\begin{matrix}
I = \int_{0}^{\frac{\pi}{4}}\ln\sin 2xdx = \int_{0}^{\frac{\pi}{4}}\ln(2\sin x\cos x)dx = \int_{0}^{\frac{\pi}{4}}(\ln 2 + \ln\sin x + \ln\cos x)dx \\
 = \frac{\pi}{4}\ln 2 + \int_{0}^{\frac{\pi}{4}}\ln\sin xdx + \int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\ln\sin xdx = \frac{\pi}{4}\ln 2 + \int_{0}^{\frac{\pi}{2}}\ln\sin xdx = \frac{\pi}{4}\ln 2 + 2I
\end{matrix}$$

所以 $I = - \frac{\pi}{4}ln2$

评注 该题也可用例14评注中的公式作计算，读者可自行验证.

例18 计算积分 $\int_{- \pi}^{\pi}x\sin^{5}x\arctan e^{x}dx$

分析 对称区间上的积分，被积函数不具奇偶性，可考虑用 $\int_{- a}^{a}f(x)dx = \int_{0}^{a}\lbrack f(x) + f( - x)\rbrack$ dx 来化简.

解 记 $f(x) = x\sin^{5}x\arctan e^{x}$ ，则
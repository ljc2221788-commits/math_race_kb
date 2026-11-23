chars=11677 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第1章 函数、极限、连续 | part=4/8
$$\begin{aligned}
 & \mid x_{n + 1} - a \mid = \mid \cos x_{n} - \cos a \mid = \left| \sin\xi_{n} \cdot (x_{n} - a) \right|(\xi_{n}\text{介于}a\text{与}x_{n}\text{之间}) \\
 & \quad \leq \sin 1 \cdot \left| x_{n} - a \right|(\text{因为}\left| \xi_{n} \right| \leq 1) \\
 & \quad \leq (\sin 1)^{2} \mid x_{n - 1} - a \mid \leq \ldots \leq (\sin 1)^{n} \mid x_{1} - a \mid \rightarrow 0(n \rightarrow \infty).
\end{aligned}$$

所以 $\lim_{n \rightarrow \infty}x_{n} = a$ , 即 $\lim_{n \rightarrow \infty}\underset{n \uparrow}{\underbrace{\cos\cos\cdots\cos x}} = a$

评注 在用夹逼原理证明由递推公式给出的数列的极限时，拉格朗日中值公式常常是有效的工具.

## 5.用导数的定义计算

导数的概念： $f'(x_{0}) = \lim_{x \rightarrow x_{0}}\frac{f(x) - f(x_{0})}{x - x_{0}} = \lim_{\Delta x \rightarrow 0}\frac{f(x_{0} + \Delta x) - f(x_{0})}{\Delta x}$

例 26 设函数f (x)在 $x = a$ 处可导， $f(a) \neq 0.$ ,试求 $\lim_{n \rightarrow \infty}\left\lbrack \frac{f\left( a + \frac{1}{n} \right)}{f(a)} \right\rbrack^{n}$

分析 这是1∞ 型，可换底化为指数函数形式，再用导数的定义求得极限

解 因为 f ( ) x 在 $x = a$ 处可导

$$= \lim_{n \rightarrow \infty}e^{n\ln\frac{f(a + \frac{1}{n})}{f(a)}}, = e^{\lim_{n \rightarrow \infty}\lbrack\ln f(a + \frac{1}{n}) - \ln f(a)\rbrack/\frac{1}{n}} = e^{\lbrack\ln f(x)\rbrack'|_{x = a}} = e^{\frac{f'(a)}{f(a)}}.$$

评注 当极限式可变形为某函数在其可微点的增量与自变量的增量的比值时，则极限可用函数的导数来计算.

例 27 若 $f(0) = 0;$ , 且 $f'(0)$ 存在, 求极限： $\lim_{x \rightarrow 0}\frac{f(1 - \cos x)}{1 - \cos x \cdot \sqrt{\cos 2x}}$

分析 这是 $\frac{0}{0}$ 型，但仅知道f′(0)存在，不能用洛必达法则. 可作变量代换，利用函数在 $x = 0$ 处的导数得到极限.

$$\lim_{x \rightarrow 0}\frac{f(1 - \cos x)}{1 - \cos x \cdot \sqrt{\cos 2x}} = \lim_{x \rightarrow 0}\frac{f(1 - \cos x)}{1 - \cos x} \cdot \frac{1 - \cos x}{1 - \cos x \cdot \sqrt{\cos 2x}}$$

因为 $f(0) = 0$ , 则

$$\lim_{x \rightarrow 0}\frac{f(1 - \cos x)}{1 - \cos x}\overset{\text{令}h = 1 - \cos x}{=}\lim_{h \rightarrow 0}\frac{f(h) - f(0)}{h} = f'(0).$$

又

$$\lim_{x \rightarrow 0}\frac{1 - \cos x}{1 - \cos x \cdot \sqrt{\cos 2x}} = \lim_{x \rightarrow 0}\frac{\sin x}{\sin x \cdot \sqrt{\cos 2x} + \cos x \cdot \sin 2x/\sqrt{\cos 2x}} = \frac{1}{3}$$

所以 $\lim_{x \rightarrow 0}\frac{f(1 - \cos x)}{1 - \cos x \cdot \sqrt{\cos 2x}} = \frac{1}{3}f'(0)$

评注 利用导数的定义易知：若f( )x 在 $x = a$ 可导，且 $f(a) = 0$ ，则对任意 $\alpha(t)a(tt_{0})$ 都有 $\lim_{t \rightarrow t_{0}}\frac{f(\alpha(t))}{\alpha(t)} = f'(a)$ ；特别，若 $a = 0,$ , 且有 $\alpha(t) \sim \beta(t)(tt_{0})$ ，则等价无穷小替换 $f(\alpha(t)) \sim f(\beta(t))$ 也是正确的.

例 28 已知 $f(0) = 0,f'(0) = 1;$ ，求 $\lim_{n \rightarrow \infty}\left\lbrack f\left( \frac{1}{n^{2}} \right) + f\left( \frac{2}{n^{2}} \right) + \cdots + f\left( \frac{n}{n^{2}} \right) \right\rbrack$

分析 可利用f′(0)的定义得到f(x)在 $x = 0$ 附近的局部表达式，再代入所求极限式作计算.

解 由于 $f'(0) = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x}$ ，则 $f(x) = f(0) + f'(0)x + o(x)$ ，从而

$$f\left( \frac{1}{n^{2}} \right) + f\left( \frac{2}{n^{2}} \right) + \ldots + f\left( \frac{n}{n^{2}} \right) = \frac{1}{n^{2}} + \frac{2}{n^{2}} + \ldots + \frac{n}{n^{2}} + n \cdot o\left( \frac{1}{n} \right) = \frac{n(n + 1)}{2n^{2}} + o(1) \rightarrow \frac{1}{2}$$

即 $\lim_{n \rightarrow \infty}\left\lbrack f(\frac{1}{n^{2}}) + f(\frac{2}{n^{2}}) + \cdots + f(\frac{n}{n^{2}}) \right\rbrack = \frac{1}{2}.$

评注 上面计算中用到了无穷小运算 $o\left( \frac{1}{n^{2}} \right) + o\left( \frac{2}{n^{2}} \right) + \cdots + o\left( \frac{n}{n^{2}} \right) = n \cdot o\left( \frac{1}{n} \right)$ ，其原因是$o\left( \frac{i}{n^{2}} \right)(i = 1,\cdots,n)$ 都是 $\frac{1}{n}$ 的高阶无穷小，从而都可记为 $o\left( \frac{1}{n} \right)$ . 所以运算是正确的.

## 6.用微分或积分中值公式计算

（1）拉格朗日中值定理

若 $f(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ，则∃ $\xi \in (a,b)$ ，使得 $f(b) - f(a) = f'(\xi)(b - a)$

（2）积分中值定理

若 $f(x) \in C\lbrack a,b\rbrack$ ，则 $\exists\xi \in (a,b)$ ，使得 $\int_{a}^{b}f(x)dx = f(\xi)(b - a)$

例 29 求 $\lim_{n\infty}n^{2}(\arctan\frac{a}{n} - \arctan\frac{a}{n + 1})(a \neq 0)$

分析 极限中的因式 $\left( \arcsin\frac{a}{n} - \arcsin\frac{a}{n + 1} \right)$ 是函数 arctan ax在区间 $\left\lbrack \frac{1}{n + 1},\frac{1}{n} \right\rbrack$ 上的增量，可考虑用拉格朗日中值定理.

解 对 $f(x) = \arctan ax\mathcal{\ Z}\left\lbrack \frac{1}{n + 1},\frac{1}{n} \right\rbrack$ 上用拉格朗日公式，有

$$\arctan\frac{a}{n} - \arctan\frac{a}{n + 1} = \frac{a}{1 + a^{2}\xi^{2}}\left( \frac{1}{n} - \frac{1}{n + 1} \right) = \frac{a}{1 + a^{2}\xi^{2}} \cdot \frac{1}{n(n + 1)}\quad\left( \frac{1}{n + 1} < \xi < \frac{1}{n} \right).$$

当 $n \rightarrow \infty$ 时， $\xi 0.$ , 所以

$$\text{原式} = \lim_{\xi \rightarrow 0}\frac{a}{1 + a^{2}\xi^{2}} \cdot \lim_{n \rightarrow \infty}\frac{n^{2}}{n(n + 1)} = a$$

评注 当极限式中含有某一函数的增量时，可考虑用微分中值定理.

例 30 ( )f x已知 在 $( - \infty, + \infty)$ 内可导，且 $\lim_{x \rightarrow \infty}f'(x) = \mathsf{e},$ , x ${im}_{\rightarrow \infty}\left( \frac{x + c}{x - c} \right)^{x} = \lim_{x \rightarrow \infty}\lbrack f(x) - f(x - 1)\rbrack$ , c 求 .

分析 右边极限式中是f( )x 在区间 $\lbrack x - 1,x\rbrack$ 上的增量，且函数可导，可考虑用拉格朗日定理.

解 由条件易知 $\downarrow c \neq 0$ ，而 $\lim_{x \rightarrow \infty}\left( \frac{x + c}{x - c} \right)^{x} = \lim_{x \rightarrow \infty}\frac{\left( 1 + \frac{c}{x} \right)^{x}}{\left( 1 - \frac{c}{x} \right)^{x}} = \mathbf{e}^{2c}$

①

又 在f x( ) $( - \infty, + \infty)$ 内可导，由拉格朗日中值定理， $\exists\xi \in (x - 1,x)$ , 使得

$$f(x) - f(x - 1) = f'(\xi)$$

取极限得

\$\$ \\lim \_ {x \\rightarrow \\infty} \[ f (x) - f (x - 1) \] = \\lim \_ {\\xi \\rightarrow \\infty} f \^ {\\prime} (\\xi) = e\\tag{②} \$\$

由①，②式得 $\mathbf{e}^{2c} = \mathbf{e},c = \frac{1}{2}.$

例 31 计算 $\lim_{n \rightarrow \infty}\int_{n}^{n + 1}x^{2}e^{- x^{2}}dx$

分析 因积分不易求出，所以用积分中值定理去掉积分符号再求极限

解 由积分中值定理得

$$\lim_{n \rightarrow \infty}\int_{n}^{n + 1}x^{2}e^{- x^{2}}dx = \lim_{n \rightarrow \infty}\xi^{2}e^{- \xi^{2}} = \lim_{\xi \rightarrow \infty}\xi^{2}e^{- \xi^{2}} = 0\quad(n \leq \xi \leq n + 1)$$

评注 若数列由定积分形式给出，而定积分又难以计算时，常用两种方法处理：一是利用积分中值定理去掉积分符号，再求极限；另一种是适当地放大与缩小被积函数，使得放大与缩小后的积分容易计算，再用夹逼原理求极限.

例 32 求 $\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx$

分析 因为在积分区间中有 $0 \leq \sin x \leq 1$ ，所以直接用积分中值定理无法确定极限值. 可将积分区间分成两个子区间 $\left\lbrack 0,\frac{\pi}{2} - \varepsilon \right\rbrack,\left\lbrack \frac{\pi}{2} - \varepsilon,\frac{\pi}{2} \right\rbrack$ ，在前一个区间里被积函数的极限是0，而后一个区间的长度又可任意小. 该题也可先算出积分再求极限

解 方法1 对 $\forall\varepsilon > 0$ ，有

$$\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = \int_{0}^{\frac{\pi}{2} - \varepsilon}\sin^{n}xdx + \int_{\frac{\pi}{2} - \varepsilon}^{\frac{\pi}{2}}\sin^{n}xdx$$

由积分中值定理 $\int_{0}^{\frac{\pi}{2} - \varepsilon}\sin^{n}xdx = \left( \frac{\pi}{2} - \varepsilon \right)\sin^{n}\xi$ ，其中 $0 < \xi \leq \frac{\pi}{2} - \varepsilon$

则

$$\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2} - \varepsilon}\sin^{n}xdx = \lim_{n \rightarrow \infty}\left( \frac{\pi}{2} - \varepsilon \right)\sin^{n}\xi = 0$$

所以 $\exists N > 0$ , 当 $n > N$ 时，有 $\left| \int_{0}^{\frac{\pi}{2} - \varepsilon}\sin^{n}xdx \right| < \varepsilon$

①

又

$$\left| \int_{\frac{\pi}{2} - \varepsilon}^{\frac{\pi}{2}}\sin^{n}xdx \right| < \int_{\frac{\pi}{2} - \varepsilon}^{\frac{\pi}{2}}1dx = \varepsilon,$$

由①，②式可得

$$\left| \int_{0}^{\frac{\pi}{2}}\sin^{n}xdx \right| < 2\varepsilon$$

由极限的定义知

$$\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = 0.$$

方法2 由瓦里斯（Wallis）公式

$$\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = \left\{ \begin{matrix}
\frac{(n - 1)!!}{n!!}, & n\text{为奇数} \\
\frac{(n - 1)!!}{n!!}\frac{\pi}{2}, & n\text{为偶数}
\end{matrix} \right.\ $$

可以证明 $\lim_{n \rightarrow \infty}\frac{(n - 1)!!}{n!!} = 0$ （见本章例46），所以 $\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = 0$

评注 注意直接利用积分中值定理的以下做法是错误的：

$$\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = \frac{\pi}{2}\lim_{n \rightarrow \infty}\sin^{n}\xi = 0,\left( 0 < \xi < \frac{\pi}{2} \right).$$

原因是这里的 $\xi$ 与n有关，记为 $\xi_{n}$ ，由 $0 < \sin\xi_{n} < 1$ ，不能得出 $\lim_{n\infty}\sin\xi_{n} = 0$ . 比如 $0 < 1 - \frac{1}{n} < 1$ ，但$\lim_{n\infty}(1 - \frac{1}{n})^{n} = e^{- 1} \neq 0$

## 7.用洛必达（L'Hospital）法则计算

洛必达法则是求函数不定式极限最常用、最基本的方法. 它主要解决 $\frac{0}{0}$ 与 $\frac{\infty}{\infty}$ 型的极限问题，即有$lim\frac{f(x)}{g(x)} = lim\frac{f'(x)}{g'(x)}$ . 其他类型的不定式则是通过初等运算转化为这两种形式来解决的，即有$0 \cdot \infty,\infty - \infty,1^{\infty},\infty^{0},0^{0}\frac{\sharp\sharp\sharp\sharp\sharp\sharp}{\sharp\sharp\sharp} \rightarrow \frac{0}{0}\overset{\infty}{\overbrace{\sharp\sharp}}\frac{\infty}{\infty}.$ . 学习中要注意各种不同形式的有效转化

例 33 求 $\lim_{x \rightarrow 0}\left( \frac{1}{x^{2}} - \cot^{2}x \right)$

分析 这是∞-∞型，通分化为 $\frac{0}{0}$ 或 $\frac{\infty}{\infty}$ 型，再用洛必达法则.

解

$$\begin{matrix}
\lim_{x \rightarrow 0}\left( \frac{1}{x^{2}} - \cot^{2}x \right) = \lim_{x \rightarrow 0}\left( \frac{1}{x^{2}} - \frac{\cos^{2}x}{\sin^{2}x} \right) = \lim_{x \rightarrow 0}\left( \frac{\sin^{2}x - x^{2}\cos^{2}x}{x^{2}\sin^{2}x} \right) \\
 = \lim_{x \rightarrow 0}\left( \frac{1 - (x^{2} + 1)\cos^{2}x}{x^{4}} \right) = \lim_{x \rightarrow 0}\left( \frac{- 2x\cos^{2}x + 2(x^{2} + 1)\cos x\sin x}{4x^{3}} \right) \\
 = \lim_{x \rightarrow 0}\frac{( - x\cos x + \sin x)\cos x}{2x^{3}} + \lim_{x \rightarrow 0}\frac{2x^{2}\cos x\sin x}{4x^{3}} \\
 = \lim_{x \rightarrow 0}\frac{- x\cos x + \sin x}{2x^{3}} + \lim_{x \rightarrow 0}\frac{2x^{2}\sin x}{4x^{3}}(\cos x \rightarrow 1) \\
 = \lim_{x \rightarrow 0}\frac{x\sin x}{6x^{2}} + \frac{1}{2} = \frac{1}{6} + \frac{1}{2} = \frac{2}{3}.
\end{matrix}$$

评注 洛必达法则是求不定式极限的一种有效方法，但未必一定简单，计算中要注意与求极限的其他方法综合使用，以减少计算量.

例 34 计算 $\lim_{x \rightarrow \infty}\left( \sin\frac{2}{x^{2}} + \cos\frac{1}{x} \right)^{\frac{1}{\sin^{2}\left( \frac{1}{x} \right)}}$

分析 这是1∞型 ，取对数转化为 $\frac{0}{0}$ 型. 为避免求导后的函数更复杂，先作倒代换会更好.

解 记 $y = \left( \sin\frac{2}{x^{2}} + \cos\frac{1}{x} \right)^{\frac{1}{\sin^{2}\left( \frac{1}{x} \right)}},\ t = \frac{1}{x}$

则 $\ln y = \frac{1}{\sin^{2}t}\ln(\sin 2t^{2} + \cos t)$ ，当 $x \rightarrow \infty|$ 时, $t \rightarrow 0$

由于

$$\lim_{x \rightarrow \infty}(\ln y) = \lim_{t \rightarrow 0}\frac{\ln(\sin 2t^{2} + \cos t)}{\sin^{2}t} = \lim_{t \rightarrow 0}\frac{\ln(\sin 2t^{2} + \cos t)}{t^{2}} = \lim_{t \rightarrow 0}\frac{4t\cos 2t^{2} - \sin t}{2t(\sin 2t^{2} + \cos t)}$$

$$\begin{aligned}
 & = \lim_{t \rightarrow 0}\frac{4t\cos 2t^{2} - \sin t}{2t}(\text{因为}\sin 2t^{2} + \cos t \rightarrow 1) \\
 & = \lim_{t \rightarrow 0}\left( 2\cos 2t^{2} - \frac{\sin t}{2t} \right) = \frac{3}{2}
\end{aligned}$$

所以， 原极限 $\underline{\underline{\mathbf{\Pi}}} = \mathbf{e}^{\frac{3}{2}}$

例 35 计算 $\lim_{n \rightarrow \infty}\left\lbrack \left( n^{3} - n^{2} + \frac{n}{2} \right)\mathbf{e}^{\frac{1}{n}} - \sqrt{1 + n^{6}} \right\rbrack.$

分析 这是 $\infty - \infty$ 型，通分化为 $\frac{0}{0}\pi\frac{\infty}{\infty}$ 型，为便于通分可先作倒代换.

解 考虑函数极限 $\lim_{x + \infty}\lbrack\left( x^{3} - x^{2} + \frac{x}{2} \right)e^{\frac{1}{x}} - \sqrt{1 + x^{6}}\rbrack.$

设 $t = \frac{1}{x},$ 当 $x \rightarrow + \infty$ , 时 $t \rightarrow 0^{+}$ , 有

$$\begin{matrix}
\lim_{x \rightarrow + \infty}\left\lbrack \left( x^{3} - x^{2} + \frac{x}{2} \right)e^{\frac{1}{x}} - \sqrt{1 + x^{6}} \right\rbrack = \lim_{t \rightarrow 0^{+}}\frac{(1 - t + \frac{1}{2}t^{2})e^{t} - \sqrt{1 + t^{6}}}{t^{3}} \\
 = \lim_{t \rightarrow 0^{+}}\frac{( - 1 + t)e^{t} + \left( 1 - t + \frac{t^{2}}{2} \right)e^{t} - \frac{6t^{5}}{2\sqrt{1 + t^{6}}}}{3t^{2}} = \lim_{t \rightarrow 0^{+}}\frac{\frac{1}{2}e^{t} - \frac{3t^{3}}{\sqrt{1 + t^{6}}}}{3} = \frac{1}{6}.
\end{matrix}$$

由Heine定理（海涅定理）知

$$\text{ 原极限 } = \frac{1}{6}.$$

评注 （1）数列极限不能直接用洛必达法则，可通过计算对应的 $EF_{1}$ 数极限来实现

（2）Heine 定理： $\lim_{x \rightarrow a}f(x) = c \Leftrightarrow \forall x_{n} \rightarrow a(n \rightarrow \infty)$ , 都有 $\lim_{n \rightarrow \infty}f(x_{n}) = c.$

（3）数列极限也有类似于洛必达法则的施笃兹（Stolz）定理（见例40评注）.

## 8.用泰勒公式计算

带皮亚诺（Peano）余项形式的泰勒（Taylor）公式 $f(x) = \sum_{k = 0}^{n}\frac{f^{(k)}(x_{0})}{k!}(x - x_{0})^{k} + o((x - x_{0})^{n})$ 给出了函数在 $x_{0}$ 点的局部表达式. 当 $f(x) \rightarrow 0(x \rightarrow x_{0})$ ，且其阶数难以判断时，用泰勒公式展开是较好的方法. 读者要熟悉以下几个常见函数的展开式：
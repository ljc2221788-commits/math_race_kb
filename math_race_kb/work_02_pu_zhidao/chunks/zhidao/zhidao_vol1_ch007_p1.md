chars=11647 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 数学分析 | part=1/6
<!-- src_book=《大学数学竞赛指导》 | volume=vol1 | chapter=# 数学分析 -->
# 数学分析

第2部分

大学数学竞赛指导

第7讲 分析基础

第8讲 微分与积分

第9讲 级数与不等式

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId85.jpg){width="6.0in" height="6.025787401574803in"}

## 分析基础

第 7 讲

例7.1 证明： $\lim_{n \rightarrow \infty}\sin n^{2}$ 不存在.

证 反设 $\lim_{n \rightarrow \infty}\sin n^{2} = \alpha$ ，那么

$$\begin{matrix}
\lim_{n \rightarrow \infty}\sin(n + 1)^{2} = \alpha, & \lim_{n \rightarrow \infty}\sin(n - 1)^{2} = \alpha, \\
\lim_{n \rightarrow \infty}\sin(n + 2)^{2} = \alpha, & \lim_{n \rightarrow \infty}\sin(n - 2)^{2} = \alpha.
\end{matrix}$$

于是

$$\begin{aligned}
 & \lim_{n \rightarrow \infty}\sin(n^{2} + 1)\cos(2n) \\
 & = \lim_{n \rightarrow \infty}\frac{1}{2}\lbrack\sin(n + 1)^{2} + \sin(n - 1)^{2}\rbrack = \alpha, \\
 & \lim_{n \rightarrow \infty}\sin(n^{2} + 4)\cos(4n) \\
 & = \lim_{n \rightarrow \infty}\frac{1}{2}\lbrack\sin(n + 2)^{2} + \sin(n - 2)^{2}\rbrack = \alpha, \\
 & \lim_{n \rightarrow \infty}\cos(n^{2} + 1)\sin(2n) \\
 & = \lim_{n \rightarrow \infty}\frac{1}{2}\lbrack\sin(n + 1)^{2} - \sin(n - 1)^{2}\rbrack = 0, \\
 & \lim_{n \rightarrow \infty}\cos(n^{2} + 4)\sin(4n) \\
 & = \lim_{n \rightarrow \infty}\frac{1}{2}\lbrack\sin(n + 2)^{2} - \sin(n - 2)^{2}\rbrack = 0.
\end{aligned}$$

由

$$\begin{aligned}
\cos(n^{2} + 4)\sin(4n) & = 2\sin(2n)\cos(2n)\lbrack\cos(n^{2} + 1)\cos 3 \\
 & - \sin(n^{2} + 1)\sin 3\rbrack,
\end{aligned}$$

两边取极限可得 $\lim_{n \rightarrow \infty}\alpha\sin(2n) = 0$ ，但是由

$$\sin 4 = \sin(2n + 2)\cos(2n - 2) - \cos(2n + 2)\sin(2n - 2),$$

大学数学竞赛指导

两边取极限知 $\lim_{n \rightarrow \infty}\sin(2n) = 0$ 不可能成立. 因而，只能是 $\alpha = 0$ ，即 $\lim_{n \rightarrow \infty}\sin n^{2} = 0.$

再由 $(n + 1)^{2} + (n - 1)^{2} - 2n^{2} = 2$ ，可知

$$\sin 2 = \alpha_{n}\sin(n + 1)^{2} + \beta_{n}\sin(n - 1)^{2} + \gamma_{n}\sin n^{2},$$

其中， $\alpha_{n},\beta_{n},\gamma_{n}$ 皆为有界量。这样一来， $\lim_{n \rightarrow \infty}\sin n^{2} = 0$ 亦不能成立。

例7.2 证明： $\inf\{|\sin n^{2}| + |\sin(n + 1)^{2}| + |\sin(n + 2)^{2}|:n \in \mathbb{N}\} > 0.$

## 证 方法1 反设

$$\inf\left\{ \mid \sin n^{2} \mid + \mid \sin(n + 1)^{2} \mid + \mid \sin(n + 2)^{2} \mid :n \in \mathbb{N} \right\} = 0,$$

那么存在着自然数列 $\{ k_{n}\}$ ，使得

$$\lim_{n \rightarrow \infty}\sin k_{n}^{2} = \lim_{n \rightarrow \infty}\sin(k_{n} + 1)^{2} = \lim_{n \rightarrow \infty}\sin(k_{n} + 2)^{2} = 0.$$

由 $(n + 1)^{2} + (n - 1)^{2} - 2n^{2} = 2$ 得

$$\sin 2 = \alpha_{n}\sin k_{n}^{2} + \beta_{n}\sin(k_{n} + 1)^{2} + \gamma_{n}\sin(k_{n} + 2)^{2},$$

其中， $\alpha_{n},\beta_{n},\gamma_{n}$ 皆为有界量。上式两边取极限后得 $\sin 2 = 0$ 。矛盾。

方法 2 注意到对任意的 $\alpha,\beta,$

$$\mid \sin\alpha \mid + \mid \sin\beta \mid \geq \mid \sin(\alpha - \beta) \mid ,$$

于是

$$\begin{matrix}
 \cdot |\sin(n + 1)^{2}| + |\sin(n - 1)^{2}| + |\sin n^{2}| \\
 \geq \frac{1}{2}\lbrack|\sin(n + 1)^{2}| + |\sin(n - 1)^{2}| + 2|\sin n^{2}|\rbrack \\
 \geq \frac{1}{2}\{|\sin\lbrack(n + 1)^{2} - n^{2}\rbrack| + |\sin\lbrack n^{2} - (n - 1)^{2}\rbrack|\} \\
 \geq \frac{1}{2}|\sin\lbrack(n + 1)^{2} + (n - 1)^{2} - 2n^{2}\rbrack| \\
 = \frac{1}{2}\sin 2.
\end{matrix}$$

注 一般地,对任何自然数 p,

$$\inf\left\{ \mid \sin n^{p} \mid + \mid \sin(n + 1)^{p} \mid + \ldots + \mid \sin(n + p)^{p} \mid :n \in \mathbb{N} \right\} > 0$$

依然成立. 证明的关键是利用恒等式

$$\sum_{i = 0}^{p}( - 1)^{i}C_{p}^{i}(n + p - i)^{p} = p!.$$

例7.3 证明： $\lim_{n \rightarrow \infty}\left\lbrack \frac{3 \cdot 7 \cdot \cdots \cdot (4n - 1)}{5 \cdot 9 \cdot \cdots \cdot (4n + 1)} \right\rbrack^{2}(4n + 3) = 3\frac{\int_{0}^{\frac{\pi}{2}}\sin^{\frac{3}{2}}xdx}{\int_{0}^{\frac{\pi}{2}}\sin^{\frac{1}{2}}xdx}.$

证 设 $I_{y} = \int_{0}^{\frac{\pi}{2}}\sin^{y}xdx(y \geq 0).$

当 $y > 2$ 时

$$I_{y} = - \int_{0}^{\frac{\pi}{2}}\sin^{y - 1}td\cos t = \int_{0}^{\frac{\pi}{2}}(y - 1)\sin^{y - 2}t\cos^{2}tdt$$

$$= (y - 1)I_{y - 2} - (y - 1)I_{y}.$$

因此 $I_{y} = \frac{y - 1}{y}I_{y - 2}$ 于是当 $x \geq 0,n \in \mathbb{N}$ 时，

$$I_{2n + x} = \frac{2n - 1 + x}{2n + x} \cdot \frac{2n - 3 + x}{2n - 2 + x} \cdot \ldots \cdot \frac{1 + x}{2 + x} \cdot I_{x},$$

$$I_{2n + x + 1} = \frac{2n + x}{2n + 1 + x} \cdot \frac{2n - 2 + x}{2n - 1 + x} \cdot \ldots \cdot \frac{2 + x}{3 + x} \cdot I_{1 + x}.$$

由 $I_{2n + 1 + x} \leq I_{2n + x} \leq I_{2n - 1 + x}$ ，知

$$1 \leq \frac{I_{2n + x}}{I_{2n + 1 + x}} \leq \frac{I_{2n - 1 + x}}{I_{2n + 1 + x}} = \frac{2n + 1 + x}{2n + x},$$

两边取极限,整理后即得

$$\lim_{n \rightarrow \infty}\left\lbrack \frac{(1 + x) \cdot (3 + x) \cdot \cdots \cdot (2n - 1 + x)}{(2 + x) \cdot (4 + x) \cdot \cdots \cdot (2n + x)} \right\rbrack^{2}(2n + 1 + x) = (1 + x)\frac{I_{1 + x}}{I_{x}}.$$

若令 $x = 0$ 即得沃利斯（Wallis）公式，若令 $x = \frac{1}{2}$ 整理后即得本题的结论.

注 此题的证明方式与沃利斯公式的经典证明方式完全一样, 只是将沃利斯公式中的离散参数改成了连续参数. 利用同一方法可以证明下面的广义斯特林(Stirling)公式

$$(1 + x)(2 + x)\ldots(n + x) = \frac{\sqrt{2\pi}}{\Gamma(1 + x)}(n + x)^{n + x + \frac{1}{2}}e^{- (n + x) + \frac{\theta(x)}{12(n + x)}},$$

其中， $n \in N,x \geq 0,\theta(x) \in (0,1)$ .

例7.4 证明： $\lim_{n \rightarrow \infty}\frac{1 + n + \frac{n^{2}}{2!} + \cdots + \frac{n^{n}}{n!}}{e^{n}} = \frac{1}{2}.$

证 由带积分余项的泰勒展开式知

$$e^{n} = 1 + n + \frac{n^{2}}{2!} + \ldots + \frac{n^{n}}{n!} + \frac{1}{n!}\int_{0}^{n}e^{x}(n - x)^{n}dx,$$

因而原命题等价于证明

$$\lim_{n \rightarrow \infty}\frac{e^{- n}}{n!}\int_{0}^{n}e^{x}(n - x)^{n}dx = \frac{1}{2}.$$

再利用斯特林公式

$$n! = \sqrt{2n\pi}\left( \frac{n}{e} \right)^{n}e^{\frac{\theta}{12n}},\quad\theta \in (0,1),$$

知原命题等价于证明

$$\lim_{n \rightarrow \infty}\sqrt{n}\int_{0}^{1}\lbrack e^{x}(1 - x)\rbrack^{n}dx = \sqrt{\frac{\pi}{2}}.$$

首先，注意到 $e^{- \frac{x^{2}}{2}} \geq (1 - x)e^{x}(x \geq 0)$ ，于是

$$\overline{\lim_{n \rightarrow \infty}}\int_{0}^{1}\sqrt{n}(1 - x)^{n}e^{nx}dx \leq \overline{\lim_{n \rightarrow \infty}}\int_{0}^{1}\sqrt{n}e^{\frac{nx^{2}}{2}}dx = \int_{0}^{+ \infty}e^{- \frac{t^{2}}{2}}dt = \sqrt{\frac{\pi}{2}}.$$

其次，对任何 $\alpha > 1$ ，考虑辅助函数

$$f(x) = (1 - x)e^{x} - e^{- \frac{\alpha x^{2}}{2}},\quad x \geq 0.$$

因为

$$f'(x) = xe^{x}(\alpha e^{- \frac{\alpha x^{2} + x}{2}} - 1),$$

而 $\lim_{x \rightarrow 0^{+}}(\alpha e^{- \frac{\alpha x^{2} + x}{2}} - 1) = \alpha - 1 > 0,$

故存在着实数 $x_{\alpha} \in (0,1)$ ，使得当 $x \in (0,x_{\alpha})$ 时，

$$\alpha e^{- \frac{\alpha x^{2} + x}{2}} - 1 > 0.$$

因而， $f(x)$ 在 $\lbrack 0,x_{\alpha}\rbrack$ 中递增，故 $(1 - x)e^{x} \geq e^{- \frac{\alpha x^{2}}{2}}(x \in \lbrack 0,x_{\alpha}\rbrack)$ .从而，

$$\lim_{n \rightarrow \infty}\int_{0}^{1}\sqrt{n}(1 - x)^{n}e^{nx}dx \geq \lim_{n \rightarrow \infty}\int_{0}^{1}\sqrt{n}e^{- \frac{nax^{2}}{2}}dx = \int_{0}^{+ \infty}e^{- \frac{ax^{2}}{2}}dx = \sqrt{\frac{\pi}{2\alpha}}.$$

再由 $\alpha$ 的任意性知

\$\$ \\varliminf\_ {n \\to \\infty} \\int\_ {0} \^ {1} \\sqrt {n} (1 - x) \^ {n} \\mathrm{e} \^ {n x} \\mathrm{d} x \\geqslant \\sqrt {\\frac {\\pi}{2}}. \$\$

综上所述，可得 $\lim_{n \rightarrow \infty}\sqrt{n}\int_{0}^{1}\lbrack e^{x}(1 - x)\rbrack^{n}dx = \sqrt{\frac{\pi}{2}}.$

注 利用这里提供的方法可以证明欧拉-高斯公式

$$\lim_{n \rightarrow \infty}\frac{n!n^{\alpha}}{\alpha(\alpha + 1)(\alpha + 2)\cdots(\alpha + n)} = \Gamma(\alpha).$$

当然,首先需将欧拉-高斯公式的左侧化为一个用积分表达的式子.此公式在证明例7.3的注记中提到的广义斯特林公式也许要用到.另外,因为

$$(1 - t)e^{t} = 1 - \frac{t^{2}}{2} + o(t^{2}),$$

所以，此题中的比较函数也可以改用 $\sqrt{1 - t^{2}}$ 。这样，

$$\lim_{n \rightarrow \infty}\int_{0}^{1}\sqrt{n}(1 - t)^{n}e^{nt}dt = \lim_{n \rightarrow \infty}\int_{0}^{1}\sqrt{n}\sqrt{(1 - t^{2})^{n}}dt = \lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\sqrt{n}\sin^{n + 1}tdt.$$

由沃利斯公式亦可得此极限值为 $\sqrt{\frac{\pi}{2}}$ . 当然, 这些结果都需要严格证明.

例7.5 设 $f(x)$ 为 $\lbrack 0,1\rbrack$ 上的正值连续函数. 证明：

$$\lim_{n \rightarrow \infty}\left( \int_{0}^{1}f^{\frac{1}{n}}(x)dx \right)^{n} = e^{\int_{0}^{1}\ln f(x)dx}.$$

证 设 $p$ 是任意的自然数. 记

$$\begin{matrix}
M_{i} = \sup\left\{ f(x):\frac{i - 1}{p} \leq x \leq \frac{i}{p} \right\},\quad m_{i} = \inf\left\{ f(x):\frac{i - 1}{p} \leq x \leq \frac{i}{p} \right\}, \\
i = 1,2,\ldots,p.
\end{matrix}$$

那么 $n\ln\left( \sum_{i = 1}^{p}\frac{1}{p}m_{i}^{\frac{1}{n}} \right) \leq n\ln\int_{0}^{1}f^{\frac{1}{n}}(x)dx \leq n\ln\left( \sum_{i = 1}^{p}\frac{1}{p}M_{i}^{\frac{1}{n}} \right)$ . 现在, 考虑两个函数

$$\varphi(x) = x - \ln(1 + x),\quad\psi(x) = \ln(1 + x) - \frac{x}{1 + x},\quad x > - 1.$$

由

$$\varphi'(x) = \frac{x}{1 + x},\quad\psi'(x) = \frac{x}{(1 + x)^{2}}$$

知 $x = 0$ 是 $\varphi(x)$ 与 $\psi(x)$ 的极小点，因此，当 $x > - 1$ 时 $\frac{x}{1 + x} \leq \ln(1 + x) \leq x.$ 于是

$$n\frac{\sum_{i = 1}^{p}\frac{1}{p}m_{i}^{\frac{1}{n}} - 1}{\sum_{i = 1}^{p}\frac{1}{p}m_{i}^{\frac{1}{n}}} \leq n\ln\int_{0}^{1}f^{\frac{1}{n}}(x)dx \leq n\left( \sum_{i = 1}^{p}\frac{1}{p}M_{i}^{\frac{1}{n}} - 1 \right).$$

分别取上下极限并利用 $\lim_{n \rightarrow \infty}n(\alpha^{\frac{1}{n}} - 1) = \ln\alpha(\alpha > 0)$ ，可得

\$\$ \\sum\_ {i = 1} \^ {p} \\frac {1}{p} \\ln m \_ {i} \\leqslant \\varliminf\_ {n \\to \\infty} n \\ln \\int\_ {0} \^ {1} f \^ {\\frac {1}{n}} (x) d x \\leqslant \\varlimsup\_ {n \\to \\infty} n \\ln \\int\_ {0} \^ {1} f \^ {\\frac {1}{n}} (x) d x \\leqslant \\sum\_ {i = 1} \^ {p} \\frac {1}{p} \\ln M \_ {i}. \$\$

再由 $f(x)$ 为 $\lbrack 0,1\rbrack$ 上的正值连续函数可知 $\ln f(x)$ 在 $\lbrack 0,1\rbrack$ 上可积，令 $p \rightarrow \infty$ 得

\$\$ \\int\_ {0} \^ {1} \\ln f (x) \\mathrm{d} x \\leqslant \\varliminf\_ {n \\to \\infty} n \\ln \\int\_ {0} \^ {1} f \^ {\\frac {1}{n}} (x) \\mathrm{d} x \\leqslant \\varlimsup\_ {n \\to \\infty} n \\ln \\int\_ {0} \^ {1} f \^ {\\frac {1}{n}} (x) \\mathrm{d} x \\leqslant \\int\_ {0} \^ {1} \\ln f (x) \\mathrm{d} x. \$\$

故

$$\lim_{n \rightarrow \infty}n\ln\int_{0}^{1}f^{\frac{1}{n}}(x)dx = \int_{0}^{1}\ln f(x)dx.$$

它完全等价于

$$\lim_{n \rightarrow \infty}\left( \int_{0}^{1}f^{\frac{1}{n}}(x)dx \right)^{n} = e^{\int_{0}^{1}\ln f(x)dx}.$$

注 由于开始时尚未确定 $\lim_{n \rightarrow \infty}n\ln\int_{0}^{1}f^{\frac{1}{n}}(x)dx$ 是否存在，因而只能考虑上下极限.

例7.6 设 $\{ a_{n}\}$ 为任意正数列，满足 $a_{m + n} \leq a_{m} + a_{n}$ ，试证明： $\lim_{n \rightarrow \infty}\frac{a_{n}}{n}$ 存在。

证 设 $l = \inf\left\{ \frac{a_{n}}{n},n \geq 1 \right\}$ , 则 $\forall\varepsilon > 0$ , 存在 $n_{0}$ 使得 $0 \leq \frac{a_{n_{0}}}{n_{0}} - l < \varepsilon$ , 于是有

$$a_{n_{0}} < n_{0}l + n_{0}\varepsilon,$$

设 $n = n_{0}k + r,0 \leq r < n_{0}$ ，则

$$a_{n} = a_{n_{0}k + r} \leq a_{n_{0}k} + a_{r} \leq ka_{n_{0}} + a_{r} < kn_{0}l + kn_{0}\varepsilon + a_{r},$$

则

$$\frac{a_{n}}{n} < l + \varepsilon + \frac{a_{r}}{n},$$

于是有 $\overline{\lim}\frac{a_{n}}{n} \leq l + \varepsilon$ ，由 $\varepsilon$ 的任意性可知 $\overline{\lim}\frac{a_{n}}{n} \leq l$

但 $\underline{\lim}\frac{a_{n}}{n} \geq l$ 显然，故有 $\lim_{n \rightarrow \infty}\frac{a_{n}}{n} = l$ .

注 利用上下极限及确界, 结合施托尔茨定理, 常是求解这类问题的一般方法.

例如，设 $\{ a_{n}\}$ 为任意数列，满足 $a_{m} + a_{n} - a \leq a_{m + n} \leq a_{m} + a_{n} + a$ ，这里 $a$ 为任意常数，则 $\lim_{n \rightarrow \infty}\frac{a_{n}}{n}$ 存在.事实上，令 $b_{n} = a_{n} + a$ ，则由上例有 $\lim_{n \rightarrow \infty}\frac{b_{n}}{n}$ 存在，从而 $\lim_{n \rightarrow \infty}\frac{a_{n}}{n}$ 存在.

例7.7 设 $f(x)$ 是周期为1的函数， $f(x)$ 在直线上可导，且 $\left| f'(x) \right| < 1$

$$\varphi(x) = x + f(x),\quad\varphi_{n}(x) = \varphi(\varphi_{n - 1}(x))$$

则 $\lim_{n \rightarrow \infty}\frac{\varphi_{0}(x) + \varphi_{1}(x) + \cdots + \varphi_{n}(x)}{n^{2}}$ 存在，并与 x 的取值无关.

证 由施托尔茨定理, 只需证明 $\lim_{n \rightarrow \infty}\frac{\varphi_{n}(x)}{n}$ 存在并与 $x$ 的取值无关即可, 容易验证

$$\varphi_{n}(x + k) = k + \varphi_{n}(x),$$

k 是整数, 且 $\varphi_{n}(x)$ 是单调上升的函数.

又

$$\begin{aligned}
\varphi_{m + n}(0) & = \varphi_{m}(\varphi_{n}(0)) = \varphi_{m}(\lbrack\varphi_{n}(0)\rbrack + \{\varphi_{n}(0)\}) \\
 & = \lbrack\varphi_{n}(0)\rbrack + \varphi_{m}(\{\varphi_{n}(0)\}) \leq \varphi_{n}(0) + \varphi_{m}(0) + 1,
\end{aligned}$$

由上例可知 $\lim_{n \rightarrow \infty}\frac{\varphi_{n}(0)}{n}$ 存在，但对任意的 $x$ ，有 $\lbrack x\rbrack + \varphi_{n}(0) \leq \varphi_{n}(x) \leq \lbrack x\rbrack +$ $\varphi_{n}(0) + 1$ ，于是有
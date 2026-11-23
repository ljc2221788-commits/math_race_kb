chars=11426 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 定积分与重积分 | part=1/4
<!-- src_book=《大学数学竞赛指导》 | volume=vol1 | chapter=# 定积分与重积分 -->
# 定积分与重积分

第2讲

例2.1 计算反常积分 $\int_{0}^{+ \infty}\frac{e^{- x^{2}}}{\left( x^{2} + \frac{1}{2} \right)^{2}}dx.$

解 $\int\frac{e^{- x^{2}}}{(x^{2} + 1/2)^{2}}dx = \int\frac{e^{- x^{2}}}{2x}d\left( \frac{- 1}{x^{2} + 1/2} \right)$ $= \frac{e^{- x^{2}}}{2x} \cdot \frac{- 1}{x^{2} + 1/2} - \int\frac{e^{- x^{2}}}{x^{2}}dx$ $= \frac{e^{- x^{2}}}{2x(x^{2} + 1/2)} + \frac{e^{- x^{2}}}{x} + 2\int e^{- x^{2}}dx$ $= \frac{xe^{- x^{2}}}{x^{2} + 1/2} + 2\int e^{- x^{2}}dx.$

因此 $\int_{0}^{+ \infty}\frac{e^{- x^{2}}}{(x^{2} + 1/2)^{2}}dx = 2\int_{0}^{+ \infty}e^{- x^{2}}dx = \sqrt{\pi}.$

例2.2 计算定积分 $I = \int_{0}^{1}\frac{\ln(1 + x)}{1 + x^{2}}dx.$

解 令 $x = \tan\theta$ ，则

$$\begin{aligned}
I & = \int_{0}^{\frac{\pi}{4}}\ln(1 + \tan\theta)d\theta = \int_{0}^{\frac{\pi}{4}}\ln(\cos\theta + \sin\theta)d\theta - \int_{0}^{\frac{\pi}{4}}\ln\cos\theta d\theta \\
 & = I_{1} - I_{2},
\end{aligned}$$

其中 $I_{1} = \int_{0}^{\frac{\pi}{4}}\ln\sqrt{2}\cos\left( \frac{\pi}{4} - \theta \right)d\theta = \frac{\pi}{8}\ln 2 + \int_{0}^{\frac{\pi}{4}}\ln\cos\left( \frac{\pi}{4} - \theta \right)d\theta.$

令 $\frac{\pi}{4} - \theta = \varphi$ ，有

$$I_{1} = \frac{\pi}{8}\ln 2 + I_{2},$$

所以 $I = \frac{\pi}{8}\ln 2.$

例2.3 计算 $\int_{0}^{\frac{\pi}{2}}\frac{f(x)}{\sqrt{x}}dx$ ，其中 $f(x) = \int_{\sqrt{\frac{\pi}{2}}}^{\sqrt{x}}\frac{du}{1 + \tan u^{2}}.$

解 方法1 利用分部积分法计算.

$$\begin{aligned}
I & = \int_{0}^{\frac{\pi}{2}}\frac{f(x)}{\sqrt{x}}dx = 2\int_{0}^{\frac{\pi}{2}}f(x)d\sqrt{x} = 2\left\lbrack \sqrt{x}f(x)|_{0}^{\frac{\pi}{2}} - \int_{0}^{\frac{\pi}{2}}\sqrt{x}f'(x)dx \right\rbrack \\
 & = - 2\int_{0}^{\frac{\pi}{2}}\sqrt{x}f'(x)dx,
\end{aligned}$$

而 $f'(x) = \frac{1}{1 + \tan x}\frac{1}{2\sqrt{x}},2\sqrt{x}f'(x) = \frac{1}{1 + \tan x}$ , 因此

$$I = - \int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + \tan x} = - \frac{\pi}{4}.$$

方法 2 利用二次积分交换次序计算.

$$\begin{aligned}
I & = \int_{0}^{\frac{\pi}{2}}\frac{f(x)}{\sqrt{x}}dx = \int_{0}^{\frac{\pi}{2}}\frac{dx}{\sqrt{x}}\int_{\sqrt{\frac{\pi}{2}}}^{\sqrt{x}}\frac{du}{1 + \tan u^{2}} \\
 & = - \int_{0}^{\frac{\pi}{2}}\frac{dx}{\sqrt{x}}\int_{\sqrt{x}}^{\sqrt{\frac{\pi}{2}}}\frac{du}{1 + \tan u^{2}} = - \int_{0}^{\sqrt{\frac{\pi}{2}}}\frac{du}{1 + \tan u^{2}}\int_{0}^{u^{2}}\frac{dx}{\sqrt{x}} \\
 & = - \int_{0}^{\sqrt{\frac{\pi}{2}}}\frac{2udu}{1 + \tan u^{2}} = - \int_{0}^{\frac{\pi}{2}}\frac{dt}{1 + \tan t} = - \frac{\pi}{4}.
\end{aligned}$$

注 (1) 关于 $J = \int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + \tan x}$ 的计算.

方法1 记 $I_{1} = \int_{0}^{\frac{\pi}{2}}\frac{\sin x}{\sin x + \cos x}dx,I_{2} = \int_{0}^{\frac{\pi}{2}}\frac{\cos x}{\sin x + \cos x}dx$ ，则

$$I_{1} + I_{2} = \int_{0}^{\frac{\pi}{2}}dx = \frac{\pi}{2},$$

$$I_{1} - I_{2} = \int_{0}^{\frac{\pi}{2}}\frac{\sin x - \cos x}{\sin x + \cos x}dx = - \ln(\sin x + \cos x)|_{0}^{\frac{\pi}{2}} = 0,$$

故 $I_{1} = I_{2} = \frac{\pi}{4}$ 所以， $J = \int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + \tan x} = \frac{\pi}{4}.$

方法2 令 $u = \frac{\pi}{2} - x$ ，得 $J = \int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + \tan x} = \int_{\frac{\pi}{2}}^{0}\frac{- du}{1 + \cot u} = \int_{0}^{\frac{\pi}{2}}\frac{\tan x}{1 + \tan x}dx,$ 则 $J = \frac{1}{2}\int_{0}^{\frac{\pi}{2}}dx = \frac{\pi}{4}$ .

(2) 试计算积分 $\int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + (\tan x)^{\sqrt{2}}}$ .

(3) 设 $f(x) = \int_{x}^{\sqrt{x}}\frac{\sin t}{t}dt$ ，试计算 $I = \int_{0}^{1}f(x)dx$ .

例2.4 设 $A = \int_{0}^{\pi}\frac{\cos x}{(x + 2)^{2}}dx$ ，将积分 $\int_{0}^{\frac{\pi}{2}}\frac{\sin x\cos x}{x + 1}dx$ 表示成 $A$ 的表达式.

\$\$ \\begin{array}{r l} I & = \\frac {1}{2} \\int\_ {0} \^ {\\frac {\\pi}{2}} \\frac {\\sin 2 x}{2 x + 2} \\mathrm{d} (2 x) \\xlongequal {u = 2 x} \\frac {1}{2} \\int\_ {0} \^ {\\pi} \\frac {\\sin u}{u + 2} \\mathrm{d} u = - \\frac {1}{2} \\int\_ {0} \^ {\\pi} \\frac {\\mathrm{d} \\cos u}{u + 2} \\\\ & = - \\frac {1}{2} \\left. \\frac {\\cos u}{u + 2} \\right\| \_ {0} \^ {\\pi} - \\frac {1}{2} \\int\_ {0} \^ {\\pi} \\frac {\\cos u}{(u + 2) \^ {2}} \\mathrm{d} u = - \\frac {1}{2} \\left(\\frac {- 1}{\\pi + 2} - \\frac {1}{2}\\right) - \\frac {1}{2} A \\\\ & = \\frac {\\pi + 4}{4 (\\pi + 2)} - \\frac {1}{2} A. \\end{array} \$\$

例2.5 求定积分 $\int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\frac{1 + \sin x}{1 + \cos x}e^{x}dx.$

解 $I = \int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\frac{1 + 2\sin\frac{x}{2}\cos\frac{x}{2}}{2\cos^{2}\frac{x}{2}}e^{x}dx = \frac{1}{2}\int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\sec^{2}\frac{x}{2}e^{x}dx + \int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\tan\frac{x}{2}e^{x}dx$ $= e^{x}\tan\frac{x}{2}|_{\frac{\pi}{4}}^{\frac{\pi}{2}} = e^{\frac{\pi}{2}} - e^{\frac{\pi}{4}}\tan\frac{\pi}{8}.$

例2.6 设 $m,n$ 为自然数，证明：

$$\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}\frac{1}{k + m + 1} = \sum_{k = 0}^{m}( - 1)^{k}C_{m}^{k}\frac{1}{k + n + 1}.$$

证 左端 $= \sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}\int_{0}^{1}t^{k + m}dt = \int_{0}^{1}{\sum_{k = 0}^{n}(} - 1)^{k}C_{n}^{k}t^{k + m}dt = \int_{0}^{1}t^{m}(1 - t)^{n}dt,$ 同理，右端 $= \int_{0}^{1}t^{n}(1 - t)^{m}dt$ ，因此，等式成立.

例2.7 设 $f(x),g(x)$ 都是 $\lbrack 0,a\rbrack$ 上的连续函数，且对任意 $x \in \lbrack 0,a\rbrack$ ，恒有

$$f(x) = f(a - x),\quad g(x) + g(a - x) = k,$$

其中 $k$ 为常数，证明： $\int_{0}^{a}f(x)g(x)dx = \frac{k}{2}\int_{0}^{a}f(x)dx.$

证 $\int_{0}^{a}f(x)g(x)dx\overset{x = a - u}{=}\int_{0}^{a}f(a - u)g(a - u)du = k\int_{0}^{a}f(x)dx -$ $\int_{0}^{a}f(x)g(x)dx.$ 整理即得结论.

例2.8 求定积分 $I_{2n} = \int_{0}^{\frac{\pi}{4}}\tan^{2n}xdx.$

解

$$\begin{aligned}
I_{2n} & = \int_{0}^{\frac{\pi}{4}}\frac{\sin^{2n}x}{\cos^{2n}x}dx = \frac{1}{2n - 1}\int_{0}^{\frac{\pi}{4}}\sin^{2n - 1}xd\frac{1}{\cos^{2n - 1}x} \\
 & = \frac{1}{2n - 1} - \frac{1}{2n - 1}\int_{0}^{\frac{\pi}{4}}\frac{(2n - 1)\sin^{2n - 2}x\cos x}{\cos^{2n - 1}x}dx = \frac{1}{2n - 1} - I_{2(n - 1)},
\end{aligned}$$

所以

$$I_{2n} = \frac{1}{2n - 1} - \frac{1}{2n - 3} + \frac{1}{2n - 5} - \ldots + ( - 1)^{n + 1} + ( - 1)^{n}\frac{\pi}{4}.$$

例2.9 求定积分 $I_{n} = \int_{0}^{1}x^{m}(\ln x)^{n}dx$ （其中 $m,n$ 为正整数）.

解

$$\begin{aligned}
I_{n} & = \frac{1}{m + 1}\int_{0}^{1}(\ln x)^{n}dx^{m + 1} = - \frac{n}{m + 1}\int_{0}^{1}\frac{x^{m + 1}(\ln x)^{n - 1}}{x}dx \\
 & = - \frac{n}{m + 1}\int_{0}^{1}x^{m}(\ln x)^{n - 1}dx = - \frac{n}{m + 1}I_{n - 1},
\end{aligned}$$

所以

$$I_{n} = ( - 1)\frac{n}{m + 1}I_{n - 1} = \ldots = \frac{( - 1)^{n}n!}{(m + 1)^{n}}\int_{0}^{1}x^{m}dx = \frac{( - 1)^{n}n!}{(m + 1)^{n + 1}}.$$

例2.10 设 $n$ 是正整数，试证：

$$\int_{0}^{\frac{\pi}{2}}\frac{\sin(2n + 1)\theta}{\sin\theta}d\theta = \frac{\pi}{2};$$

$$\int_{0}^{\frac{\pi}{2}}\frac{\sin 2n\theta}{\sin\theta}d\theta = 2\left\lbrack 1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \ldots + \frac{( - 1)^{n - 1}}{2n - 1} \right\rbrack.$$

证 由恒等式 $\sin n\theta - \sin(n - 2)\theta = 2\sin\theta\cos(n - 1)\theta$ ，得

$$\sin n\theta = 2\sin\theta\cos(n - 1)\theta + \sin(n - 2)\theta,$$

故有

$$\begin{aligned}
I_{n} & = \int_{0}^{\frac{\pi}{2}}\frac{\sin 2n\theta}{\sin\theta}d\theta = 2\int_{0}^{\frac{\pi}{2}}\cos(2n - 1)\theta d\theta + \int_{0}^{\frac{\pi}{2}}\frac{\sin(2n - 2)\theta}{\sin\theta}d\theta \\
 & = 2\frac{( - 1)^{n - 1}}{2n - 1} + \int_{0}^{\frac{\pi}{2}}\frac{\sin(2n - 2)\theta}{\sin\theta}d\theta = 2\frac{( - 1)^{n - 1}}{2n - 1} + I_{n - 1}, \\
I_{n} & = \int_{0}^{\frac{\pi}{2}}\frac{\sin(2n + 1)\theta}{\sin\theta}d\theta \\
 & = 2\int_{0}^{\frac{\pi}{2}}\cos 2n\theta d\theta + \int_{0}^{\frac{\pi}{2}}\frac{\sin(2n - 1)\theta}{\sin\theta}d\theta = I_{n - 1} = \ldots = I_{0} = \frac{\pi}{2}.
\end{aligned}$$

例2.11 设 $n$ 为自然数，证明： $\left( \frac{1}{n} \right)^{n} + \left( \frac{2}{n} \right)^{n} + \ldots + \left( \frac{n - 1}{n} \right)^{n} >$

$$\frac{n - 1}{2(n + 1)}.$$

证 由曲边梯形的面积和直边梯形的面积比较得

$$\int_{\frac{i - 1}{n}}^{\frac{i}{n}}x^{n}dx < \frac{1}{2}\frac{1}{n}\left\lbrack \left( \frac{i}{n} \right)^{n} + \left( \frac{i - 1}{n} \right)^{n} \right\rbrack,\quad i = 1,2,\ldots,n,$$

相加得

$$\int_{0}^{1}x^{n}dx < \frac{1}{2n}\sum_{i = 1}^{n}\left\lbrack \left( \frac{i - 1}{n} \right)^{n} + \left( \frac{i}{n} \right)^{n} \right\rbrack = \frac{1}{n}\sum_{i = 1}^{n - 1}\left( \frac{i}{n} \right)^{n} + \frac{1}{2n},$$

于是

$$\sum_{i = 1}^{n - 1}\left( \frac{i}{n} \right)^{n} > n\left( \frac{1}{n + 1} - \frac{1}{2n} \right) = \frac{n - 1}{2(n + 1)}.$$

例 2.12 计算极限 $\lim_{n \rightarrow \infty}\frac{1}{n^{3}}\left\lbrack \sqrt{n^{2} - 1} + 2\sqrt{n^{2} - 2^{2}} + \cdots + (n - 1) \cdot \sqrt{n^{2} - (n - 1)^{2}} \right\rbrack$ .

解

$$\begin{aligned}
A_{n} & = \frac{1}{n^{3}}\left\lbrack \sqrt{n^{2} - 1} + 2\sqrt{n^{2} - 2^{2}} + \ldots + (n - 1)\sqrt{n^{2} - (n - 1)^{2}} \right\rbrack \\
 & = \frac{1}{n}\left\lbrack \frac{1}{n}\sqrt{1 - \left( \frac{1}{n} \right)^{2}} + \frac{2}{n}\sqrt{1 - \left( \frac{2}{n} \right)^{2}} + \ldots + \frac{n - 1}{n}\sqrt{1 - \left( \frac{n - 1}{n} \right)^{2}} \right.\  \\
 & \left. \  + \frac{n}{n}\sqrt{1 - \left( \frac{n}{n} \right)^{2}} \right\rbrack,
\end{aligned}$$

所以 $\lim_{n \rightarrow \infty}A_{n} = \int_{0}^{1}x\sqrt{1 - x^{2}}dx = - \frac{1}{3}(1 - x^{2})^{\frac{3}{2}}|_{0}^{1} = \frac{1}{3}.$

例2.13 求 $\lim_{n \rightarrow \infty}\frac{1}{n^{4}}\prod_{i = 1}^{2n}(n^{2} + i^{2})^{\frac{1}{n}}.$

解 令 $I_{n} = \frac{1}{n^{4}}\prod_{i = 1}^{2n}(n^{2} + i^{2})^{\frac{1}{n}}$ ，则

$$\begin{aligned}
 & \ln I_{n} = \frac{1}{n}\sum_{i = 1}^{2n}\ln(n^{2} + i^{2}) - \ln n^{4} = \frac{1}{n}\sum_{i = 1}^{2n}\left\lbrack \ln\left( 1 + \left( \frac{i}{n} \right)^{2} \right) + 2\ln n \right\rbrack - \ln n^{4} \\
 & \quad\quad = \frac{1}{n}\sum_{i = 1}^{2n}\ln\left( 1 + \left( \frac{i}{n} \right)^{2} \right),
\end{aligned}$$

于是

$$\begin{aligned}
 & \lim_{n \rightarrow \infty}\ln I_{n} = \int_{0}^{2}\ln(1 + x^{2})dx\quad(\text{将}\lbrack 0,2\rbrack\text{进行}2n\text{等分}) \\
 & \quad\quad = xln(1 + x^{2})|_{0}^{2} - \int_{0}^{2}\frac{2x^{2}}{1 + x^{2}}dx = 2ln5 - 2\int_{0}^{2}\left( 1 - \frac{1}{1 + x^{2}} \right)dx
\end{aligned}$$

$$= 2\ln 5 - 4 + 2\arctan 2,$$

所以 $\lim_{n \rightarrow \infty}I_{n} = 25\exp(2\arctan 2 - 4).$

例2.14 求 $\lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}\left( \left\lbrack \frac{2n}{k} \right\rbrack - 2\left\lbrack \frac{n}{k} \right\rbrack \right).$

解 令 $I = \int_{0}^{1}\left( \left\lbrack \frac{2}{x} \right\rbrack - 2\left\lbrack \frac{1}{x} \right\rbrack \right)dx.$

当 $n \leq \frac{1}{x} < n + 1$ 即 $\frac{1}{n + 1} < x \leq \frac{1}{n}$ 时， $\left\lbrack \frac{1}{x} \right\rbrack = n$ ；同样，当 $\frac{2}{n + 1} < x \leq \frac{2}{n + 1}$ 时， $\left\lbrack \frac{2}{x} \right\rbrack = n.$ 由于

$$\left( \frac{1}{n + 1},\frac{1}{n} \right\rbrack = \left( \frac{2}{2n + 2},\frac{2}{2n} \right\rbrack = \left( \frac{2}{2n + 2},\frac{2}{2n + 1} \right\rbrack \cup \left( \frac{2}{2n + 1},\frac{2}{2n} \right),$$

当 $\frac{2}{2n + 1} < x \leq \frac{2}{2n}$ 时， $\left\lbrack \frac{2}{x} \right\rbrack = 2n,\left\lbrack \frac{1}{x} \right\rbrack = n$ ，此时

$$\left\lbrack \frac{2}{x} \right\rbrack - 2\left\lbrack \frac{1}{x} \right\rbrack = 2n - 2n = 0.$$

当 $\frac{2}{2n + 2} < x \leq \frac{2}{2n + 1}$ 时， $\left\lbrack \frac{2}{x} \right\rbrack = 2n + 1,\left\lbrack \frac{1}{x} \right\rbrack = n.$ 此时

$$\left\lbrack \frac{2}{x} \right\rbrack - 2\left\lbrack \frac{1}{x} \right\rbrack = (2n + 1) - 2n = 1.$$

因此，

$$\begin{aligned}
I & = \sum_{n = 1}^{\infty}\left( \frac{2}{2n + 1} - \frac{2}{2n + 2} \right) = 2\left( \frac{1}{3} - \frac{1}{4} + \frac{1}{5} - \frac{1}{6} + \ldots \right) \\
 & = 2\left( \ln 2 - 1 + \frac{1}{2} \right) = \ln 4 - 1.
\end{aligned}$$

例2.15 求 $\sum_{n = 1}^{10^{9}}n^{- \frac{2}{3}}$ 的整数部分.
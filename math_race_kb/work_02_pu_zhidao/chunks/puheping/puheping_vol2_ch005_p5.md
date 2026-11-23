chars=11638 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=5/14
$$G(g) = G(0) + 2\int_{0}^{g}f'(x)H(x)dx \geq G(0) = 4$$

由于 $|f(g)| \leq 1$ ，这就推出 $f'(g) \geq \sqrt{3}$ ，则 $f'(x)$ 的连续性告诉我们，存在一个 $a > 0$ 使得对于 $0 \leq x < g + a,f'(x) \geq 1$ 。这与 $g$ 的定义相矛盾，因此 $S$ 是空集。现在对于所有 $x$ 有 $f'(x) \geq 1$ ，取 $x_{0} \in (1.5,2)$ ，由拉格朗日中值定理，有

$$f\left( x_{0} \right) = f( - 1.5) + f'(\xi)\left( x_{0} + 1.5 \right) \geq 2$$

这与 $|f(x)| \leq 1$ 相矛盾. 这个矛盾意味着 $H(x)$ 一定会改变符号，于是 $\exists\xi \in ( - 2,2)$ 使 $H(\xi) = 0$ .

11. 证明 （1）已知 $f(a + 1) = 0$ ，若在 $(a + 1, + \infty) \subset (a, + \infty)$ 内， $f(x) \equiv 0$ ，则 $f''(x) \equiv 0$ 每个 $x$ 点都可以取作 $\xi$ ，使 $f''(\xi) \equiv 0$ ，因此结论成立.

（2）若在 $(a + 1, + \infty) \subset (a, + \infty)$ 内， $f(x) \neq 0$ ，则至少存在 $x_{1} \in (a + 1, + \infty)$ ，使 $f(x_{1}) \neq 0$

不妨设 $f(x_{1}) > 0$ ，由于 $f(a + 1) = 0$ ， $\lim_{x \rightarrow + \infty}f(x) = 0$ ，又曲线 $y = f(x)$ 连续（如附图2.4所示），则曲线上在点 $(x_{1},f(x_{1}))$ 左右曲线皆有下降接近零处。

在 $x_{1}$ 的左侧，存在 $x_{2}$ ，当满足 $a + 1 < x_{2} < x_{1}$ 时，有 $f(x_{2}) < f(x_{1})$ 。在 $x_{1}$ 的右侧，存在 $x_{3}$ ，当满足 $x_{1} < x_{3} < + \infty$ 时，也有 $f(x_{3}) < f(x_{1})$ 。于是由拉格朗日微分中值定理得：存在 $\xi_{1} \in (x_{2},x_{1})$ ， $\xi_{2} \in (x_{1},x_{3})$ ，使

$$f'\left( \xi_{1} \right) = \frac{f\left( x_{1} \right) - f\left( x_{2} \right)}{x_{1} - x_{2}} > 0,\quad f'\left( \xi_{2} \right) = \frac{f\left( x_{3} \right) - f\left( x_{1} \right)}{x_{3} - x_{1}} < 0$$

由于 $f(x)$ 二阶可导，所以 $f'(x)$ 在 $\lbrack\xi_{1},\xi_{2}\rbrack$ 连续，故存在 $\xi_{3} \in \lbrack\xi_{1},\xi_{2}\rbrack$ ，使 $f'(\xi_{3}) = 0$ .

补充定义 $f(a) = 0$ ，又知 $f(a + 1) = 0$ ，所以 $f(x)$ 在 $\lbrack a,a + 1\rbrack$ 上满足罗尔定理条件.

于是存在 $\xi_{4} \in (a,a + 1)$ ，使 $f'(\xi_{4}) = 0$ 。因此，导函数 $f'(x)$ 在区间 $\lbrack\xi_{3},\xi_{4}\rbrack$ 上仍满足罗尔定理条件。故存在 $\xi \in \lbrack\xi_{4},\xi_{3}\rbrack \subset (a, + \infty)$ ，使 $\lbrack f'(x)\rbrack'|_{x = \xi} = 0$ ，即有 $f''(\xi) = 0$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId163.jpg){width="6.0in" height="2.8152865266841647in"}

附图 2.4

12. 证明 $f(x) = x^{s + 1}$ 显然 $f(x)$ 在任意闭区间上满足拉格朗日定理的条件. 对 $f(x)$ 分别在区间 $\lbrack k - 1,k\rbrack$ , $\lbrack k,k + 1\rbrack$ 上应用拉格朗日定理, 有

$$k^{s + 1} - (k - 1)^{s + 1} = (s + 1)\xi_{1}^{s} < (s + 1)k^{s},(\xi_{1} \in (k - 1,k))$$

$$(k - 1)^{s + 1} - k^{s + 1} = (s + 1)\xi_{2}^{s} < (s + 1)k^{s},(\xi_{2} \in (k,k + 1))$$

可得到

$$\frac{k^{s + 1} - (k - 1)^{s + 1}}{s + 1} < k^{s} < \frac{(k + 1)^{s + 1} - k^{s + 1}}{s + 1}\quad(k = 1,2,\ldots)$$

对 $k$ 从1到 $n$ 求和得

$$\frac{n^{s + 1}}{s + 1} < 1^{s} + 2^{s} + \ldots + n^{s} < \frac{(n + 1)^{s + 1} - 1}{s + 1} < \frac{(n + 1)^{s + 1}}{s + 1}$$

13. 解 过点 $(x,f(x))$ 的曲线 $y = f(x)$ 的切线方程为 $Y - f(x) = f'(x)(X - x)$ ，由于 $f'(0) = 0,f''(0) > 0$ ，所以当 $x \neq 0$ 时， $f(x) \neq 0$ 。因此，切线在 $x$ 轴上的截距为 $u = x - \frac{f(x)}{f'(x)}$ ，且

$$\lim_{x \rightarrow 0}u = \lim_{x \rightarrow 0}\left( x - \frac{f(x)}{f'(x)} \right) = - \lim_{x \rightarrow 0}\frac{\frac{f(x) - f(0)}{x}}{\frac{f'(x) - f'(0)}{x}} = \frac{f'(0)}{f^{''}(0)} = 0$$

由 $f(x)$ 在 $x = 0$ 处的二阶泰勒公式

$$f(x) = f(0) + f'(0)x + \frac{f^{''}(0)}{2}x^{2} + o\left( x^{2} \right) = \frac{f^{''}(0)}{2}x^{2} + o\left( x^{2} \right)$$

得

$$\begin{matrix}
\lim_{x \rightarrow 0}\frac{u}{x} = 1 - \lim_{x \rightarrow 0}\frac{f(x)}{xf'(x)} = 1 - \lim_{x \rightarrow 0}\frac{\frac{f^{''}(0)}{2}x^{2} + o(x^{2})}{xf'(x)} \\
 = 1 - \frac{1}{2}\lim_{x \rightarrow 0}\frac{f^{''}(0) + o(1)}{\underline{f'(x) - f'(0)}} = 1 - \frac{1}{2} \cdot \frac{f^{''}(0)}{f^{''}(0)} = \frac{1}{2}
\end{matrix}$$

所以

$$\lim_{x \rightarrow 0}\frac{xf(u)}{uf(x)} = \lim_{x \rightarrow 0}\frac{x\left( \frac{f^{''}(0)}{2}u^{2} + o\left( u^{2} \right) \right)}{u\left( \frac{f^{''}(0)}{2}x^{2} + o\left( x^{2} \right) \right)} = \lim_{x \rightarrow 0}\frac{\frac{f^{''}(0)}{2}u + o(u)}{\frac{f^{''}(0)}{2}x + o(x)} = \frac{1}{2}$$

14. 解 方法1 将 $f(x)$ 在 $x = 0$ 点作 $n$ 阶泰勒展开，得

$$f(x) = f(0) + f'(0)x + \ldots + \frac{f^{(n)}(0)}{n!}x^{n} + \frac{f^{(n + 1)}(\theta'x)}{(n + 1)!}x^{n + 1},0 < \theta' < 1$$

由题设

$$f(x) = f(0) + f'(0)x + \ldots + \frac{f^{(n - 1)}(0)}{(n - 1)!}x^{n} + \frac{f^{(n)}(\theta x)}{n!}x^{n},0 < \theta < 1$$

将两式相减得:

$$\frac{f^{(n)}(\theta x)}{n!}x^{n} = \frac{f^{(n)}(0)}{n!}x^{n} + \frac{f^{(n + 1)}(\theta'x)}{(n + 1)!}x^{n + 1}$$

又因为

$$f^{(n)}(\theta x) = f^{(n)}(0) + f^{(n + 1)}(\theta_{1}\theta x) \cdot \theta x,0 < \theta_{1} < 1$$

代入（\*）式得

$$\frac{f^{(n)}(0) + f^{(n + 1)}\left( \theta_{1}\theta x \right)\theta x}{n!} = \frac{f^{(n)}(0)}{n!} + \frac{f^{(n + 1)}\left( \theta'x \right)}{(n + 1)!}x$$

即有 $f^{(n + 1)}(\theta_{1}\theta x) \cdot \theta = \frac{1}{n + 1}f^{(n + 1)}(\theta'x)$ 。对等式两边取极限得

$$\lim_{x \rightarrow 0}f^{(n + 1)}\left( \theta_{1}\theta x \right) \cdot \theta = \frac{1}{n + 1}\lim_{x \rightarrow 0}f^{(n + 1)}\left( \theta'x \right) \Rightarrow f^{(n + 1)}(0) \cdot \lim_{x \rightarrow 0}\theta = \frac{1}{n + 1}f^{(n + 1)}(0)$$

因为 $f^{(n + 1)}(0) \neq 0$ ，所以 $\lim_{x \rightarrow 0}\theta = \frac{1}{n + 1}.$

方法2 由 $f(x) = f(0) + f'(0)x + \ldots + \frac{f^{(n - 1)}(0)}{(n - 1)!}x^{n - 1} + \frac{f^{(n)}(\theta x)}{n!}x^{n}$ ，得

$$f^{(n + 1)}(0) = \lim_{x \rightarrow 0}\frac{f^{(n)}(\theta x) - f^{(n)}(0)}{\theta x} = \lim_{x \rightarrow 0}\frac{n!\left\lbrack f(x) - f(0) - f'(0)x - \cdots - \frac{f^{(n - 1)}(0)}{(n - 1)!}x^{n - 1} \right\rbrack - f^{(n)}(0)x^{n}}{\theta x^{n + 1}}$$

连续用 n 次洛必达法则，得

$$f^{(n + 1)}(0) = \lim_{x \rightarrow 0}\frac{f^{(n)}(x) - f^{(n)}(0)}{\theta(n + 1)x} = \lim_{x \rightarrow 0}\frac{f^{(n + 1)}(0)}{\theta(n + 1)}$$

因为 $f^{(n + 1)}(0) \neq 0$ ，所以 $\lim_{x \rightarrow 0}\theta = \frac{1}{n + 1}.$

15. 证明 （用反证法）设 $\sin 1$ 是有理数，则 $\sin 1 = \frac{p}{q}$ ， $p,q$ 是互素的正整数。在 $\sin x$ 的 $2n(2n - 1 > q)$ 阶麦克劳林展开式中取 $x = 1$ ，有

$$\frac{p}{q} = 1 - \frac{1}{3!} + \frac{1}{5!} - \frac{1}{7!} + \ldots + \frac{( - 1)^{n - 1}}{(2n - 1)!} + \frac{( - 1)^{n}}{(2n + 1)!}\cos\xi$$

由 $(2n - 1)!\frac{p}{q} = (2n - 1)!\left\lbrack 1 - \frac{1}{3!} + \frac{1}{5!} - \frac{1}{7!} + \cdots + \frac{( - 1)^{n - 1}}{(2n - 1)!} \right\rbrack + \frac{( - 1)^{n}}{2n(2n + 1)}\cos\xi$ ，知 $\frac{( - 1)^{n}}{2n(2n + 1)}\cos\xi$ 是整数（两个整数之差仍是整数）。然而 $|\cos\xi| \leq 1,2n > 1$ ，故 $\frac{( - 1)^{n}\cos\xi}{2n(2n + 1)}$ 不可能是整数，矛盾。

16. 证明 （右半部分）先将原来的不等式 $\frac{1}{e} - \left( 1 - \frac{1}{n} \right)^{n} < \frac{1}{ne}$ 转化为等价的不等式

$$\frac{1}{n}\left( \ln\left( 1 - \frac{1}{n} \right) - 1 \right) < \ln\left( 1 - \frac{1}{n} \right)$$

引入辅助函数 $f(x) = (1 - x)\ln(1 - x) + x$ 。因此只需证明在区间(0, 1)内有 $f(x) > 0$ 即可。由于 $f'(x) = - \ln(1 - x)$ ，显然在(0,1)内 $f'(x) > 0$ ，则 $f(x)$ 在(0,1)单调递增。又 $f(0) = 0$ ，所以在(0,1)内 $f(x) > 0$ 。

（左半部分）先将不等式 $\frac{1}{2ne} < \frac{1}{e} - \left( 1 - \frac{1}{n} \right)^{n}$ 转化为等价不等

$$\ln\left( 1 - \frac{1}{n} \right) < \frac{1}{n}\left\lbrack \ln\left( 1 - \frac{1}{2n} \right) - 1 \right\rbrack,\quad\text{即}\quad\frac{1}{n}\ln\left( 2 - \frac{1}{n} \right) - (1 + \ln 2)\frac{1}{n} - \ln\left( 1 - \frac{1}{n} \right) > 0.$$

引入辅助函数 $g(x) = x\ln(2 - x) - (1 + \ln 2)x - \ln(1 - x)$ ，因此只需证明在 $(0,1)$ 内 $g(x) > 0$ .

$$g'(x) = \ln(2 - x) - \frac{x}{2 - x} - (1 + \ln 2) + \frac{1}{1 - x} = \ln(2 - x) - \frac{2}{2 - x} - \ln 2 + \frac{1}{1 - x}$$

$$g^{''}(x) = - \frac{1}{2 - x} - \frac{2}{(2 - x)^{2}} + \frac{1}{(1 - x)^{2}} = \frac{x\left( x^{2} - 4x + 5 \right)}{(2 - x)^{2}(1 - x)^{2}}$$

在(0,1)内 $g''(x) > 0$ ，因此 $g'(x)$ 单调递增。而 $g'(0) = 0$ ，于是在(0,1)内 $g'(x) > 0$ 。所以 $g(x)$ 在(0,1)内单调递增，又 $g(0) = 0$ ，所以在(0,1)内 $g(x) > 0$ 。

17. 证明 先证 $e < \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n}$ ，即 $1 < \ln\left( \frac{2n + 1}{2n} \right) + n\ln\left( \frac{n + 1}{n} \right)$ .

令 $f(x) = \ln\left( \frac{2x + 1}{2x} \right) + x\ln\left( \frac{x + 1}{x} \right) - 1$ ， $(x > 0)$ ，有 $\lim_{x \rightarrow + \infty}f(x) = \ln 1 + \ln e - 1 = 0$

$$f'(x) = - \frac{1}{(2x + 1)x} + \ln\left( \frac{x + 1}{x} \right) - \frac{1}{x + 1},\quad\lim_{x \rightarrow + \infty}f'(x) = 0$$

当 $x > 0$ 时，有 $f''(x) = \frac{4x + 1}{(2x^{2} + x)^{2}} - \frac{1}{x^{2} + x} + \frac{1}{(x + 1)^{2}} = \frac{5x^{2} + 5x + 1}{(2x^{2} + x)^{2}(x + 1)^{2}} > 0$

从而知当 $x \rightarrow + \infty$ 时 $f'(x)$ 单调增加且趋于零，所以当 $x > 0$ 时 $f'(x) < 0$ 。进而知 $x \rightarrow + \infty$ 时 $f(x)$ 单调减少且趋于零，于是当 $x > 0$ 时 $f(x) > 0$ ，所以有

$$\ln\left( \frac{2n + 1}{2n} \right) + n\ln\left( \frac{n + 1}{n} \right) - 1 > 0\text{即}e < \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n}$$

类似，作辅助函数

$$g(x) = \ln\left( \frac{2x + 2}{2x + 1} \right) + x\ln\left( \frac{x + 1}{x} \right) - 1,\quad(x > 0)$$

同样可以证明 x \> 0 时 $g(x) < 0$ ，从而对自然数 n，有 $\left( 1 + \frac{1}{2n + 1} \right)\left( 1 + \frac{1}{n} \right)^{n} < e$ .

18. 证明 作变量代换 $x = e^{t}$ ，则该题可转化为与2.2节例28同类型的问题。令 $x = e^{t}$ ，或 $t = \ln x$ ，则当 $x \geq 1$ 时，有 $t \geq 0$ ，记 $F(t) = f(e^{t}) = f(x)$ ，则

$$\begin{matrix}
F'(t) = f'(e^{t})e^{t} = xf'(x) \\
F^{''}(t) = f^{''}(e^{t})e^{2t} + f'(e^{t})e^{t} = x^{2}f^{''}(x) + xf'(x)
\end{matrix}$$

代入题设条件有

$$F^{''}(t) - 4F'(t) - 5F(t) \geq 0,F(0) = 6,F'(0) = 0$$

记 $g(t) = F'(t) - 5F(t)$ ，则

$$g'(t) + g(t) = F^{''}(t) - 4F'(t) - 5F(t) \geq 0 \Rightarrow \lbrack g(t)e^{t}\rbrack' \geq 0$$

当 $t \geq 0$ 时，有

$$\begin{matrix}
g(t)e^{t} \geq g(0) = - 30 \Rightarrow F'(t) - 5F(t) \geq - 30e^{- t} \\
 \Rightarrow \lbrack F(t)e^{- 5t}\rbrack' \geq - 30e^{- 6t} \Rightarrow \lbrack F(t)e^{- 5t} - 5e^{- 6t}\rbrack' \geq 0
\end{matrix}$$

再由单调性，得

$$F(t)e^{- 5t} - 5e^{- 6t} \geq F(0) - 5 = 1$$

所以 $F(t) \geq e^{5t}(1 + 5e^{- 6t}) = e^{5t} + 5e^{- t}$ ，即 $f(x) \geq x^{5} + \frac{5}{x}$ .

19. 解 设 $0 < a < b$ ， $f(x) = \left( \frac{x}{a} - 1 \right)^{2} + \left( \frac{b}{x} - 1 \right)^{2}(a \leq x \leq b)$ ，则

当 $a = 1,b = s$ 时， $f(r) = (r - 1)^{2} + \left( \frac{s}{r} - 1 \right)^{2}$ ；当 $a = s,b = 4$ 时， $f(t) = \left( \frac{t}{s} - 1 \right)^{2} + \left( \frac{4}{t} - 1 \right)^{2}$ 。

所以问题可归结为求函数 $f(x)$ 在区间 $a \leq x \leq b$ 上的最小值问题.

记 $\frac{x}{a} = z,\frac{b}{a} = c$ ，则 $f(x) = g(z) = (z - 1)^{2} + \left( \frac{c}{z} - 1 \right)^{2}$ 。由 $g'(z) = 0$ 可得

$$z^{4} - z^{3} + cz - c^{2} = (z^{2} - c)(z^{2} - z + c) = 0$$

这个方程有唯一的正根 $z = \sqrt{c}$ 由于 $0 < a < b,c > 1,\sqrt{c} > 1$ ，以及

$$g(1) = g(c) = (c - 1)^{2} = (\sqrt{c} - 1)^{2}(\sqrt{c} + 1)^{2} > 2(\sqrt{c} - 1)^{2} = g(\sqrt{c})$$

因此， $g(z)$ 在 $z = \sqrt{c}$ 处达到它在 $1 \leq z \leq c$ 上的最小值。由此可知， $f(x)$ 在 $a \leq x \leq b$ 上的最小值在 $x = a\sqrt{\frac{b}{a}} = \sqrt{ab}$ 处达到。因此所给定的 r, s, t 的函数的最小值在 $r = \sqrt{s}$ ， $t = \sqrt{4s} = 2r$ 以及 $s = \sqrt{rt} = \sqrt{2}r$ 处达到。由此可推得 $r = \sqrt{2}$ , s=2, $t = 2\sqrt{2}$ ，即所要找的最小值等于 $4(\sqrt{2} - 1)^{2} = 12 - 8\sqrt{2}$ 。

20. 解 记 $f(x) = x^{3} - 3x + 1$ ，由 $f( - 2) = - 1 < 0 < f( - 1) = 1$ ， $f(1) = - 1 < 0 < f(2) = 3$ 知，方程 $f(x) = 0$ 有且仅有 3 个实根，分别位于区间 $( - 2, - 1),( - 1,1),(1,2)$ 内.

绝对值最小的根在区间 $( - 1,1)$ 内．当 $x \in ( - 1,1)$ 时， $x^{3}$ 更小，所以方程的根与 $- 3x + 1 = 0$ 的根 $x_{0} = \frac{1}{3}$ 接近，设 $x_{1} = x_{0} + \Delta x$ 是方程 $f(x) = 0$ 的根，由泰勒公式

$$f(x_{1}) = f(x_{0}) + f'(x_{0})\Delta x + o((\Delta x)^{2}) \approx f(x_{0}) + f'(x_{0})\Delta x$$

由 $f(x_{0}) + f'(x_{0})\Delta x = 0$ 得 $\Delta x = - \frac{f(x_{0})}{f'(x_{0})}$ ，所以 $x_{1} \approx x_{0} - \frac{f(x_{0})}{f'(x_{0})} = \frac{1}{3} + \frac{1}{72} = \frac{25}{72}.$

由于 $\frac{25}{72} \approx 0.3472$ ， $f(0.347) = 0.0008 > 0$ ， $f(0.348) = - 0.0019 < 0$ ，所以取 $x = 0.347$ 就满足题设要求.

21. 证明 方法1 固定 $c$ ，令 $g(x) = f(x) - f'(x)(x - c) + f''(x)(x - c)^{2}/2$ ，那么

$g'(x) = f'''(x)(x - c)^{2}/2 \geq 0$ ，（当且仅当 x = c 时它为 0）

于是，对 $y > 0$ 有

$$\begin{aligned}
 & f(c + y) - f'(c + y)y + f^{''}(c + y)y^{2}/2 = g(c + y) > g(c - y) \\
 & \quad = f(c - y) + f'(c - y)y + f^{''}(c - y)y^{2}/2 > f^{''}(c - y)y^{2}/2
\end{aligned}$$

由中值定理知，存在 $\theta \in (c - y,c + y)$ ，满足

$$f^{''}(c + y) - f^{''}(c - y) = 2yf^{'''}(\theta) \leq 2yf(\theta) < 2yf(c + y)$$

再由以上两个不等式得到
chars=11653 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=4/14
$$x_{1} = f\lbrack f(x_{1})\rbrack = f\lbrack f(x_{2})\rbrack = x_{2}$$

所以， $f$ 是一一对应的。现证明 $f$ 是严格单调的。用反证法。设 $f$ 不是严格单调的，则必存在 $x_{1} < x_{2} < x_{3}$ ，使得 $f(x_{1}) < f(x_{2})$ ，但 $f(x_{2}) > f(x_{3})$ （或 $f(x_{1}) > f(x_{2})$ ， $f(x_{2}) < f(x_{3})$ ），下面讨论 $f(x_{1}) < f(x_{2})$ ， $f(x_{2}) > f(x_{3})$ 的情形（括号内的情形类似可证）。

任取一数 $c$ ，使 $\max\{ f(x_{1}),f(x_{3})\} < c < f(x_{2})$ ，由介值定理知： $\exists\xi_{1} \in (x_{1},x_{2})$ 和 $\xi_{2} \in (x_{2},x_{3})$ ，使得 $f(\xi_{1}) = c = f(\xi_{2})$ 。这与 $f$ 是一一对应的相矛盾，故 $f$ 是严格单调的。

因为 $\forall x \in \lbrack 0,1\rbrack$ ，要么 $f(x) \geq x$ ，要么 $f(x) \leq x$ ．由于 $f$ 严格单调，且 $f(0) = 0,f(1) = 1$ ，所以 $f$ 是严格单调递增的.因此，当 $f(x) \geq x$ 时，有 $x = f\lbrack f(x)\rbrack \geq f(x)$ ；当 $f(x) \leq x$ 时，有 $x = f\lbrack f(x)\rbrack \leq f(x)$ 故总有 $f(x) = x$ ：

35. 证明 首先 f 在 R 上连续. 令 x = y = 0，可得 $f(0) = 0$ .

$\forall x_{0} \in \mathbf{R}$ ，由 $f(x) = f(x - x_{0}) + f(x_{0})$ 及 $f$ 在 $x = 0$ 连续性得

$$\lim_{x \rightarrow x_{0}}f(x) = \lim_{x \rightarrow x_{0}}\left\lbrack f\left( x - x_{0} \right) + f\left( x_{0} \right) \right\rbrack = f(0) + f\left( x_{0} \right) = f\left( x_{0} \right)$$

所以 f 在 R 上连续.

以 $y = - x$ 代入，得 $f(x) = - f( - x)$ ，即 $f(x)$ 为奇函数。对正整数 $p,q$ ，反复运用等式 $f(x + y) = f(x) + f(y)$ ，得

$$f(p) = pf(1),\quad f\left( \frac{1}{q} \right) = \frac{1}{q}f(1)$$

由此结果及 $f(x)$ 为奇函数知，对任何有理数 $r = \frac{p}{q}(q \neq 0)$ ，有 $f(r) = rf(1)$ ，因此， $\forall x \in \mathbf{R},$ 取有理数列 $\{ r_{n}\},r_{n} \rightarrow x(n \rightarrow \infty)$ ，由 $f$ 的连续性得

$$f(x) = \lim_{n \rightarrow \infty}f\left( r_{n} \right) = \lim_{n \rightarrow \infty}r_{n}f(1) = xf(1)$$

36. 证明 任给 $\varepsilon > 0$ ，由 $f(x)$ 的一致连续性知，存在整数 $P > 0$ ，当 $|x - y| \leq \frac{1}{P}(x,y \geq 0)$ 时，有 $|f(x) - f(y)| < \frac{1}{2}\varepsilon$ ①

取 $x_{1} = \frac{1}{P},x_{2} = \frac{2}{P},\cdots,x_{P} = 1$ ，由条件 $\lim_{n \rightarrow \infty}f(x_{i} + n) = 0(i = 1,2,\cdots,P)$ 知，有整数 N\>0 ，使 $n \geq N$ 时， $|f(x_{i + n})| < \frac{1}{2}\varepsilon.$

这样，对于任意的 $x > 0$ ，当 $x \geq N + 1$ 时，由于 $x_{i}$ 在\[0,1\]区间上等距分布，所以可得到 $x$ 的取整余下部分必和某个 $x_{i}$ 的距离不超过 $\frac{1}{P}$ ，从而有

$$\mid f(x) \mid = \mid f(\lbrack x\rbrack + x_{i}) - f(x) - f(\lbrack x\rbrack + x_{i}) \mid \leq \mid f(x) - f(\lbrack x\rbrack + x_{i}) \mid + \mid f(\lbrack x\rbrack + x_{i}) \mid$$

(这里\[\]为取整函数)

对于上述不等式右边的第一项，由于 $|x - \lbrack x\rbrack - x_{i}| \leq \frac{1}{P}$ ，由①式知，其值小于 $\frac{1}{2}\varepsilon$ ，而在 $x \geq N + 1$ 时， $\lbrack x\rbrack + x_{i} \geq N$ 。从而有 $|f(\lbrack x\rbrack + x_{i})| \leq \frac{1}{2}\varepsilon$ ，这样，当 $x \geq N + 1$ 时，有 $|f(x)| < \frac{1}{2}\varepsilon + \frac{1}{2}\varepsilon = \varepsilon$ 。从而知 $f(x)$ 在正半轴上， $\lim_{x \rightarrow \infty}f(x) = 0$ 。

## 综合题2

1.  解 当 $x \neq 0$ 时，因为 $\sum_{k = 1}^{n}\frac{|x|^{k/n}}{n + 1} < \frac{|x|^{1/n}}{n + \frac{1}{n}} + \frac{|x|^{2/n}}{n + \frac{2}{n}} + \cdots + \frac{|x|^{n/n}}{n + \frac{n}{n}} < \sum_{k = 1}^{n}\frac{|x|^{k/n}}{n}$

若 $|x| = 1$ ，由于 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\frac{1}{n + 1} = \lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\frac{1}{n} = 1$ ，所以 $f( \pm 1) = 1$ 。

若 $|x| \neq 1$ ，由于 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\frac{|x|^{k/n}}{n + 1} = \lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\frac{|x|^{k/n}}{n} = \int_{0}^{1}|x|^{t}dt = \frac{|x| - 1}{\ln|x|}$ ，所以 $f(x) = \frac{|x| - 1}{\ln|x|}$ .

又

$$\begin{matrix}
f(0) = \lim_{n \rightarrow \infty}\frac{1}{n}\ln\left( \frac{\pi}{2} - \arctan n \right) = \lim_{x \rightarrow + \infty}\frac{1}{x}\ln\left( \frac{\pi}{2} - \arctan x \right) \\
 = - \lim_{x \rightarrow + \infty}\frac{1/(1 + x^{2})}{\pi/2 - \arctan x} = \lim_{x \rightarrow + \infty}\frac{2x/(1 + x^{2})^{2}}{1/(1 + x^{2})} = \lim_{x \rightarrow + \infty}\frac{2x}{1 + x^{2}} = 0
\end{matrix}$$

综上有

$$f(x) = \left\{ \begin{matrix}
\frac{|x| - 1}{\ln|x|}, & x \neq 0,x \neq \pm 1 \\
1, & x = \pm 1 \\
0, & x = 0
\end{matrix} \right.\ .$$

当 $x \neq 0,x \neq \pm 1$ 时，

$$f(x) = \frac{|x| - 1}{\ln|x|} = \left\{ \begin{matrix}
\frac{x - 1}{\ln x}, & x > 0,x \neq 1 \\
\frac{- x - 1}{\ln( - x)}, & x < 0,x \neq - 1
\end{matrix}. \right.\ $$

则

$$f'(x) = \left\{ \begin{matrix}
\frac{x\ln x - x + 1}{x(\ln x)^{2}},\quad x > 0,x \neq 1 \\
\frac{- x\ln( - x) + x + 1}{x(\ln( - x))^{2}},\quad x < 0,x \neq - 1
\end{matrix}. \right.\ $$

当 $x = 1$ 时，易验证 $f(x)$ 连续，则

$$f'(1) = \lim_{x \rightarrow 1}f'(x) = \lim_{x \rightarrow 1}\frac{x\ln x - x + 1}{x(\ln x)^{2}} = \lim_{x \rightarrow 1}\frac{x\ln x - x + 1}{(x - 1)^{2}} = \lim_{x \rightarrow 1}\frac{\ln x}{2(x - 1)} = \frac{1}{2}$$

类似有 $f'( - 1) = - \frac{1}{2}$ .（也可由 $f'(x)$ 是奇函数得到）

由导数的定义有 $f'(0) = \lim_{x \rightarrow 0}\frac{\frac{|x| - 1}{\ln|x|} - 0}{x} = \infty$ （不存在）

2.  证明 曲线 C 的参数方程为 $\left\{ \begin{aligned}
    x & = f(\theta)\cos(\theta) \\
    y & = f(\theta)\sin(\theta)
    \end{aligned} \right.\$ ，过点 $M(\theta,f(\theta))$ 的切线斜率为

$$\tan\alpha = \frac{dy}{dx} = \frac{\dot{y}}{\dot{x}} = \frac{f'(\theta)\sin\theta + f(\theta)\cos\theta}{f'(\theta)\cos\theta - f(\theta)\sin\theta} = \frac{f'(\theta)\tan\theta + f(\theta)}{f'(\theta) - f(\theta)\tan\theta}$$

由附图 2.2 可知，曲线上点 M 处的切线与向径 OM 的夹角 $\varphi$ 满足

$$\tan\varphi = \tan(\alpha - \theta) = \frac{\tan\alpha - \tan\theta}{1 + \tan\alpha\tan\theta} = \frac{f(\theta)}{f'(\theta)}.$$

即 $\varphi = \arctan\frac{f(\theta)}{f'(\theta)}$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId157.jpg){width="4.527777777777778in" height="2.5555555555555554in"}

3.  证明 因为 $2^{n}\sin\frac{x}{2^{n}}\cos\frac{x}{2^{n}}\cos\frac{x}{2^{n - 1}}\ldots\cos\frac{x}{2} = \sin x$ ，等式两

附图 2.2

边取对数，得

$$\ln 2^{n} + \ln\left| \cos\frac{x}{2^{n}} \right| + \ln\left| \cos\frac{x}{2^{n - 1}} \right| + \ldots + \ln\left| \cos\frac{x}{2} \right| = \ln|\sin x| - \ln\left| \sin\frac{x}{2^{n}} \right|$$

等式两边同时对 $x$ 求导，得

$$\frac{1}{2^{n}} \cdot \frac{- \sin\frac{x}{2^{n}}}{\cos\frac{x}{2^{n}}} + \frac{1}{2^{n - 1}} \cdot \frac{- \sin\frac{x}{2^{n - 1}}}{\cos\frac{x}{2^{n - 1}}} + \ldots + \frac{1}{2} \cdot \frac{- \sin\frac{x}{2}}{\cos\frac{x}{2}} = \frac{\cos x}{\sin x} - \frac{1}{2^{n}} \cdot \frac{\cos\frac{x}{2^{n}}}{\sin\frac{x}{2^{n}}},$$

即有

$$\frac{1}{2}\tan\frac{x}{2} + \frac{1}{4}\tan\frac{x}{4} + \ldots + \frac{1}{2^{n}}\tan\frac{x}{2^{n}} = \frac{1}{2^{n}}\cot\frac{x}{2^{n}} - \cot x$$

4.  解 设人从点 A 开始向圆心 O 运动，经时间 t 到达 C 点，灯所在位置为 B 点，连接 BC 交圆周于点 D（如附图 2.3 所示）.

记 $\theta = \angle ABC$ ，圆半径为 R， $\widehat{AD}$ 长为 S，人的运动速度为 v，由题意知： $OA \perp OB$ ， $R = \frac{100}{3}(\ m),v = \frac{5}{3}(\ m/s)$ .

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId160.jpg){width="3.2916666666666665in" height="3.3333333333333335in"}

因为 $OC = R\tan\left( \frac{\pi}{4} - \theta \right)$ ，又 OC = OA - AC = R - vt

附图2.3

所以，有

$$R - vt = R\tan\left( \frac{\pi}{4} - \theta \right)$$

又

$$S = 2R\theta$$

对①式、②式关于 t 求导，得

所以

$$\left\{ \begin{matrix}
v = R\sec^{2}\left( \frac{\pi}{4} - \theta \right)\frac{d\theta}{dt} \\
\frac{ds}{dt} = 2R\frac{d\theta}{dt} \\
\frac{ds}{dt} = 2v\cos^{2}\left( \frac{\pi}{4} - \theta \right)
\end{matrix} \right.\ $$

当 $OC = \frac{20}{3}\, m$ 时，由①式得 $\tan\left( \frac{\pi}{4} - \theta \right) = \frac{1}{5}$ ，代入③式得 $\frac{ds}{dt} = \frac{125}{39} \approx 3.2\,(\text{m/s})$ ，即当人行进到离中心 $\frac{20}{3}\, m$ 时，围墙上人影的移动速率是 $3.2\, m/s$ .

5.  解 令 $\theta = \arcsin x$ ，则 $y = \cos(\beta\theta)$ ， $y' = - \beta\sin(\beta\theta)/\sqrt{1 - x^{2}}$

$$(1 - x^{2})y^{''} - xy' = - \beta^{2}y$$

用莱布尼茨公式对上式两边求 $n - 1$ 阶导数，并置 $x = 0$ 得

$$y^{(n + 1)}(0) = \lbrack(n - 1)^{2} - \beta^{2})\rbrack y^{(n - 1)}(0)$$

再结合 $y(0) = 1$ ， $y'(0) = 0$ 得 $y^{(2m - 1)}(0) = 0$ ， $y^{(2m)}(0) = \prod_{k = 0}^{m - 1}(4k^{2} - \beta^{2})$ （ $m \geq 1$ ）

6.  证明 利用行列式构造辅助函数 $g(t) = \left| \begin{matrix}
    f(t) & t^{2} & t & 1 \\
    f(x) & x^{2} & x & 1 \\
    f(a) & a^{2} & a & 1 \\
    f(b) & b^{2} & b & 1
    \end{matrix} \right|$ ,

则 $g(a) = g(b) = g(x) = 0$ ，由罗尔定理知必然存在 $a < \alpha < x < \beta < b$ 使得 $g'(\alpha) = g'(\beta) = 0$ 。再用一次罗尔定理，推得必存在 $\alpha < \xi < \beta$ 使得 $g''(\xi) = 0$ 。按照第一行展开即得所求。

7.  证明 令

$$\frac{12}{(b - a)^{3}}\left\lbrack f(a) - f(b) + \frac{1}{2}(b - a)\left( f'(a) + f'(b) \right) \right\rbrack = k$$

则有恒等式

$$f(a) - f(b) + \frac{1}{2}(b - a)\left( f'(a) + f'(b) \right) - \frac{(b - a)^{3}}{12}k = 0$$

取辅助函数 $F(x) = f(a) - f(x) + \frac{1}{2}(x - a)(f'(a) + f'(x)) - \frac{(x - a)^{3}}{12}k$ ，由（\*）式得 $F(b) = 0$ ，又 $F(x)$ 在(0,1)内可导， $F(a) = 0$ ，在\[a,b\]上应用罗尔定理，推知必 $\exists\eta \in (a,b)$ ，使得 $F'(\eta) = 0$ 。由于

$$\begin{aligned}
F'(x) & = - f'(x) + \frac{1}{2}(f'(a) + f'(x)) + \frac{1}{2}(x - a)f^{''}(x) - \frac{1}{4}(x - a)^{2}k \\
 & = \frac{1}{2}(f'(a) - f'(x)) + \frac{1}{2}(x - a)f^{''}(x) - \frac{1}{4}(x - a)^{2}k
\end{aligned}$$

所以 $F'(a) = 0$ 。由于 $F'(x)$ 在 $(0,1)$ 上可导， $F'(a) = F'(\eta) = 0$ ，对函数 $F'(x)$ 在 $\lbrack a,\eta\rbrack$ 上应用罗尔定理，推知必 $\exists\xi \in (a,\eta) \subset (a,b)$ ，使得 $(F'(x))'|_{\xi} = F''(\xi) = 0$ 。因为

$$F^{''}(x) = - \frac{1}{2}f^{''}(x) + \frac{1}{2}f^{''}(x) + \frac{1}{2}(x - a)f^{'''}(x) - \frac{1}{2}(x - a)k = \frac{1}{2}(x - a)\left( f^{'''}(x) - k \right)$$

所以 $\frac{1}{2}(\xi - a)(f'''(\xi) - k) = 0$ ，于是 $k = f'''(\xi)$ ，代入（\*）式即为所求证的等式.

8.  证明 记 $f(x) = \sum_{k = 0}^{2n + 1}\frac{x^{k}}{k!}$ ，设 $F(x) = e^{- x}f(x)$ ，则 $F(x) = 0$ 与 $f(x) = 0$ 有相同的实根。因为 $F'(x) = - \frac{x^{2n + 1}e^{- x}}{(2n + 1)!}$ ，当 $x < 0$ 时， $F'(x) > 0$ ， $F(x)$ 单调增加。

由于 $\lim_{x \rightarrow - \infty}F(x) = - \infty,\quad F(0) = 1$ ，所以在 $( - \infty,0)$ 上 $F(x) = 0$ 有且仅有一个实数根.

当 $x > 0$ 时， $F'(x) < 0$ ， $F(x)$ 单调减少。由于 $F(0) = 1$ ， $\lim_{x \rightarrow + \infty}F(x) = 0$ ，所以在 $(0, + \infty)$ 上 $F(x) = 0$ 无实数根。

综上知 $F(x) = 0$ 在 $( - \infty, + \infty)$ 上有且仅有一个实数根. 所以原方程 $f(x) = 0$ 在 $( - \infty, + \infty)$ 上有且仅有一个实数根.

9.  证明 先证明 $Q(x)$ 至少有 $2n - 1$ 个实零点. 可以看出 $Q(x) = F(x)G(x)$ , 其中

$$F(x) = P'(x) + xP(x) = e^{- \frac{x^{2}}{2}}\left( e^{\frac{x^{2}}{2}}P(x) \right)',G(x) = xP'(x) + P(x) = (xP(x))'.$$

假定 $P(x)$ 恰有 n 个大于 1 的零点 $a_{i}$ ，且 $a_{1} < a_{2} < \cdots < a_{n}$ ，则由罗尔定理可见 $F(x)$ 有 n-1 个零点 $b_{i}$ ， $G(x)$ 有 n 个零点 $c_{i}$ ，它们满足

$$1 < a_{1} < b_{1} < a_{2} < b_{2} < \ldots < b_{n - 1} < a_{n},0 < c_{1} < a_{1} < c_{2} < a_{2} < \ldots < c_{n} < a_{n}$$

如果对所有的 $i,b_{i} \neq c_{i + 1}$ , 这些 $b_{i}$ 与 $c_{i}$ 就是 $Q(x)$ 的 $2n - 1$ 个不同的零点了, 所以假定对某个 $i,b_{i} = c_{i + 1} = r$ , 于是 $P'(r) + rP(r) = 0 = rP'(r) + P(r)$ , 从而 $(r^{2} - 1)P(r) = 0$ .

由于 $r = b_{i} > 1$ ，所以 $P(r) = 0$ 。由于 $a_{i} < r < a_{i + 1}$ ，这与上面所说 $a_{1},a_{2},\cdots,a_{n}$ 是 $P(x)$ 的全部大于 1 的零点的假设矛盾，因此方程 $Q(x) = 0$ 至少有 2n-1 个的互异实数根。

10. 证明 方法1 由拉格朗日公式得

$$f(0) - f( - 2) = 2f'\left( \xi_{1} \right), - 2 < \xi_{1} < 0;\quad f(2) - f(0) = 2f'\left( \xi_{2} \right),0 < \xi_{2} < 2$$

由 $|f(x)| \leq 1$ 知

$$\mid f'(\xi_{1}) \mid = \frac{\mid f(0) - f(2) \mid}{2} \leq 1; \mid f'(\xi_{2}) \mid = \frac{\mid f(2) - f(0) \mid}{2} \leq 1$$

令 $\varphi(x) = f^{2}(x) + \lbrack f'(x)\rbrack^{2}$ ，则有 $\varphi(\xi_{1}) \leq 2,\varphi(\xi_{2}) \leq 2$ .

因为 $\varphi(x)$ 在 $\lbrack\xi_{1},\xi_{2}\rbrack$ 上连续，且 $\varphi(0) = 4$ ，所以 $\varphi(x)$ 在 $(\xi_{1},\xi_{2})$ 内必取得极大值，设该极值点为 $\xi$ ，则有 $\varphi'(\xi) = 0$ ，即

$$2f(\xi) \cdot f'(\xi) + 2f'(\xi) \cdot f^{''}(\xi) = 0$$

因为 $|f(\xi)| \leq 1$ ，且 $\varphi(\xi) \geq 4$ ，所以 $f'(\xi) \neq 0$ ，于是有 $f(\xi) + f''(\xi) = 0,\quad\xi \in ( - 2,2)$

方法2 设 $G(x) = (f(x))^{2} + (f'(x))^{2}$ 和 $H(x) = f(x) + f''(x),( - 2 \leq x \leq 2)$ . 显然 $G'(x) = 2f'(x)H(x)$ . 因为 $H$ 是连续的，只要证明 $H$ 改变符号就够了.

假设对于所有 x 有 $H(x) > 0$ . (H(x) \< 0 类似可证)

因为 $|f(0)| \leq 1$ 和 $G(0) = 4$ ，或 $f'(0) \geq \sqrt{3}$ 或 $f'(0) \leq - \sqrt{3}$ ，不妨设 $f'(0) \geq \sqrt{3}$ 。（另外的情况是类似的）

假设使 $f'(x) < 1$ 的正数 x 的集合 S 是非空的，并设 g 是 S 的最大下界。则由 $f'(x)$ 的连续性和 $f'(0) \geq \sqrt{3}$ 可导出 g \> 0。对于 $0 \leq x \leq g$ ，由 $f'(x) \geq 0$ 及 $H(x) \geq 0$ 可导出
chars=4685 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 数学分析 | part=6/6
$$B(p + 1,q + 1) = \frac{q}{p + q + 1}B(p + 1,q).$$

(3) 令 $x = u^{2}$ 得

$$\Gamma(p) = 2\int_{0}^{\infty}u^{2p - 1}e^{- u^{2}}du,$$

故有

$$\begin{aligned}
\Gamma(p)\Gamma(q) & = 4\int_{0}^{\infty}u^{2p - 1}e^{- u^{2}}du\int_{0}^{\infty}v^{2q - 1}e^{- u^{2}}dv \\
 & = 4\int_{0}^{\infty}{\int_{0}^{\infty}u^{2p - 1}}v^{2q - 1}e^{- u^{2} - v^{2}}dudv \\
 & = 4\int_{0}^{\frac{\pi}{2}}d\varphi\int_{0}^{\infty}\rho^{2(p + q - 1)}\cos^{2p - 1}\varphi\sin^{2q - 1}\varphi e^{- \rho^{2}}d\rho,
\end{aligned}$$

作积分变换 $x = \cos^{2}\varphi$ ，则有

$$B(p,q) = \int_{0}^{1}x^{p - 1}(1 - x)^{q - 1}dx = 2\int_{0}^{\frac{\pi}{2}}(\cos\varphi)^{2p - 1}(\sin\varphi)^{2q - 1}d\varphi,$$

从而有

$$\Gamma(p)\Gamma(q) = 2B(p,q)\int_{0}^{\infty}\rho^{2(p + q) - 1}e^{- \rho^{2}}d\rho,$$

$$\Gamma(p + q) = \int_{0}^{\infty}x^{p + q - 1}e^{- x}dx = 2\int_{0}^{\infty}\rho^{2(p + q) - 1}e^{- \rho^{2}}d\rho,$$

综上所述，有

$$B(p,q) = \frac{\Gamma(p)\Gamma(q)}{\Gamma(p + q)}.$$

例 8.16 $f_{n}(x) = \sum_{i = 1}^{n}\frac{1}{n}f\left( x + \frac{i}{n} \right)$ ，其中 $f(x) = \int_{0}^{\infty}\frac{t^{2}}{1 + t^{x}}dt$ ，证明： 函数列 $f_{n}(x)(n = 1,2,\cdots)$ 在 $\lbrack 4,A\rbrack(A \geq 4)$ 上一致收敛.

证 首先考虑含参积分 $g(x) = \int_{1}^{\infty}\frac{t^{2}}{1 + t^{x}}dt$ ，因 $\frac{t^{2}}{1 + t^{x}} \leq \frac{t^{2}}{1 + t^{4}},t \geq 1$ ，故 $g(x) = \int_{1}^{\infty}\frac{t^{2}}{1 + t^{x}}dt$ 在 $\lbrack 4,A + 1\rbrack$ 上一致收敛，从而 $g(x) = \int_{1}^{\infty}\frac{t^{2}}{1 + t^{x}}dt$ 在 $\lbrack 4,A + 1\rbrack$ 上一致连续，对任意的 $\varepsilon > 0$ ，可找 $\delta > 0$ ，使得 $x_{1},x_{2} \in \lbrack 4,A + 1\rbrack$ ， $|x_{2} - x_{1}| < \delta$ 时，有 $|f(x_{2}) - f(x_{1})| < \varepsilon$ ，考虑

$$\begin{aligned}
F(x) & = \int_{x}^{x + 1}f(t)dt = \sum_{i = 0}^{n - 1}{\int_{x + \frac{i}{n}}^{x + \frac{i + 1}{n}}f}(t)dt = \frac{1}{n}\sum_{i = 0}^{n - 1}f\left( x + \frac{i}{n} + \frac{\theta_{i}}{n} \right) \\
 & = \frac{1}{n}\sum_{i = 0}^{n - 1}f\left( x + \frac{i}{n} \right) + \frac{1}{n}\sum_{i = 0}^{n - 1}\left( f\left( x + \frac{i}{n} + \frac{\theta_{i}}{n} \right) - f\left( x + \frac{i}{n} \right) \right),
\end{aligned}$$

于是有 $|F(x) - f_{n}(x)| < \varepsilon\left( n \geq N,\frac{1}{N} < \delta \right)$ ，即 $f_{n}(x)(n = 1,2,\ldots)$ 在 $\lbrack 4,A\rbrack(A \geq 4)$ 上一致收敛于 $F(x)$ .

例8.17 函数 $f(x)$ 在整个数轴上连续并且 $f(x) > 0$ ，已知对所有的 $t$ $\int_{- \infty}^{+ \infty}e^{- |t - x|}f(x)dx \leq 1.$ 证明： $\forall a,b(a < b),\int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + 1$ 成立.

证 $\forall a,b(a < b)$ 有，

$$\int_{a}^{b}e^{|t - x|}f(x)dx \leq 1,$$

因此，

$$\int_{a}^{b}dt\int_{a}^{b}e^{- |t - x|}f(x)dx \leq b - a.$$

但

$$\int_{a}^{b}dt\int_{a}^{b}e^{- |t - x|}f(x)dx = \int_{a}^{b}f(x)\int_{a}^{b}e^{- |t - x|}dtdx,$$

其中，

$$\int_{a}^{b}e^{- |t - x|}dt = \int_{a}^{x}e^{t - x}dt + \int_{x}^{b}e^{x - t}dt = 2 - e^{a - x} - e^{x - b},$$

所以，式①可改写为

$$\int_{a}^{b}f(x)(2 - e^{a - x} - e^{x - b})dx \leq b - a,$$

即

$$\int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + \frac{1}{2}\left\lbrack \int_{a}^{b}e^{a - x}f(x)dx + \int_{a}^{b}e^{x - b}f(x)dx \right\rbrack.$$

然而

$$\int_{a}^{b}e^{a - x}f(x)dx = \int_{a}^{b}e^{- |x - a|}f(x)dx \leq \int_{- \infty}^{+ \infty}e^{- |x - a|}f(x)dx \leq 1,$$

同样，

$$\int_{a}^{b}e^{x - b}f(x)dx \leq 1.$$

所以，

$$\int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + 1.$$

例8.18 设 $f^{(n + 1)}(x)$ 在点 $\mathbf{a}$ 的某邻域内连续，

$$f(a + h) = f(a) + f'(a)h + \ldots + \frac{1}{n!}f^{(n)}(a + \theta h)h^{n},$$

其中， $0 < \theta < 1$ ，且 $f^{(n + 1)}(x) \neq 0$ ，试证明： $\lim_{h \rightarrow 0}\theta = \frac{1}{n + 1}$

证 将 $f(a + h)$ 在点 $a$ 处展成 $n$ 阶泰勒公式，有

$$f(a + h) = f(a) + f'(a)h + \ldots + \frac{1}{n!}f^{(n)}(a)h^{n} + \frac{1}{(n + 1)!}f^{(n + 1)}(a + \theta_{1}h)h^{n + 1},$$

其中， $0 < \theta_{1} < 1$ .由已知条件和上式，可知

$$\frac{h^{n}}{n!}f^{(n)}(a + \theta h) = \frac{h^{n}}{n!}f^{(n)}(a) + \frac{h^{n + 1}}{(n + 1)!}f^{(n + 1)}(a + \theta_{1}h),$$

或即

$$\frac{h^{n}}{n!}\left\lbrack f^{(n)}(a + \theta h) - f^{(n)}(a) \right\rbrack = \frac{h^{n + 1}}{(n + 1)!}f^{(n + 1)}(a + \theta_{1}h).$$

对 $f^{(n)}(x)$ 在以 $a$ 和 $a + \theta h$ 为端点的闭区间上应用拉格朗日中值定理，有

$$\frac{h^{n}}{n!}\left\lbrack f^{(n)}(a + \theta h) - f^{(n)}(a) \right\rbrack = \frac{h^{n}}{n!}f^{(n + 1)}(a + \theta_{2}\theta h)\theta h,\quad 0 < \theta_{2} < 1,$$

从而

$$\frac{h^{n}}{n!}f^{(n + 1)}(a + \theta_{2}\theta h)\theta h = \frac{h^{n + 1}}{(n + 1)!}f^{(n + 1)}(a + \theta_{1}h),$$

或即

$$\theta = \frac{1}{n + 1}\frac{f^{(n + 1)}(a + \theta_{1}h)}{f^{(n + 1)}(a + \theta_{2}\theta h)},$$

因此

$$\lim_{h \rightarrow 0}\theta = \lim_{h \rightarrow 0}\frac{1}{n + 1}\frac{f^{(n + 1)}(a + \theta_{1}h)}{f^{(n + 1)}(a + \theta_{2}\theta h)} = \frac{1}{n + 1}.$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId93.jpg){width="6.0in" height="6.09523731408574in"}
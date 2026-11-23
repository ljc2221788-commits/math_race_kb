chars=11591 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=10/14
设将苯的总体积 m 分为 $m_{1}$ ， $m_{2}$ 和 $m_{3}$ 三份。经第一次萃取，有

$$ax_{0} = m_{1}y_{1} + ax_{1} = (m_{1}k + a)x_{1}$$

由此得

$$x_{1} = \frac{ax_{0}}{m_{1}k + a}$$

同理，对第二次萃取，可得

$$x_{2} = \frac{ax_{1}}{m_{2}k + a}$$

对第三次萃取，可得

$$x_{3} = \frac{ax_{2}}{m_{3}k + a}$$

将②，①式依次代入③式得

$$x_{3} = \frac{a^{3}x_{0}}{(m_{1}k + a)(m_{2}k + a)(m_{3}k + a)}$$

为了在一定苯量时得到理想的萃取， $x_{3}$ 应取得极小值。由于其分子 $a^{3}x_{0}$ 是常数，所以只需分母使 $(m_{1}k + a)(m_{2}k + a)(m_{3}k + a)$ 取得极大值。为此，设

$$u = u(m_{1},m_{2},m_{3}) = (m_{1}k + a)(m_{2}k + a)(m_{3}k + a)(m_{1},m_{2},m_{3} > 0)$$

下面求 u 在条件 $m_{1} + m_{2} + m_{3} = m$ 下的最大值.

$$\begin{aligned}
 & \text{令}L(m_{1},m_{2},m_{3},\lambda) = (m_{1}k + a)(m_{2}k + a)(m_{3}k + a) + \lambda(m_{1} + m_{2} + m_{3} - m) \\
 & \text{由}\left\{ \begin{matrix}
L_{m_{1}} = k(m_{2}k + a)(m_{3}k + a) + \lambda = 0 \\
L_{m_{2}} = k(m_{1}k + a)(m_{3}k + a) + \lambda = 0 \\
L_{m_{3}} = k(m_{1}k + a)(m_{2}k + a) + \lambda = 0 \\
L_{\lambda} = m_{1} + m_{2} + m_{3} - m = 0
\end{matrix}, \right.\ \text{解得}m_{1} = m_{2} = m_{3} = \frac{m}{3}.
\end{aligned}$$

从实际情况可判定 $u$ 必有最大值，而 $m_{1} = m_{2} = m_{3} = \frac{m}{3}$ 是唯一的驻点，因而它就是所求的解。即将已有的苯量三等分，可使三次萃取回收的醋酸最多。

## 综合题5

1.  解 由于积分域关于直线 $y = x$ 对称，则

$$\iint_{D}^{}\frac{a\sqrt{f(x)} + b\sqrt{f(y)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma = \iint_{D}^{}\frac{a\sqrt{f(y)} + b\sqrt{f(x)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma$$

从而

$$\begin{aligned}
\iint_{D}^{}\frac{a\sqrt{f(x)} + b\sqrt{f(y)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma & = \frac{1}{2}\left\lbrack \iint_{D}^{}\frac{a\sqrt{f(x)} + b\sqrt{f(y)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma + \iint_{D}^{}\frac{a\sqrt{f(y)} + b\sqrt{f(x)}}{\sqrt{f(x)} + \sqrt{f(y)}}d\sigma \right\rbrack \\
 & = \frac{1}{2}\iint_{D}^{}(a + b)d\sigma = \frac{a + b}{2}\pi
\end{aligned}$$

2.  解 如附图 2.7 所示，被积函数的不连续线 $y = x^{2} + k(k = 0,1,2,3)$ 将区域 D 分为四个部分.

当 $x^{2} \leq y \leq x^{2} + 1$ 时， $\lbrack y - x^{2}\rbrack = 0$ ；当 $x^{2} + 1 \leq y \leq x^{2} + 2$ 时， $\lbrack y - x^{2}\rbrack = 1$ ；

当 $x^{2} + 2 \leq y \leq x^{2} + 3$ 时， $\lbrack y - x^{2}\rbrack = 2$ ；当 $x^{2} + 3 \leq y \leq x^{2} + 4$ 时， $\lbrack y - x^{2}\rbrack = 3$

各抛物线与直线 y=4 在第一象限的交点为 $A(1,4)$ ， $B(\sqrt{2},4)$ ， $C(\sqrt{3},4)$ ， $D(2,4)$ ，积分区域关于

$$\begin{matrix}
I = 2\left\lbrack \int_{0}^{\sqrt{2}}dx\int_{x^{2} + 1}^{x^{2} + 2}dy + \int_{\sqrt{2}}^{\sqrt{3}}dx\int_{x^{2} + 1}^{4}dy \right\rbrack \\
\quad + 2\sqrt{2}\left\lbrack \int_{0}^{1}dx\int_{x^{2} + 2}^{x^{2} + 3}dy + \int_{1}^{\sqrt{2}}dx\int_{x^{2} + 2}^{4}dy \right\rbrack + 2\sqrt{3}\int_{0}^{1}dx\int_{x^{2} + 3}^{4}dy \\
 = \frac{4}{3}(4 + 4\sqrt{3} - 3\sqrt{2})
\end{matrix}$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId176.jpg){width="3.25in" height="3.7916666666666665in"}

3.  解 采用极坐标 $x = \rho\cos\varphi,y = \rho\sin\varphi$ ，则

附图 2.7

$$I = \int_{0}^{1}d\rho\int_{0}^{2\pi}\left( \cos\varphi \cdot \frac{\partial f}{\partial x} + \sin\varphi \cdot \frac{\partial f}{\partial y} \right)\rho d\varphi = \int_{0}^{1}d\rho\int_{x^{2} + y^{2} = \rho^{2}}^{}\left( \frac{\partial f}{\partial x} \cdot dy - \frac{\partial f}{\partial y}dx \right)$$

对曲线积分利用 Green 公式有

$$\int_{x^{2} + y^{2} = \rho^{2}}^{}\frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)dxdy = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}(x^{2}y^{2})dxdy = \frac{\pi}{24}\rho^{6}$$

所以

$$I = \int_{0}^{1}\frac{\pi}{24}\rho^{6}d\rho = \frac{\pi}{168}$$

4.  解 $f(x,t)$ 中只有分母与 $x$ 有关，由于 $\lim_{x \rightarrow + \infty}\left( \frac{2}{\pi}\arctan\frac{x}{t^{2}} \right)^{x} = e^{\lim_{x \rightarrow + \infty}x\ln\left( \frac{2}{\pi}\arctan\frac{x}{t^{2}} \right)}$ ，而

$$\lim_{x \rightarrow + \infty}x\ln\left( \frac{2}{\pi}\arctan\frac{x}{t^{2}} \right)^{x} = \lim_{x \rightarrow + \infty}\frac{\ln\left\lbrack 1 - \left( 1 - \frac{2}{\pi}\arctan\frac{x}{t^{2}} \right) \right\rbrack}{\frac{1}{x}}$$

$$= \lim_{x \rightarrow + \infty}\frac{- \left( 1 - \frac{2}{\pi}\arctan\frac{x}{t^{2}} \right)}{\frac{1}{x}} = - \frac{2}{\pi}\lim_{x \rightarrow + \infty}\frac{\frac{1}{1 + \left( \frac{x}{t^{2}} \right)^{2}}\frac{1}{t^{2}}}{\frac{1}{x^{2}}} = - \frac{2}{\pi}t^{2}$$

所以 $\lim_{x \rightarrow + \infty}\left( \frac{2}{\pi}\arctan\frac{x}{t^{2}} \right)^{x} = e^{- \frac{2}{\pi}t^{2}}$ ，则 $\lim_{t \rightarrow 0^{+}}\lim_{x \rightarrow + \infty}f(x,t) = \lim_{t \rightarrow 0^{+}}\frac{\int_{0}^{\sqrt{t}}dx\int_{x}^{t}\sin y^{2}dy}{(e^{- \frac{2}{\pi}t^{2}} - 1)\arctan t^{2}}.$

又

$$\int_{0}^{\sqrt{t}}dx\int_{x^{2}}^{t}\sin y^{2}dy\underline{\text{交换积分次序}}\int_{0}^{t}dy\int_{0}^{\sqrt{y}}\sin y^{2}dy = \int_{0}^{t}\sqrt{y}\sin y^{2}dy,$$

$$\left( e^{- \frac{2}{\pi}t^{2}} - 1 \right)\arctan t^{\frac{3}{3}} \sim - \frac{2}{\pi}t^{2} \cdot t^{\frac{3}{2}} = - \frac{2}{\pi}t^{\frac{7}{2}}$$

所以

$$\lim_{t \rightarrow 0^{+}}\lim_{x \rightarrow + \infty}f(x,t) = \lim_{t \rightarrow 0^{+}}\frac{\int_{0}^{t}\sqrt{y}\sin y^{2}dy}{- \frac{2}{\pi}t^{\frac{7}{2}}} = \lim_{t \rightarrow 0^{+}}\frac{\sqrt{t}\sin t^{2}}{- \frac{7}{\pi}t^{\frac{5}{2}}} = - \frac{\pi}{7}$$

5.  证明

$$\begin{aligned}
 & \int_{a}^{b}|\varphi(x)|dx \leq \int_{a}^{b}\left\lbrack \frac{1}{2h}\int_{x - h}^{x + h}|f(t)|dt \right\rbrack dx = \frac{1}{2h}\int_{a}^{b}dx\int_{- h}^{h}|f(u + x)|du \\
 & \quad\quad = \frac{1}{2h}\int_{- h}^{h}du\int_{a}^{b}|f(u + x)|dx = \frac{1}{2h}\int_{- h}^{h}du\int_{a + u}^{b + u}|f(v)|dv \\
 & \quad\quad \leq \frac{1}{2h}\int_{- h}^{h}du\int_{a}^{b}|f(v)|dv = \int_{a}^{b}|f(x)|dx,(f(x)\text{在}\lbrack a,b\rbrack\text{之外等于}0)
\end{aligned}$$

6.  证明 记

则

$$\begin{matrix}
I = \int_{a}^{b}p(x)dx\int_{a}^{b}p(x)f(x)g(x)dx - \int_{a}^{b}p(x)f(x)dx\int_{a}^{b}p(x)g(x)dx \\
I = \int_{a}^{b}p(y)dy\int_{a}^{b}p(x)f(x)g(x)dx - \int_{a}^{b}p(x)f(x)dx\int_{a}^{b}p(y)g(y)dy \\
 = \int_{a}^{b}{\int_{a}^{b}p}(x)p(y)f(x)\lbrack g(x) - g(y)\rbrack dxdy
\end{matrix}$$

类似地，有

$$\begin{matrix}
I = \int_{a}^{b}p(x)dx\int_{a}^{b}p(y)f(y)g(y)dy - \int_{a}^{b}p(y)f(y)dy\int_{a}^{b}p(x)g(x)dx \\
 = \int_{a}^{b}{\int_{a}^{b}p}(x)p(y)f(y)\lbrack g(y) - g(x)\rbrack dxdy
\end{matrix}$$

① + ②，得

$$I = \frac{1}{2}\int_{a}^{b}{\int_{a}^{b}p}(x)p(y)\lbrack f(x) - f(y)\rbrack\lbrack g(x) - g(y)\rbrack dxdy$$

由于 $p(x)$ 非负， $f(x)$ 与 $g(x)$ 有相同的单调性，所以 $I \geq 0$ ，即原不等式成立.

7.  解 记 $F(x) = \frac{I(x)}{E(x)}$ ，其中 $I(x) = \int_{0}^{x}{\int_{0}^{x - u}e^{u^{3} + v^{3}}}\, du\, dv$ ， $E(x) = 2x^{- 4}e^{x^{3}}$ . 作积分变量替换 $s = u - v,t = u + v$ ，则 $J = \frac{\partial(u,v)}{\partial(s,t)} = \frac{1}{2}$ .

$$I(x) = \int_{0}^{x}dt\int_{- t}^{t}e^{\left( (t + s)/2 \right)^{3} + \left( (t - s)/2 \right)^{3}}ds = \int_{0}^{x}dt\int_{- t}^{t}e^{t^{3}/4 + 3ts^{2}/4}ds$$

由于 $x \rightarrow \infty$ 时， $I(x)$ 和 $E(x)$ 趋于 $\infty$ ，用洛必达法则有， $\lim_{x \rightarrow \infty}F(x) = \lim_{x \rightarrow \infty}\frac{I'(x)}{E'(x)}$ ，其中

$$I' = \int_{- x}^{x}e^{x^{3}/4 + 3xs^{2}/4}ds = e^{x^{3}/4}\int_{- x}^{x}e^{3xs^{2}/4}ds,\quad E' = (6x^{- 2} - 8x^{- 5})e^{x^{3}}$$

在积分 $I'$ 中做变量替换 $s = w/\sqrt{x}$ ，则 $ds = dw/\sqrt{x}$ ，有

$$I' = \frac{e^{x^{3}/4}}{\sqrt{x}}\int_{- x\sqrt{x}}^{x\sqrt{x}}e^{3w^{2}/4}dw = \frac{2e^{x^{3}/4}}{\sqrt{x}}\int_{0}^{x\sqrt{x}}e^{3w^{2}/4}dw$$

$$\lim_{x \rightarrow \infty}F(x) = \lim_{x \rightarrow \infty}\frac{I'}{E'} = \lim_{x \rightarrow \infty}\frac{2\int_{0}^{x\sqrt{x}}e^{3w^{2}/4}dw}{(6x^{- 3/2} - 8x^{- 9/2})e^{3x^{3}/4}} = \lim_{x \rightarrow \infty}\frac{3x^{1/2}e^{3x^{3}/4}}{\left\lbrack \frac{27}{2}x^{1/2} + 36x^{- 11/2} - 27x^{- 5/2} \right\rbrack e^{3x^{3}/4}} = \frac{2}{9}$$

8.  证明

$$\begin{matrix}
I = \iint_{D}^{}\sin\sqrt{(x^{2} + y^{2})^{3}}dxdy = \int_{0}^{2\pi}d\varphi\int_{0}^{1}\sin\rho^{3} \cdot \rho d\rho = 2\pi\int_{0}^{1}\sin\rho^{3} \cdot \rho d\rho \\
 = 2\pi\int_{0}^{1}\rho\left( \rho^{3} - \frac{\left( \rho^{3} \right)^{3}}{3!} + \frac{\left( \rho^{3} \right)^{5}}{5!} - \ldots \right)d\rho = 2\pi\int_{0}^{1}\left( \rho^{4} - \frac{\rho^{10}}{3!} + \frac{\rho^{16}}{5!} - \ldots \right)d\rho
\end{matrix}$$

被积函数是交错级数，由莱布尼茨准则有

$$2\pi\int_{0}^{1}\left( \rho^{4} - \frac{\rho^{10}}{3!} \right)d\rho \leq I \leq 2\pi\int_{0}^{1}\rho^{4}d\rho$$

由于 $2\pi\int_{0}^{1}\left( \rho^{4} - \frac{\rho^{10}}{3!} \right)d\rho = \frac{61}{165}\pi$ ， $2\pi\int_{0}^{1}\rho^{4}d\rho = \frac{2}{5}\pi$ ，故

$$\frac{61}{165}\pi \leq \iint_{D}^{}\sin\sqrt{\left( x^{2} + y^{2} \right)^{3}}dxdy \leq \frac{2}{5}\pi.$$

9.  证明 因为 $f(x,\varphi(x)) = 0$ ，则有

$$f^{2}(x,y) = \left\lbrack \int_{\varphi(x)}^{y}\frac{\partial f(x,y)}{\partial t}dt \right\rbrack \leq \lbrack y - \varphi(x)\rbrack\int_{\varphi(x)}^{y}\left( \frac{\partial f(x,t)}{\partial t} \right)^{2}dt\quad(\text{见}5.1\text{例}18)$$

$\varphi(x),\phi(x)$ 在 $\lbrack a,b\rbrack$ 上连续， $\exists K > 0$ ，使得 $\lbrack\phi(x) - \varphi(x)\rbrack^{2} \leq K$ ，从而在区域 $D$ 上有

$$f^{2}(x,y) \leq K^{1/2}\int_{\varphi(x)}^{\phi(x)}\left( \frac{\partial f(x,t)}{\partial t} \right)^{2}dt$$

$$\begin{matrix}
\iint_{D}^{}f^{2}(x,y)dxdy \leq K^{1/2}\iint_{D}^{}\left\lbrack \int_{\varphi(x)}^{\phi(x)}\left( \frac{\partial f(x,t)}{\partial t} \right)^{2}dt \right\rbrack dxdy \\
 = K^{1/2}\int_{a}^{b}dx\int_{\varphi(x)}^{\phi(x)}\left\lbrack \int_{\varphi(x)}^{\phi(x)}\left( \frac{\partial f(x,t)}{\partial t} \right)^{2}dt \right\rbrack dy \\
 = K^{1/2}\int_{a}^{b}\left\lbrack (\phi(x) - \varphi(x))\int_{\varphi(x)}^{\phi(x)}\left( \frac{\partial f(x,t)}{\partial t} \right)^{2}dt \right\rbrack dx \\
 = K\int_{a}^{b}dx\int_{\varphi(x)}^{\phi(x)}\left( \frac{\partial f(x,t)}{\partial t} \right)^{2}dt = K\iint_{D}^{}\left( \frac{\partial f}{\partial y} \right)^{2}dxdy
\end{matrix}$$

10. 证明 令 $I_{1} = \{ x \in \lbrack 0,1\rbrack|f(x) \geq 0\}$ ，以及 $I_{2} = \{ x \in \lbrack 0,1\rbrack|f(x) < 0\}$ . 记 $P = mI_{1},N = mI_{2}$ 分别表示 $I_{1}$ 和 $I_{2}$ 对应的区间长度，则 $P + N = 1$ . 若 $P = 0$ 或 $N = 0$ ，则不等式是显然的. 这里不妨设 $P > 0$ ，且 $N > 0$ . 考虑 $|f|$ 在 $I_{1}$ 和 $I_{2}$ 上的均值

$$\mu_{p} = \frac{1}{P}\int_{I_{1}}^{}f(x)dx,\mu_{n} = - \frac{1}{N}\int_{I_{2}}^{}f(x)dx$$

如果必要，以 $- f(x)$ 代替 $f(x)$ ，我们不妨假设 $\mu_{p} \geq \mu_{n}$ . 显然

$$\iint_{I_{1} \times I_{1}}^{}|f(x) + f(y)|dxdy = 2P^{2}\mu_{p},\iint_{I_{2} \times I_{2}}^{}|f(x) + f(y)|dxdy = 2N^{2}\mu_{n}$$

此外

$$\iint_{I_{1} \times I_{2}}^{}|f(x) + f(y)|dxdy \geq \left| \iint_{I_{1} \times I_{2}}^{}\lbrack f(x) + f(y)\rbrack dxdy \right| = |NP\mu_{p} - NP\mu_{n}| = NP(\mu_{p} - \mu_{n})$$

并且在 $I_{2} \times I_{1}$ 上同样的积分不等式成立. 这样, 题中左端的表达式大于或等于

$$\begin{aligned}
2P^{2}\mu_{p} + 2NP(\mu_{p} - \mu_{n}) + 2N^{2}\mu_{n} & = P(\mu_{p} - \mu_{n}) + (2N - 1)^{2}\mu_{n} + P\mu_{p} + N\mu_{n} \\
 & \geq P\mu_{p} + N\mu_{n} = \int_{0}^{1}|f(x)|dx
\end{aligned}$$

11. 证明 对 $\forall 0 \leq a,b \leq 1$ ，设 $I(a,b) = \iint_{\begin{matrix}
    0 \leq x \leq a \\
    0 \leq y \leq b
    \end{matrix}}^{}f(x,y)dxdy$

不妨设 $a \geq b$ ，记 $D_{1}:a - b \leq x \leq a,0 \leq y \leq b$ ，如附图 2.8 所示，则由题设有

$$I(a,b) = I(a - b,b) + \iint_{D_{1}}^{}f(x,y)dxdy = I(a - b,b)$$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId179.jpg){width="3.486111111111111in" height="3.5972222222222223in"}

记 $a_{1} = a - b,b_{1} = b$ ，则 $I(a,b) = I(a_{1},b_{1})$ ，如此下去得

附图2.8

$$I(a,b) = I\left( a_{1},b_{1} \right) = I\left( a_{2},b_{2} \right) = \ldots = I\left( a_{n},b_{n} \right)$$

其中，当 $a_{n} \geq b_{n}$ 时， $a_{n + 1} = a_{n} - b_{n},b_{n + 1} = b_{n}$ ；当 $a_{n} < b_{n}$ 时， $a_{n + 1} = a_{n},b_{n + 1} = b_{n} - a_{n}$ .

因此 $\lim_{n \rightarrow \infty}a_{n} = 0,\lim_{n \rightarrow \infty}b_{n} = 0$

$$I(a,b) = \lim_{n \rightarrow \infty}\left( a_{n},b_{n} \right) = I(0,0) = \iint_{D(0,0)}^{}f(x,y)dxdy = 0$$
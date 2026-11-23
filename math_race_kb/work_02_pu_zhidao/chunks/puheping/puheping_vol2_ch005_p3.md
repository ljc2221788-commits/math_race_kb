chars=11654 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=3/14
若 $a_{0} = x > 1 + \sqrt{1 - y^{2}}$ ，则 $a_{n} > 1 + \sqrt{1 - y^{2}}$ 。这表明该数列不可能收敛（否则它应该收敛到 $r_{0}$ ）。若 $0 \leq x < 1 - \sqrt{1 - y^{2}}$ ，此时该数列单调增加地收敛到 $1 - \sqrt{1 - y^{2}}$ 。

综上所述，D 是（附图 2.1）所示的区域，其面积为 $4 + \pi$

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId153.jpg){width="4.402777777777778in" height="2.9027777777777777in"}

27. 证明 方法1 先求两数列的界. 因为

$$a_{n} \geq \int_{0}^{1}xdx = \frac{1}{2},b_{n} \leq \int_{0}^{1}xdx = \frac{1}{2},n = 2,3,4,\ldots$$

附图 2.1

利用上述结果，进一步有

$$a_{n + 1} = \int_{0}^{1}\max\left( b_{n},x \right)dx = \int_{0}^{\frac{1}{2}}\max\left( b_{n},x \right)dx + \int_{\frac{1}{2}}^{1}\max\left( b_{n},x \right)dx \leq \int_{0}^{\frac{1}{2}}\frac{1}{2}dx + \int_{\frac{1}{2}}^{1}xdx = \frac{5}{8},n = 2,3,4,\ldots$$

$$b_{n + 1} = \int_{0}^{1}\min\left( a_{n},x \right)dx = \int_{0}^{\frac{1}{2}}\min\left( a_{n},x \right)dx + \int_{\frac{1}{2}}^{1}\min\left( a_{n},x \right)dx \geq \int_{0}^{\frac{1}{2}}xdx + \int_{\frac{1}{2}}^{1}\frac{1}{2}dx = \frac{3}{8},n = 2,3,4,\ldots$$

所以

$$\frac{1}{2} \leq a_{n} \leq \frac{5}{8},\frac{3}{8} \leq b_{n} \leq \frac{1}{2},n = 3,4,5,\ldots$$

又

$$a_{n + 1} = \int_{0}^{b_{n}}\max\left( b_{n},x \right)dx + \int_{b_{n}}^{1}\max\left( b_{n},x \right)dx = \int_{0}^{b_{n}}b_{n}dx + \int_{b_{n}}^{1}xdx = \frac{1}{2} + \frac{b_{n}^{2}}{2},n = 3,4,5,\ldots$$

$$b_{n + 1} = \int_{0}^{a_{n}}\min(a_{n},x)dx + \int_{a_{n}}^{1}\min(a_{n},x)dx = \int_{0}^{a_{n}}xdx + \int_{a_{n}}^{1}a_{n}dx = a_{n} - \frac{a_{n}^{2}}{2},n = 3,4,5,\ldots$$

即有

$$2a_{n + 1} = 1 + b_{n}^{2},2b_{n + 1} = 2a_{n} - a_{n}^{2},n = 3,4,5,\ldots$$

于是，当 $n = 4,5,6,\cdots$ 时，有

$$a_{n + 2} - a_{n + 1} = \frac{1}{2}(b_{n + 1}^{2} - b_{n}^{2}),\quad b_{n + 1} - b_{n} = \frac{1}{2}(a_{n} - a_{n - 1})\lbrack 2 - (a_{n} + a_{n - 1})\rbrack$$

从而

$$a_{n + 2} - a_{n + 1} = \frac{1}{2}\left( b_{n + 1} + b_{n} \right)\left( b_{n + 2} - b_{n} \right) = \frac{1}{4}\left( b_{n + 1} + b_{n} \right)\left( a_{n} - a_{n - 1} \right)\left\lbrack 2 - \left( a_{n} + a_{n - 1} \right) \right\rbrack$$

由 $\frac{1}{2} \leq a_{n} \leq \frac{5}{8},\quad\frac{3}{8} \leq b_{n} \leq \frac{1}{2},\quad n = 3,4,5,\cdots$ 知，

$$\frac{3}{4} \leq b_{n + 1} + b_{n} \leq 1,\frac{3}{4} \leq 2 - (a_{n} + a_{n - 1}) \leq 1$$

因此

$$\mid a_{n + 2} - a_{n + 1} \mid \leq \frac{1}{4} \mid a_{n} - a_{n - 1} \mid ,n = 4,5,6,\ldots$$

反复利用上式可得

$$\left| a_{2m} - a_{2m - 1} \right| \leq \frac{1}{4^{m - 2}}\left| a_{4} - a_{3} \right|,\left| a_{2m + 1} - a_{2m} \right| \leq \frac{1}{4^{m - 2}}\left| a_{5} - a_{4} \right|,\quad m = 3,4,5,\ldots$$

当记 $A = \max\{|a_{5} - a_{4}|,|a_{4} - a_{3}|\},k = \left\lbrack \frac{n}{2} \right\rbrack - 2$ 时，则有 $|a_{n} - a_{n - 1}| \leq \frac{A}{4^{k}},n = 6,7,8,\cdots$ 。则级数 $\sum_{n = 6}^{\infty}(a_{n} - a_{n - 1})$ 绝对收敛，其部分和 $S_{n} = \sum_{k = 6}^{n}(a_{k} - a_{k - 1}) = a_{n} - a_{5}$ 有极限，所以 $\lim_{n \rightarrow \infty}a_{n}$ 存在。再由 $2b_{n + 1} = 2a_{n} - a_{n}^{2}$ ，可得 $\lim_{n \rightarrow \infty}b_{n}$ 也存在。

记 $\lim_{n \rightarrow \infty}a_{n} = a$ ， $\lim_{n \rightarrow \infty}b_{n} = b$ .在式 $2a_{n + 1} = 1 + b_{n}^{2}$ ， $2b_{n + 1} = 2a_{n} - a_{n}^{2}$ 两边取 $n \rightarrow \infty$ 时的极限，得

$$2a = 1 + b^{2},2b = 2a - a^{2}$$

由以上两式得 $2b = (1 + b^{2}) - a^{2}$ ，即有

$$0 = (1 - 2b + b^{2}) - a^{2} = (1 - b)^{2} - a^{2} = \lbrack(1 - b) + a\rbrack\lbrack(1 - b) - a\rbrack$$

又由于 $a \geq \frac{1}{2}$ 且 $b \leq \frac{1}{2}$ ，故 $(1 - b) + a \geq 1$ ，于是 $(1 - b) - a = 0$ ，即 $b = 1 - a$ .

从而 $a = 2 - \sqrt{2}$ ，且 $b = 1 - (2 - \sqrt{2}) = \sqrt{2} - 1$ ，所以 $\lim_{n \rightarrow \infty}a_{n} = 2 - \sqrt{2},\lim_{n \rightarrow \infty}b_{n} = \sqrt{2} - 1.$

方法2

$$\begin{aligned}
\left| a_{n} - (2 - \sqrt{2}) \right| & = \left| \frac{1}{2}b_{n - 1}^{2} + \frac{1}{2} - 2 + \sqrt{2} \right| = \frac{1}{2}\left| b_{n - 1}^{2} - (3 - 2\sqrt{2}) \right| = \frac{1}{2}\left| b_{n - 1} - (\sqrt{2} - 1) \right|\left| b_{n - 1} + \sqrt{2} - 1 \right| \\
 & \left| b_{n - 1} - (\sqrt{2} - 1) \right| = \left| \frac{1}{2}a_{n - 1}^{2} + a_{n - 1} - (\sqrt{2} - 1) \right| = \left| - \frac{1}{2}(a_{n - 1}^{2} - 2) + (a_{n - 1} - \sqrt{2}) \right| \\
 & = \frac{1}{2}\left| (a_{n - 1} - \sqrt{2})(a_{n - 1} - (2 - \sqrt{2})) \right| = \frac{1}{2}\left| a_{n - 1} - \sqrt{2} \right|\left| a_{n - 1} - (2 - \sqrt{2}) \right|
\end{aligned}$$

所以

$$\begin{matrix}
\left| a_{n} - (2 - \sqrt{2}) \right| = \frac{\left| b_{n - 1} + \sqrt{2} - 1 \right|\left| a_{n - 1} - \sqrt{2} \right|}{4}\left| a_{n - 1} - (2 - \sqrt{2}) \right| \\
 \leq \frac{\left( \sqrt{2} - \frac{1}{2} \right)^{2}}{4}\left| a_{n - 1} - (2 - \sqrt{2}) \right|\quad\left( \because\frac{1}{2} \leq a_{n} \leq \frac{5}{8},\frac{3}{8} \leq b_{n} \leq \frac{1}{2} \right) \\
 \leq \ldots \leq \frac{\left( \sqrt{2} - \frac{1}{2} \right)^{2(n - 3)}}{4^{n - 3}}\left| a_{3} - (2 - \sqrt{2}) \right| \rightarrow 0(n \rightarrow \infty)
\end{matrix}$$

28. 解 设吸收层的厚度为 d 厘米，将 d 等分为 n 小段，每小段厚度为 $\frac{d}{n}$ 厘米。含 $CO_{2}$ 8% 的空气经过第一段吸收层后，所吸收的 $CO_{2}$ 量约为 $k \cdot 8\% \cdot \frac{d}{n}$ （k 为比例系数），空气中的 $CO_{2}$ 含量约为

$$x_{1} = 8\% - k \cdot 8\% \cdot \frac{d}{n} = 8\%\left( 1 - k \cdot \frac{d}{n} \right)$$

经过第二段吸收层后，空气中的 $CO_{2}$ 含量约为

$$x_{2} = x_{1} - k \cdot x_{1} \cdot \frac{d}{n} = 8\%\left( 1 - k \cdot \frac{d}{n} \right)^{2}$$

以此类推，通过第 $n$ 小段吸收层后，空气中的 ${CO}_{2}$ 含量约为 $x_{n} = 8\%\left( 1 - k \cdot \frac{d}{n} \right)^{n}$ ，取 $n \rightarrow \infty$ ，得出口处空气中的 ${CO}_{2}$ 含量为

$$a = \lim_{n \rightarrow \infty}x_{n} = \lim_{n \rightarrow \infty}8\%\left( 1 - k \cdot \frac{d}{n} \right)^{n} = 8\% e^{- kd}$$

已知 $d = 10cm$ 时， $a = 2\%$ ，即 $2\% = 8\% e^{- 10k} \Rightarrow k = \frac{\ln 2}{5}$ ， $a = 8\% e^{- \frac{d\ln 2}{5}}$

（1）当 $d = 30cm$ 时， $a = 8\% e^{- \frac{\ln 2}{5} \cdot 30} = 0.125\%$

（2）要使 $a = 1\%$ ，即 $1\% = 8\% e^{- \frac{\ln 2}{5}} \Rightarrow d = 15cm$

29. 证明 设 $f_{n}(x) = x^{n} + x^{n - 1} + \cdots + x^{2} + x - 1$ ，显然 $f_{n}(x)$ 在 \[0,1\] 连续， $f_{n}(0) = - 1$ ， $f_{n}(1) = n - 1 > 0$ ，故 $f_{n}(x)$ 在 (0,1) 内有零点.

对 $\forall x_{1} < x_{2},x_{1},x_{2} \in (0,1)$ ，由于

$$f_{n}\left( x_{2} \right) - f_{n}\left( x_{1} \right) = \left( x_{2}^{n} - x_{1}^{n} \right) + \left( x_{2}^{n - 1} - x_{1}^{n - 1} \right) + \ldots + \left( x_{2}^{2} - x_{1}^{2} \right) + \left( x_{2} - x_{1} \right) > 0$$

故 $f_{n}(x)$ 在(0,1)单调增加，方程 $f_{n}(x) = 0$ 在(0,1)内有唯一实根.

设 $x_{n}$ 是方程 $f_{n}(x) = 0$ 在 $(0,1)$ 内的唯一实根，由

$$x_{n}^{n} + x_{n}^{n - 1} + \ldots + x_{n} = 1,\quad x_{n - 1}^{n - 1} + x_{n - 1}^{n - 2} + \ldots + x_{n - 1} = 1$$

易知 $0 < x_{n} < x_{n - 1} < 1$ ，即数列 $\{ x_{n}\}$ 单调递减且有下界，所以 $\lim_{n \rightarrow \infty}x_{n}$ 存在，记为 $a$ ，其中 $0 \leq a < 1$ .而

$$x_{n}^{n} + x_{n}^{n - 1} + \ldots + x_{n} = 1,\text{即}\frac{x_{n}(1 - x_{n}^{n})}{1 - x_{n}} = 1$$

因为 $0 < x_{n} < x_{2} < 1$ ，所以 $\lim_{n \rightarrow \infty}x_{n}^{n} = 0$ ，于是 $\frac{a}{1 - a} = 1$ ，解得： $a = \frac{1}{2}$ ，即 $\lim_{n \rightarrow \infty}x_{n} = \frac{1}{2}$ .

30. 证明 对任何实数 $x$ 都有

因此

$$\begin{matrix}
f(x)f(1) = f(\sqrt{x^{2} + 1^{2}}) = f( - x)f(1) \\
f(x) = f( - x) = f(|x|)
\end{matrix}$$

现用数学归纳法证明 $f(\sqrt{n}x) = \lbrack f(x)\rbrack^{n}$ 对任何正整数 n 都成立.

当 $n = 1$ 时结论显然成立. 假定 $n = k$ 时结论成立, 当 $n = k + 1$ 时, 有

$$\begin{matrix}
f(\sqrt{k + 1}x) = f(\sqrt{k + 1}|x|) = f(\sqrt{(\sqrt{k}x)^{2} + x^{2}}) = f(\sqrt{k}x)f(x) \\
 = \lbrack f(x)\rbrack^{k}f(x) = \lbrack f(x)\rbrack^{k + 1}
\end{matrix}$$

即结论成立.

设 $p,q$ 是整数，其中 $q \neq 0$ ，则

$$f(p) = f(|p|) = f\left( \sqrt{p^{2}} \cdot 1 \right) = \lbrack f(1)\rbrack^{p^{2}} = 2^{p^{2}}$$

$$f(|p|) = f\left( \sqrt{q^{2}}\left| \frac{p}{q} \right| \right) = \left\lbrack f\left( \left| \frac{p}{q} \right| \right) \right\rbrack^{q^{2}}$$

由此两式可得

$$\left\lbrack f\left( \left| \frac{p}{q} \right| \right) \right\rbrack^{q^{2}} = 2^{p^{2}},\text{即}f\left( \frac{p}{q} \right) = f\left( \left| \frac{p}{q} \right| \right) = 2^{\left( \frac{p}{q} \right)^{2}}$$

则结论对于任何有理数成立.

对于任何无理数 $x$ ，可取有理数列 $r_{n} \rightarrow x$ 。再由函数的连续性可得

$$f(x) = \lim_{n \rightarrow \infty}f\left( r_{n} \right) = \lim_{n \rightarrow \infty}2^{r_{n}^{2}} = 2^{x^{2}}$$

31. 证明 当 $e \leq a < b$ 时，可证明

$$a^{b} > b^{a}$$

由 $u_{n + 1} = \log_{u_{n}}x$ 可以推出

$$x = \left( u_{0} \right)^{u_{1}} = \left( u_{1} \right)^{u_{2}} = \left( u_{2} \right)^{u_{3}} = \ldots$$

由此得到递推公式

$$u_{n + 1} = (u_{n}\ln u_{n - 1})/\ln u_{n}$$

当 $x > e^{e}$ 时可以证明

$$e < u_{2n} < u_{2n + 2} < u_{2n + 1} < u_{2n - 1},n = 1,2,\ldots$$

事实上， $u_{1} = \ln x > u_{0}$ ，则 $\ln u_{1} > \ln u_{0}$ 。由③式可推知 $u_{2} < u_{1}$ 。再由 $u_{1} > u_{0}$ 以及②式，①式可推出 $(u_{1})^{u_{2}} = (u_{0})^{u_{1}} > (u_{1})^{u_{0}}$ ，从而 $u_{2} > u_{0}$ 。再由 $u_{2} > u_{0}$ 以及 $u_{3} = (u_{2}\ln u_{0})/\ln u_{2}$ 可推出 $u_{3} > u_{2}$ 。又由 $u_{2} < u_{1}$ 以及②式，①式可推出 $(u_{2})^{u_{3}} = (u_{1})^{u_{2}} < (u_{2})^{u_{1}}$ ，从而 $u_{3} < u_{1}$ 。

用数学归纳法，同理可证不等式④成立.

由单调有界原理可知，分别存在极限 $\lim_{n \rightarrow \infty}u_{2n} = a$ 和 $\lim_{n \rightarrow \infty}u_{2n + 1} = b$ ，且 $e < a \leq b$ 。因此

$$a^{b} = \lim_{n \rightarrow \infty}(u_{2n})^{u_{2n + 1}} = x = \lim_{n \rightarrow \infty}(u_{2n - 1})^{u_{2n}} = b^{a}$$

则有 a=b。这说明 $\lim_{n \rightarrow \infty}u_{n}$ 存在，设为 $g(x)$ ，则有 $g(x) > e$ ， $\lbrack g(x)\rbrack^{g(x)} = x$ 。

令 $y = g(x)$ ，当 y \> e 时，函数 $y^{y}$ 是连续严格单调增加的函数，其反函数 $g(x)$ 也是连续的.

32. 证明 对于 $x \neq 0$ ，有

$$f(x) = \frac{f(2x^{2} - 1)}{2x} = - \frac{f(2x^{2} - 1)}{- 2x} = - f( - x)$$

对 x=1 ，有 $f(1) = f(2 \cdot 1^{2} - 1) = 2f(1) \Rightarrow f(1) = 0$ 。从而 $f( - 1) = 0$

(以下推导不妨认为是在分母不为零的情况下进行的)

对于 $\forall\theta \in (0,2\pi)$ ，有

$$f(\cos 2\theta) = f(2\cos^{2}\theta - 1) = 2\cos\theta f(\cos\theta)$$

由此推出 $f(\cos\theta) = 0$ 的充要条件是 $f(\cos 2\theta) = 0$ . 事实上，必要性是显然的；对于充分性需用到 $f( \pm 1) = f(0) = 0$ .

在等式 $f(\cos 2\theta) = 2\cos\theta f(\cos\theta)$ 两端同时乘以 $\sin\theta$ ，变形得

$$\frac{f(\cos 2\theta)}{\sin 2\theta} = \frac{f(\cos\theta)}{\sin\theta}$$

再由

$$f( - \cos 2\theta) = f(2\sin^{2}\theta - 1) = 2\sin\theta f(\sin\theta),\text{及}f( - x) = - f(x)$$

可得

$$- 2\cos\theta f(\cos\theta) = - f(\cos 2\theta) = f( - \cos 2\theta) = 2\sin\theta f(\sin\theta)$$

即

$$- \cos\theta f(\cos\theta) = \sin\theta f(\sin\theta) \Rightarrow \frac{f(\cos\theta)}{\sin\theta} = - \frac{f(\sin\theta)}{\cos\theta}$$

于是

$$\frac{f(\cos 2\theta)}{\sin 2\theta} = - \frac{f(\sin 2\theta)}{\cos 2\theta}$$

将①式代入③式，再由②式可得 $\frac{f(\sin\theta)}{\cos\theta} = \frac{f(\sin 2\theta)}{\cos 2\theta}$

因此对于任何实数 t，以及正整数 n 都有 $\frac{f(\sin t)}{\cos t} = \frac{f(\sin(t/2^{n}))}{\cos(t/2^{n})}$

令 $n \rightarrow \infty$ 得到

$$\frac{f(\sin t)}{\cos t} = \lim_{n \rightarrow \infty}\frac{f(\sin(t/2^{n}))}{\cos(t/2^{n})} = \frac{f(0)}{1} = 0$$

从而对于所有的 t， $f(\sin t) = 0$ ．因此结论成立.

33. 证明 反证法. 如果结论不成立，则连续函数 $F(x) = f(x) - g(x)$ 在 $\lbrack a,b\rbrack$ 上恒不为零. 于是 $F(x)$ 恒大于零或恒小于零. 不妨设恒有 $F(x) > 0$ ，则它在 $\lbrack a,b\rbrack$ 上的最小值 $m > 0$ . 由

$$f(x_{n + 1}) = g(x_{n}) = g(x_{n}) - f(x_{n}) + g(x_{n - 1})$$

继续递推得到

$$f\left( x_{n + 1} \right) = g\left( x_{n} \right) = \left\lbrack g\left( x_{n} \right) - f\left( x_{n} \right) \right\rbrack + \left\lbrack g\left( x_{n - 1} \right) - f\left( x_{n - 1} \right) \right\rbrack + \ldots + \left\lbrack g\left( x_{2} \right) - f\left( x_{2} \right) \right\rbrack + g\left( x_{1} \right)$$

因此

$$\begin{aligned}
g(x_{1}) - f(x_{n + 1}) & = \left\lbrack f(x_{n}) - g(x_{n}) \right\rbrack + \left\lbrack f(x_{n - 1}) - g(x_{n - 1}) \right\rbrack + \ldots + \left\lbrack f(x_{2}) - g(x_{2}) \right\rbrack \\
 & = F(x_{n}) + F(x_{n - 1}) + \ldots + F(x_{2}) \geq (n - 1)m
\end{aligned}$$

可推出 $\lim_{n \rightarrow \infty}f(x_{n}) = \infty$ ，这与 $f(x)$ 在 $\lbrack a,b\rbrack$ 上有界矛盾.

34. 证明 $\forall x_{1},x_{2} \in \lbrack 0,1\rbrack$ ，若 $f(x_{1}) = f(x_{2})$ ，则由 $f\lbrack f(x)\rbrack = x$ 知
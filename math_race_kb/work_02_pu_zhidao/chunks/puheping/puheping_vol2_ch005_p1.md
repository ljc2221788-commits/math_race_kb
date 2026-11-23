chars=11665 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 附录B 各章综合题解答 | part=1/14
<!-- src_book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | volume=vol2 | chapter=# 附录B 各章综合题解答 -->
# 附录B 各章综合题解答

## 综合题1

1.  解 记 $y_{1} = \sqrt[3]{x + \sqrt{1 + x^{2}}}$ , $y_{2} = \sqrt[3]{x - \sqrt{1 + x^{2}}}$ ，则有 $y = y_{1} + y_{2}$ ，且

$$y\lbrack y_{1}^{2} - y_{1}y_{2} + y_{2}^{2}\rbrack = y_{1}^{3} + y_{2}^{3}$$

因为 $y_{1}^{3} + y_{2}^{3} = 2x$ ， $y_{1}^{2} - y_{1}y_{2} + y_{2}^{2} = (y_{1} + y_{2})^{2} - 3y_{1}y_{2} = y^{2} - 3\sqrt[3]{- 1} = y^{2} + 3$ ，所以等式（\*）化为 $y(y^{2} + 3) = 2x$ ，即 $x = \frac{1}{2}y(y^{2} + 3)$ ，故反函数为 $y = \frac{1}{2}x(x^{2} + 3)$ .

2.  证明 由所给不等式易得 $f(2x) \leq 2f(x) - f(0)$ ，即 $f(2x) \leq f(0) - 2\lbrack f(0) - f(x)\rbrack$ .

若存在 $f(x_{0}) < f(0)$ ，则

$$f(2x_{0}) \leq f(0) - 2\lbrack f(0) - f(x_{0})\rbrack$$

类推有

$$f(2^{n}x_{0}) \leq f(0) - 2^{n}\lbrack f(0) - f(x_{0})\rbrack$$

由于 $f(0) - f(x_{0}) > 0$ ，所以一定存在充分大的 $n$ ，使 $f(2^{n}x_{0}) < 0$ ，矛盾．所以只能 $\forall x \in \mathbf{R},f(x) \geq f(0) = c$ ：

另一方面， $f(x) + f( - x) \leq 2f(0) = 2c$ ，而 $f(x) \geq c,f( - x) \geq c$ ，因此只可能有 $f(x) = c$

3.  解 设 $f(x) = ax^{2} + bx + c$ 为所求多项式，则 $f(x) = a(x - \alpha)(x - \beta)$ ，其中 $0 < \alpha,\beta < 1,\alpha \neq \beta$ ，于是 $f(0)f(1) = a^{2}\alpha\beta(1 - \alpha)(1 - \beta)$ .

而函数 $g(x) = x(1 - x)$ 在区间 $(0,1)$ 上的最大值是 $\frac{1}{4}$ ，当且仅当 $x = \frac{1}{2}$ 时取到这个最大值，这样由于 $\alpha \neq \beta$ ，所以有 $\alpha(1 - \alpha)\beta(1 - \beta) < \frac{1}{16}$ ，于是 $0 < f(0)f(1) < \frac{a^{2}}{16}$ .

由于 $a$ 、 $b$ 、 $c$ 均是整数，从而 $f(0)f(1) \geq 1$ ，即 $a^{2} > 16$ ，从而 $a$ 的最小正整数值为 5，再由 $b = - a(\alpha + \beta) < 0$ ， $c = a\alpha\beta > 0$ 及 $b^{2} - 4ac > 0$ ，可取 $b = - 5$ ， $c = 1$ ，这样 $ax^{2} + bx + c = 5x^{2} - 5x + 1$ 满足所要求的全部条件.

4.  解 选择直角坐标系使 $y$ 轴垂直于地面，大炮位于原点。飞机坐标为 $(u,h),u \geq 0$ 。当大炮在 $t = 0$ 时发射，炮弹初速度为 $V$ ，仰角为 $\alpha$ 。炮弹在 $t$ 时的位置是

$$x = Vt\cos\alpha,\quad y = Vt\sin\alpha - \frac{1}{2}gt^{2}$$

因为炮弹击中飞机，对某个 t 与 a 有

$$u = Vt\cos a,\quad h = Vt\sin a - \frac{1}{2}gt^{2}$$

因此

$$u^{2} + (h + (1/2)gt^{2})^{2} = V^{2}t^{2}$$

所以

$$\frac{1}{4}g^{2}t^{4} + (gh - V^{2})t^{2} + h^{2} + u^{2} = 0$$

为使②式有实根 t，一定有 $(gh - V^{2})^{2} \geq g^{2}(h^{2} + u^{2})$ ，因此

$$g^{2}u^{2} \leq V^{2}(V^{2} - 2gh),\text{必有}V^{2} \geq 2gh\text{与}u \leq \frac{V}{g}\sqrt{V^{2} - 2gh}$$

这就证明了，当飞机被击中时大炮与飞机水平距离不超过 $(V/g)\sqrt{V^{2} - 2gh}$

5.  证明 必要性: $\forall x,\left| \sum_{k = 1}^{n}a_{k}\sin kx \right| \leq |\sin x|$ .

当 $x \neq 0$ 时， $\left| \sum_{k = 1}^{n}a_{k}\frac{\sin kx}{x} \right| \leq \left| \frac{\sin x}{x} \right|$ ，从而 $\lim_{x \rightarrow 0}\left| \sum_{k = 1}^{n}a_{k}\frac{\sin kx}{x} \right| \leq \lim_{x \rightarrow 0}\left| \frac{\sin x}{x} \right|$ ，即有 $\left| \sum_{k = 1}^{n}a_{k}k \right| \leq 1$ ，所以 $\sum_{k = 1}^{n}a_{k}k \leq 1$ 。

充分性：可证 $|\sin kx| \leq k|\sin x|$ .

当 $k = 2$ 时， $|\sin 2x| = |2\sin x\cos x| \leq 2|\sin x|$ ；

当 $k = n$ 时， $|\sin nx| \leq n|\sin x|$ ，则

$$\left| \sin(n + 1)x \right| = \left| \sin nx\cos x + \cos nx\sin x \right| \leq \left| \sin nx \right| + \left| \sin x \right| \leq (n + 1)|\sin x|$$

若 $\sum_{k = 1}^{n}ka_{k} \leq 1$ ，则 $\left| \sum_{k = 1}^{n}a_{k}\sin kx \right| \leq \sum_{k = 1}^{n}a_{k}|\sin kx| \leq \sum_{k = 1}^{n}a_{k}k|\sin x| \leq |\sin x|$ .

6.  解 存在. 记 $(2 + \sqrt{2})^{n}$ 展开式中所有值为整数的项之和为 $A_{n}$ , 剩余所有项之和为 $B_{n}$ , 于是

$$(2 + \sqrt{2})^{n} = A_{n} + B_{n}$$

因为 $0 < (2 - \sqrt{2})^{n} = A_{n} - B_{n}$ ，故

$$A_{n} > B_{n} > 0$$

又 $0 < 2 - \sqrt{2} < 1$ ，故 $\lim_{n \rightarrow \infty}(A_{n} - B_{n}) = \lim_{n \rightarrow \infty}(2 - \sqrt{2})^{n} = 0.$

由极限的定义知，对于 $\varepsilon = 10^{- 2014}$ ，必存在自然数 N，当 n\>N 时，有

$$A_{n} - B_{n} < 10^{- 2014}$$

因为 $A_{n}$ 为整数，考虑到①，②两式就有

$$\lbrack B_{n}\rbrack = A_{n} - 1\text{(符号[ ]表示取整运算)}$$

于是，当 $n > N$ 时，有

$$\begin{aligned}
 & (2 + \sqrt{2})^{n}\text{的小数部分的值} = (A_{n} + B_{n}) - \lbrack A_{n} + B_{n}\rbrack = B_{n} - \lbrack B_{n}\rbrack \\
 & \quad\quad = B_{n} - (A_{n} - 1) = 1 - (A_{n} - B_{n}) > 1 - 10^{- 2014} = 0.\underset{2014\text{个}9}{\underbrace{99\cdots 9}}
\end{aligned}$$

7.  解 设 $a_{1} = \cos\frac{\theta}{2}$ ，其中 $\theta = \frac{\pi}{2}$ 。则

$$a_{2} = \sqrt{\frac{1 + \cos\frac{\theta}{2}}{2}} = \cos\frac{\theta}{2^{2}},\ldots,a_{n} = \sqrt{\frac{1 + \cos\frac{\theta}{2^{n - 1}}}{2}} = \cos\frac{\theta}{2^{n}}$$

于是

$$\lim_{n \rightarrow \infty}a_{1}a_{2}\ldots a_{n} = \lim_{n \rightarrow \infty}\cos\frac{\theta}{2}\cos\frac{\theta}{4}\ldots\cos\frac{\theta}{2^{n}} = \lim_{n \rightarrow \infty}\frac{\cos\frac{\theta}{2}\cos\frac{\theta}{4}\cdots\cos\frac{\theta}{2^{n}} \cdot \sin\frac{\theta}{2^{n}}}{\sin\frac{\theta}{2^{n}}} = \lim_{n \rightarrow \infty}\frac{\frac{1}{2^{n}}\sin\theta}{\sin\frac{\theta}{2^{n}}} = \frac{\sin\theta}{\theta} = \frac{2}{\pi}$$

8.  解 因为 $\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k} = (1 - 1)^{n} = 0$ ，所以

$$\begin{aligned}
\lim_{x \rightarrow \infty}\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}\sqrt{x^{2} + k} & = \lim_{x \rightarrow \infty}\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}(\sqrt{x^{2} + k} - |x|) \\
 & = \lim_{x \rightarrow \infty}\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}\frac{k}{\sqrt{x^{2} + k} + |x|} = 0
\end{aligned}$$

9.  解 由施笃兹公式有

$$\begin{matrix}
\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}\frac{\sum_{k = 0}^{n}\ln C_{n}^{k} - \sum_{k = 0}^{n - 1}\ln C_{n - 1}^{k}}{n^{2} - (n - 1)^{2}} = \lim_{n \rightarrow \infty}\frac{\sum_{k = 0}^{n - 1}\ln\left( C_{n}^{k}/C_{n - 1}^{k} \right)}{2n - 1} = \lim_{n \rightarrow \infty}\frac{\sum_{k = 0}^{n - 1}\ln\frac{n}{n - k}}{2n - 1} \\
 = \lim_{n \rightarrow \infty}\frac{n\ln n - \sum_{k = 1}^{n}\ln k}{2n - 1} = \lim_{n \rightarrow \infty}\frac{\left( n\ln n - \sum_{k = 1}^{n}\ln k \right) - \left( (n - 1)\ln(n - 1) - \sum_{k = 1}^{n - 1}\ln k \right)}{(2n - 1) - (2n - 3)} \\
 = \lim_{n \rightarrow \infty}\frac{\ln(1 + 1/n)^{n}}{2} = \frac{1}{2}
\end{matrix}$$

10. 证明 作辅助函数 $f(x) = \ln(1 + x) - x,x > 0$ ，则

$$f'(x) = \frac{1}{1 + x} - 1 = - \frac{x}{1 + x} < 0$$

因此， $f(x)$ 在区间 x \> 0 内严格单调下降.

又 $f(0) = 0$ ，故当 x\>0 时，总有 $f(0) < 0$ ，即 $\ln(1 + x) < x$

上面的结论说明当 $x_{1} > 0$ 时，数列 $x_{n + 1} = \ln(1 + x_{n})$ 是单调递减的，且以零为下界.因此 $\{ x_{n}\}$ 必收敛，记该极限为 $A$ ，那么一定有 $A \geq 0$ .在 $x_{n + 1} = \ln(1 + x_{n})$ 中令 $n \rightarrow + \infty$ ，则得到 $A = \ln(1 + A)$ ，因此 $A = 0$

用施笃兹公式，有

$$\lim_{n \rightarrow \infty}\frac{x_{n}}{\frac{1}{n}} = \lim_{n \rightarrow \infty}\frac{n}{\frac{1}{x_{n}}} = \lim_{n \rightarrow \infty}\frac{n + 1 - n}{\frac{1}{x_{n + 1}} - \frac{1}{x_{n}}} = \lim_{n \rightarrow \infty}\frac{x_{n + 1}x_{n}}{x_{n} - x_{n + 1}} = \lim_{n \rightarrow \infty}\frac{x_{n}\ln(1 + x_{n})}{x_{n} - \ln(1 + x_{n})} = 2$$

因此 $x_{n} \sim \frac{2}{n},(n \rightarrow + \infty)$

11. 证明 方法 1 任给 $\varepsilon > 0$ ，则存在自然数 $N$ ，使 $n > N$ 时，有 $|x_{n} - x_{n - 2}| < \frac{\varepsilon}{2}$ 。由于

于是

$$\begin{aligned}
x_{n} - x_{n - 1} & = \left\lbrack \left( x_{n} - x_{n - 2} \right) - \left( x_{n - 1} - x_{n - 3} \right) \right\rbrack + \left\lbrack \left( x_{n - 2} - x_{n - 4} \right) - \left( x_{n - 3} - x_{n - 5} \right) \right\rbrack + \ldots \\
 & + \left\lbrack \left( x_{N + 1} - x_{N - 1} \right) - \left( x_{N} - x_{N - 1} \right) \right\rbrack \\
 & |x_{n} - x_{n - 1}| \leq (n - N)\frac{\varepsilon}{2} + |x_{N} - x_{N - 1}|
\end{aligned}$$

令 $n \rightarrow \infty$ ，则有 $\frac{|x_{n} - x_{n - 1}|}{n} \rightarrow 0$ ，从而得证

方法 2 用施笃兹公式直接可得.

12. 解 不难推出， $\prod_{k = 1}^{n}\left( 1 + \frac{1}{a_{k}} \right) = \prod_{k = 1}^{n}\frac{a_{k + 1}}{(k + 1)a_{k}} = \frac{a_{n + 1}}{(n + 1)!}$ . 由归纳法可知：

于是原极限为

$$\begin{aligned}
a_{n} & = n + na_{n - 1} = n + n(n - 1) + n(n - 1)a_{n - 2} \\
 & = n + n(n - 1) + \ldots + n(n - 1)\ldots 2 + n(n - 1)\ldots 2 \cdot 1 \\
 & \lim_{n \rightarrow \infty}\left( 1 + 1 + \frac{1}{2!} + \frac{1}{3!} + \ldots + \frac{1}{n!} \right) = e
\end{aligned}$$

13. 证明 (1) $b_{n} = \sum_{k = 0}^{n}\frac{k!(n - k)!}{n!}$ ，则 $n!b_{n} = \sum_{k = 0}^{n}k!(n - k)! = \sum_{k = 1}^{n + 1}(k - 1)!(n - k + 1)!$

于是

$$\begin{matrix}
2 \cdot n!b_{n} = \sum_{k = 0}^{n}k!(n - k)! + \sum_{k = 1}^{n + 1}(k - 1)!(n - k + 1)! \\
\quad\quad = 0!n! + \sum_{k = 1}^{n}\lbrack k!(n - k)! + (k - 1)!(n - k + 1)!\rbrack + n!0! \\
\quad\quad = 2 \cdot n! + \sum_{k = 1}^{n}(n + 1)(k - 1)!(n - k)! = 2 \cdot n! + (n + 1)\sum_{k = 0}^{n - 1}k!((n - 1) - k)! \\
\quad\quad = 2 \cdot n! + (n + 1)(n - 1)!b_{n - 1}
\end{matrix}$$

从而结论成立.

（2）令 $b_{n} = 2 + c_{n}$ ，只需证明 $\lim_{n \rightarrow \infty}c_{n} = 0$ ．此时

$$nc_{n} = \frac{n + 1}{2}(b_{n - 1} - 2) + 1 = \frac{n + 1}{2(n - 1)}(n - 1)c_{n - 1} + 1$$

可用数学归纳法证得， $0 \leq nc_{n} \leq 6$

事实上 $c_{1} = 0,c_{2} = 1/2,c_{3} = 2/3$ 。假定结论对于 $n = k - 1$ 成立，则

$$0 \leq kc_{k} \leq 1 + \frac{k + 1}{2(k - 1)} \cdot 6 \leq 1 + \frac{1}{2} \cdot \frac{5}{3} \cdot 6 = 6$$

其中用到 $\frac{k + 1}{k - 1} = 1 + \frac{2}{k - 1} \leq 1 + \frac{2}{3}(k \geq 4)$ . 由夹逼准则可知 $\lim_{n \rightarrow \infty}c_{n} = 0$ .

14. 解 用数学归纳法可证明 $\lim_{x \rightarrow 0^{+}}f_{n}(x) = \left\{ \begin{matrix}
    0, & n\text{为奇数} \\
    1, & n\text{为偶数}
    \end{matrix} \right.\$

当 $n = 1$ 时易证结论成立. 假定 $n = k$ 时结论成立，即 $\lim_{x \rightarrow 0^{+}}f_{2k - 1}(x) = 0,\lim_{x \rightarrow 0^{+}}f_{2k}(x) = 1$ 都成立. 当 $n = k + 1$ 时，由归纳假定可知 $\lim_{x \rightarrow 0^{+}}f_{2k + 1}(x) = \lim_{x \rightarrow 0^{+}}x^{f_{2k}(x)} = 0$ . 并且当 $x$ 充分小时（不妨设 $0 < x < \delta < 1$ )有 $\frac{1}{2} < f_{2k}(x) < \frac{3}{2}$ ，从而 $x^{\frac{1}{2}} > x^{f_{2k}(x)} > x^{\frac{3}{2}}$ ，进而

$$x^{x^{\frac{1}{2}}} < f_{2k + 2}(x) = x^{x^{f_{2k}(x)}} < x^{x^{\frac{3}{2}}}$$

又因 $\lim_{x \rightarrow 0^{+}}x^{x^{\frac{1}{2}}} = \lim_{x \rightarrow 0^{+}}x^{x^{3}} = 1$ ，则 $\lim_{x \rightarrow 0^{+}}f_{2k + 2}(x) = 1.$

15. 解 若 $\lim_{n \rightarrow \infty}x_{n}$ 存在，设 $\lim_{n \rightarrow \infty}x_{n} = A.$ 对于 $x_{n + 1} = 2 + \frac{1}{x_{n}}$ ，两边令 $n \rightarrow \infty$ ，有 $A = 2 + \frac{1}{A} \Rightarrow A^{2} - 2A - 1 = 0$ 。解得 $A = 1 \pm \sqrt{2}$ ，因为 $x_{n + 1} = 2 + \frac{1}{x_{n}} > 2$ ，所以 $A = 1 + \sqrt{2}$ 。

以下证明 $\lim_{n \rightarrow \infty}x_{n}$ 存在：

$$\begin{matrix}
 \mid x_{n} - A \mid = \left| \left( 2 + \frac{1}{x_{n - 1}} \right) - \left( 2 + \frac{1}{A} \right) \right| = \left| \frac{1}{x_{n - 1}} - \frac{1}{A} \right| = \frac{\mid x_{n - 1} - A \mid}{x_{n - 1}A} < \frac{\mid x_{n - 1} - A \mid}{4} \\
 < \frac{\mid x_{n - 2} - A \mid}{4^{2}} < \ldots < \frac{\mid x_{1} - A \mid}{4^{n - 1}} = \frac{\mid 2 - (1 + \sqrt{2}) \mid}{4^{n - 1}} = \frac{\sqrt{2} - 1}{4^{n - 1}} \rightarrow 0,(n \rightarrow \infty)
\end{matrix}$$

由夹逼定理知 $\lim_{n \rightarrow \infty}x_{n} = A = \sqrt{2}$ （存在）

16. 解 令 $x_{0} = \sqrt{7},x_{1} = \sqrt{7 - \sqrt{7}},x_{2} = \sqrt{7 - \sqrt{7 + \sqrt{7}}},\cdots$ , 该数列的通项满足递推公式:

$$x_{n + 2} = \sqrt{7 - \sqrt{7 + x_{n}}}(n \geq 0)$$

记 $f(x) = \sqrt{7 - \sqrt{7 + x}}$ ，则有 $x_{n + 2} = f(x_{n})$ ．由微分中值定理，有

$|f(x) - 2| = |f(x) - f(2)| = |f'(\xi)||x - 2|$ （ξ介于2与x之间）

若 $0 \leq x \leq 7$ ，则必有 $0 \leq \xi \leq 7$ ，而且

$$\mid f'(\xi) \mid = \left| \frac{- 1}{4\sqrt{7 - \sqrt{7 + \xi}\sqrt{7 + \xi}}} \right| \leq \frac{1}{4\sqrt{7 - \sqrt{14}\sqrt{7}}} \triangleq \alpha < 1$$

所以当 $0 \leq x_{n} \leq 7$ 时，

$$\mid x_{n + 2} - 2 \mid = \mid f(x_{n}) - 2 \mid \leq \alpha \mid x_{n} - 2 \mid$$

由于 $x_{0}$ 与 $x_{1}$ 都在这区间内，故 $0 \leq x_{n} \leq 7$ 对所有 $n$ 成立，从而有

$$\mid x_{2k} - 2 \mid \leq \alpha^{2k} \mid x_{0} - 2 \mid \text{与} \mid x_{2k + 1} - 2 \mid \leq \alpha^{2k} \mid x_{1} - 2 \mid$$

对所有正整数 k 成立. 因为 $\alpha < 1$ ，从上面不等式推知，当 $n \rightarrow \infty$ 时 $x_{n} \rightarrow 2$ .

17. 解 由 $u_{n + 1} = u_{n} + (u_{n} - a)^{2}$ ，有 $u_{n + 1} \geq u_{n}$ 。如果存在极限 $A$ ，那么 $A = A + (A - a)^{2}$ ，即 $A = a$ 。若对某一个 $i$ 有 $u_{i} > a$ ，令 $\delta = u_{i} - a$ ，则

$$u_{i + 1} = u_{i} + (u_{i} - a)^{2} > a + \delta$$

进而对一切 $j > i$ 也有 $u_{j} > a + \delta$ ，此时极限不存在.所以若 $\{ u_{n}\}$ 收敛，必须 $u_{1} = b \leq a$
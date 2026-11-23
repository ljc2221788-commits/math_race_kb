chars=11565 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 2 章 一元函数微分学 | part=1/10
<!-- src_book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | volume=vol1 | chapter=# 第 2 章 一元函数微分学 -->
# 第 2 章 一元函数微分学

知识结构

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId38.jpg){width="6.0in" height="4.156472003499562in"}

## 2.1 导数、微分的概念与计算

函数的导数与微分分别反映了由自变量的微小变化所引起的函数变化的相对快慢程度（变化率）与绝对变化大小（线性近似）两方面的问题. 这两个概念有一定的区别也有很强的联系. 在计算上知道其中一个就能立即写出另一个. 所以我们往往以研究导数为主. 函数的常见形式有：显函数（包括分段函数、反函数）、隐函数、参数式函数以及积分变限函数（积分变限函数的导数将在第3章中讨论），虽然不同形式函数的求导方法有所不同，但最基本的法则仍是导数的四则运算法则与复合运算法则，其他求导法则都可由此而得到. 函数在某些特殊点（如分段点）的导数一般要用定义来计算.

## 1.导数的概念

例 1 设函数 $f(x)$ 在 $( - \infty, + \infty)$ 内有定义，对任意的 x 均有 $f(x + 1) = 2f(x)$ ，且当 $0 \leq x \leq 1$ 时，$f(x) = x(1 - x^{2})$ . 判断 f( )x 在 $x = 0$ 处是否可导.

分析 先找出 $x < 0$ 时f( )x 的表达式，再考察左、右导数是否相等.

解 当 $- 1 \leq x < 0$ 时，有 $0 \leq x + 1 < 1$ ，所以

从而

$$\begin{matrix}
f(x) = \frac{1}{2}f(x + 1) = \frac{1}{2}(x + 1)\lbrack 1 - (x + 1)^{2}\rbrack = \frac{1}{2}(x + 1)( - 2x - x^{2}) \\
f_{-}'(0) = \lim_{x \rightarrow 0^{-}}\frac{f(x) - f(0)}{x - 0} = \lim_{x \rightarrow 0^{-}}\frac{- \frac{1}{2}x(1 + x)(2 + x)}{x} = 1 \\
f_{+}'(0) = \lim_{x \rightarrow 0^{+}}\frac{f(x) - f(0)}{x - 0} = \lim_{x \rightarrow 0^{+}}\frac{x(1 - x^{2})}{x} = 1
\end{matrix}$$

又

由于 $f_{+}'(0) \neq f_{-}'(0)$ ，所以 $f(x)$ $x = 0$ 处不可导.

例2 设f( )x 是连续可导函数，且 $f(x) = x + x\int_{0}^{1}f(t)dt + x^{2}\lim_{x0}\frac{f(x)}{x}$ ，求 $f(x)$

分析 函数的定积分与极限值都是常数，该题的本质就是要确定这两个常数.

解 易知 $f(0) = 0$ ，则 $\lim_{x \rightarrow 0}\frac{f(x)}{x} = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} = f'(0)$

设 $A = \int_{0}^{1}f(t)dt$ ，则

$$f(x) = x + xA + x^{2}f'(0)$$

对上式两边积分得

$$A = \int_{0}^{1}\lbrack t + tA + t^{2}f'(0)\rbrack dt = \frac{1}{2} + \frac{1}{2}A + \frac{1}{3}f'(0),\text{即}A = 1 + \frac{2}{3}f'(0)$$

在①式中两边求导，令 $x = 0$ ，得

\$\$ f \^ {\\prime} (0) = 1 + A\\tag{③} \$\$

由②，③式得 $f'(0) = 6$ ， A = 5 ，故 $f(x) = 6x + 6x^{2}$

例 3 设函数 f( )x 在 $x = a$ 处可导，试讨论 $\left| f(x) \right|$ 在x=a处不可导的充要条件.

分析 当f( )x 在x=a的左右异号时，才可能出现 $\left| f(x) \right|$ 在该点不可导，此时需讨论左右导数.

解 若 $f(a) \neq 0$ ，不妨设 $f(a) > 0$ ，由于 $f(x)$ 在 $x = a$ 处可导，从而必连续. 由连续函数的局部保号性知，存在 $x = a$ 的某邻域，在该邻域内有 $f(x) > 0$ ，从而 $\left| f(x) \right| = f(x)$ 在 $x = a$ 处可导.

若 $f(a) = 0$ ，当f 在 $x = a$ 的两侧同号时，则必有 $f'(a) = 0(x = a$ 为极值点），此时 $\left| f(x) \right|$ 在 $x = a$ 也可导，且导数值为0；

当 f 在 $x = a$ 的两侧异号时，不妨设

$$g(x) = \left| f(x) \right| = \left\{ \begin{matrix}
f(x), & x \geq a \\
 - f(x), & x < a
\end{matrix} \right.\ $$

则有

$$\begin{matrix}
g_{-}'(a) = \lim_{x \rightarrow a^{-}}\frac{- f(x) - f(a)}{x - a} = \lim_{x \rightarrow a^{-}}\frac{- f(x)}{x - a} = - f'(a) \\
g_{+}'(a) = \lim_{x \rightarrow a^{+}}\frac{f(x) - f(a)}{x - a} = f'(a)
\end{matrix}$$

可得

$g(x)$ 在x=a处不可导 $\Leftrightarrow g_{-}'(a) \neq g_{+}'(a) \Leftrightarrow f'(a) \neq 0$

综上所述， $\left| f(x) \right|$ 在 $x = a$ 处不可导的充要条件是 $f(a) = 0$ 且 $f'(a) \neq 0$

评注 由此可知\|x\|，\|sin x\|， $\left| \ln(1 + x) \right|$ 等在 $x = 0$ 点不可导；但 $\mid x^{n} \mid (n > 1)\ ,\  \mid x\sin x \mid ,\  \mid x\ln(1 + x) \mid$ 等在x=0点可导，并且 $\mid x^{n} \mid$ 在 x=0 点具有 n - 1 阶导数.

例4 已知f (x)是周期为5的连续函数，它在 $x = 0$ 的某邻域内满足关系式

$$f(1 + \sin x) - 3f(1 - \sin x) = 8x + \alpha(x)$$

其中 $\alpha(x)$ 是当 $x \rightarrow 0$ 时比 x 高阶的无穷小，且 $f(x)$ 在 $x = 1$ 处可导，求曲线 $y = f(x)$ 在点 $(6,f(6))$ 处的切线方程.

分析 周期函数的导数也是周期函数且周期不变，所以只需求出f(1)及切线斜率f′(1).

解 由 $\lim_{x \rightarrow 0}\lbrack f(1 + \sin x) - 3f(1 - \sin x)\rbrack = \lim_{x \rightarrow 0}\lbrack 8x + \alpha(x)\rbrack$ ，得

$$f(1) - 3f(1) = 0,f(1) = 0$$

又

$$\lim_{x \rightarrow 0}\frac{f(1 + \sin s) - 3f(1 - \sin x)}{\sin x} = \lim_{x \rightarrow 0}\left\lbrack \frac{8x}{\sin x} + \frac{\alpha(x)}{x} \cdot \frac{x}{\sin x} \right\rbrack = 8,$$

设sin x = t ，有

$$\lim_{x \rightarrow 0}\frac{f(1 + \sin s) - 3f(1 - \sin x)}{\sin x} = \lim_{x \rightarrow 0}\frac{f(1 + t) - f(1)}{t} + 3\lim_{x \rightarrow 0}\frac{f(1 - t) - f(1)}{- t} = 4f'(1)$$

由①，②式得 $f'(1) = 2$

又 $f(x + 5) = f(x)$ ，所以 $f(6) = f(1) = 0,f'(6) = f'(1) = 2$ . 所求切线方程为 $y = 2(x - 6)$

例 5 设f( )x 在( , )-δ δ 上有定义，对任何 $x,y, \in ( - \delta,\delta)$ 恒有 $f(x + y) = \frac{f(x) + f(y)}{1 - f(x)f(y)}$ 又 f( )x 在点 x = 0 处可导，且 $f'(0) = 1$ ，求证f( )x 在( , )-δ δ 内处处可导，并求函数的表达式.

分析 由所给关系式将函数在区间内任一点导数的定义式转化为在x = 0处导数的定义式，可得到函数的可导性；找到了导数的关系式，也就是建立了微分方程，解方程就可得到函数表达式.

解 在关系式 $f(x + y) = \frac{f(x) + f(y)}{1 - f(x)f(y)}$ 中，令 $x = y = 0$ 可以得到 $f(0) = 0$

又

$$\frac{f(x + y) - f(x)}{y} = \frac{f(y)}{y} \cdot \frac{1 + f^{2}(x)}{1 - f(x)f(y)},\forall x,y \in ( - \delta,\delta)$$

令 $y0$ 并注意到 $\lim_{y \rightarrow 0}\frac{f(y)}{y} = f'(0) = 1$ 可得到

$$f'(x) = 1 + f^{2}(x)$$

所以f( )x 在( , )-δ δ 内处处可导. 解上面微分方程并注意到 $f(0) = 0$ ，可得 $f(x) = \tan x$ 例 \${ \\bf 6 }\$ 设 f ( ) x 在点 $x_{0}$ 可导， $a_{n} < x_{0} < b_{n}$ 且 $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}b_{n} = x_{0}$ . 证明：

$$\lim_{n \rightarrow \infty}\frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} = f'\left( x_{0} \right).$$

分析 由极限的定义，只需证明 $\forall\varepsilon > 0$ $\exists K > 0$ ，当n K≥ 时，有 $\left| \frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} - f'(x_{0}) \right| < \varepsilon$ ；也可利用 $f'(x)$ 得到 f( )x 在 $x_{0}$ 附近的局部表达式，再计算左边的极限.

解 方法 1 因为f( )x 在点 $x_{0}$ 可导，对 $\forall\varepsilon > 0$ $\exists\delta > 0$ ，当 $0 < \left| x - x_{0} \right| < \delta$ ，有

$$\left| \frac{f(x) - f(x_{0})}{x - x_{0}} - f'(x_{0}) \right| < \varepsilon$$

又 $\lim_{n \rightarrow \infty}a_{n} = \lim_{n \rightarrow \infty}b_{n} = x_{0}$ ，对上面的选定的 $\delta$ ， $\exists K > 0$ ，使对于所有 $n \geq K$ ，有$\left. \ a_{n} - x_{0} \right.\  < \delta$ 和 $\left. \ b_{n} - x_{0} \right.\  < \delta$ ，从而

$$\begin{matrix}
\left| \frac{f(a_{n}) - f(x_{0})}{a_{n} - x_{0}} - f'(x_{0}) \right| < \varepsilon,\quad\left| \frac{f(b_{n}) - f(x_{0})}{b_{n} - x_{0}} - f'(x_{0}) \right| < \varepsilon \\
\left| f(b_{n}) - f(a_{n}) - (b_{n} - a_{n})f'(x_{0}) \right| \\
 = \left\lbrack \left\lbrack f(b_{n}) - f(x_{0}) - (b_{n} - x_{0}) - f'(x_{0}) \right\rbrack \right| - \left\lbrack f(a_{n}) - f(x_{0}) - (a_{n} - x_{0})f'(x_{0}) \right\rbrack \\
 \leq \left| f(b_{n}) - f(x_{0}) - (b_{n} - x_{0})f'(x_{0}) \right| + \left| f(a_{n}) - f(x_{0}) - (a_{n} - x_{0})f'(x_{0}) \right| \\
 \leq \varepsilon|b_{n} - x_{0}| + \varepsilon|a_{n} - x_{0}| = \varepsilon(b_{n} - a_{n})
\end{matrix}$$

但

式中倒数第二步是从①式推出，而最后一步从 $a_{n} < x_{0} < b_{n}$ 推知.

所以

$$\left| \frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} - f'(x_{0}) \right| < \varepsilon,$$

由极限的定义知

$$\lim_{n \rightarrow \infty}\frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} - f'(x_{0}).$$

方法 2 记 $\lambda = f'(x_{0})$ ，即 $\lim_{n \rightarrow \infty}\frac{f(x_{0} + \Delta x) - f(x_{0})}{\Delta x} = \lambda$ ，则有

$$f(x_{0} + \Delta x) = f(x_{0}) + \lambda\Delta x + o(\Delta x),$$

于是有

$$\begin{matrix}
f(b_{n}) = f(x_{0}) + \lambda(b_{n} - x_{0}) + o(b_{n} - x_{0}), \\
f(a_{n}) = f(x_{0}) + \lambda(a_{n} - x_{0}) + o(a_{n} - x_{0}).
\end{matrix}$$

考虑

$$\frac{o\left( b_{n} - x_{0} \right) + o\left( a_{n} - x_{0} \right)}{b_{n} - a_{n}} = \frac{o\left( b_{n} - x_{0} \right)}{b_{n} - x_{0}} \cdot \frac{b_{n} - x_{0}}{b_{n} - a_{n}} + \frac{o\left( a_{n} - x_{0} \right)}{a_{n} - x_{0}} \cdot \frac{a_{n} - x_{0}}{b_{n} - a_{n}}$$

因 $\left| \frac{a_{n} - x_{0}}{b_{n} - a_{n}} \right| < 1,\left| \frac{b_{n} - x_{0}}{b_{n} - a_{n}} \right| < 1$ ，则

即

$$\begin{matrix}
\lim_{n \rightarrow \infty}\frac{o(b_{n} - x_{0}) + o(a_{n} - x_{0})}{b_{n} - a_{n}} = 0, \\
o(b_{n} - x_{0}) + o(a_{n} - x_{0}) = o(b_{n} - a_{n}).
\end{matrix}$$

这时有

$$f(b_{n}) - f(a_{n}) = \lambda(b_{n} - a_{n}) + o(b_{n} - x_{0}) + o(a_{n} - x_{0}) = \lambda(b_{n} - a_{n}) + o(b_{n} - a_{n}),$$

因此

$$\lim_{n \rightarrow \infty}\frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} = \lambda = f'(x_{0}).$$

方法3 因为 $\frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} = \frac{b_{n} - x_{0}}{b_{n} - a_{n}} \cdot \frac{f(b_{n}) - f(x_{0})}{b_{n} - x_{0}} - \frac{a_{n} - x_{0}}{b_{n} - a_{n}} \cdot \frac{f(a_{n}) - f(x_{0})}{a_{n} - x_{0}}$

记 $\frac{b_{n} - x_{0}}{b_{n} - a_{n}} = \lambda_{n}$ ，则 $\frac{a_{n} - x_{0}}{b_{n} - a_{n}} = \lambda_{n} - 1$ ，且 $0 < \lambda_{n},1 - \lambda_{n} < 1$ ，则

又

$$\begin{matrix}
\frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} = \lambda_{n}\frac{f(b_{n}) - f(x_{0})}{b_{n} - x_{0}} + (1 - \lambda_{n})\frac{f(a_{n}) - f(x_{0})}{a_{n} - x_{0}} \\
f'(x_{0}) = \lambda_{n}f'(x_{0}) + (1 - \lambda_{n})f'(x_{0})
\end{matrix}$$

则

$$\begin{matrix}
\left| \frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} - f'(x_{0}) \right| \leq \lambda_{n}\left| \frac{f(b_{n}) - f(x_{0})}{b_{n} - x_{0}} - f'(x_{0}) \right| + (1 - \lambda_{n})\left| \frac{f(a_{n}) - f(x_{0})}{a_{n} - x_{0}} - f'(x_{0}) \right| \\
 \rightarrow 0(n \rightarrow \infty)
\end{matrix}$$

所以

$$\lim_{n \rightarrow \infty}\frac{f(b_{n}) - f(a_{n})}{b_{n} - a_{n}} = f'(x_{0}).$$

例 7 设 $a_{1},a_{2},\cdots,a_{n}$ 为常数，且 \$\| \\sum \_ { k = 1 } \^ { n } a \_ { k } \\sin k x \| \\leqslant \| \\sin x \| , \\ \\middle \| \\sum \_ { j = 1 } \^ { n } a \_ { n - j + 1 } \\sin j x \| \\leqslant \| \\sin x \| , \\ \\middle \|\$ ，试证明：

$$\left| \sum_{k = 1}^{n}a_{k} \right| \leq \frac{2}{n + 1}$$

分析 设 $f(x) = \sum_{k = 1}^{n}a_{k}\sin kx,g(x) = \sum_{j = 1}^{n}a_{n - j + 1}\sin jx$ ，易知 $\sum_{k = 1}^{n}a_{k} = \frac{f'(0) + g'(0)}{n + 1}$ ，只需证明$\left| f'(0) \right| \leq 1,\ \left| g'(0) \right| \leq 1$ 即可.

解 设 $f(x) = \sum_{k = 1}^{n}a_{k}\sin kx,g(x) = \sum_{j = 1}^{n}a_{n - j + 1}\sin jx$ ，则

$$\begin{matrix}
f'(x) = a_{1}\cos x + 2a_{2}\cos 2x + \ldots + na_{n}\cos nx \\
g'(x) = a_{n}\cos x + 2a_{n - 1}\cos 2x + \ldots + na_{n}\cos nx \\
f'(0) + g'(0) = (n + 1)(a_{1} + a_{2} + \ldots + a_{n})
\end{matrix}$$

故

$$\left| \sum_{k = 1}^{n}a_{k} \right| = \frac{\left| f'(0) + g'(0) \right|}{n + 1}$$

又

$$\left| f'(0) \right| = \left| \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} \right| = \left| \lim_{x \rightarrow 0}\frac{f(x)}{x} \right| = \lim_{x \rightarrow 0}\left| \frac{f(x)}{x} \right| \leq \lim_{x \rightarrow 0}\left| \frac{\sin x}{x} \right| = 1$$

同理 $\left| g'(0) \right| \leq 1$ ，所以 $\left| \sum_{k = 1}^{n}a_{k} \right| \leq \frac{2}{n + 1}$

例8 设函数 f 具有一阶连续导数， $f^{''}(0)$ 存在，且 $f'(0) = 0,f(0) = 0,g(x) = \left\{ \frac{f(x)}{x},\quad x \neq 0, \right.\$

（1）确定a，使 $g(x)$ 处处连续；

（2）对以上所确定的a，证明 $g(x)$ 具有一阶连续导数.

分析 由 $g(x)$ 在 $x = 0$ 连续，很容易算出a的值； $g'(x)$ 在 $x \neq 0$ 处连续显然，在 $x = 0$ 处只需验证$\lim_{x0}g'(x) = g'(0)$

解 （1）若 $g(x)$ 处处连续，则 $g(x)$ 在 $x = 0$ 处连续. 因 $f(0) = 0$ ，则

$$a = \lim_{x \rightarrow 0}\frac{f(x)}{x} = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} = f'(0) = 0.$$

（2）

$$\begin{aligned}
g'(0) & = \lim_{x \rightarrow 0}\frac{g(x) - g(0)}{x} = \lim_{x \rightarrow 0}\frac{\frac{f(x)}{x} - 0}{x} = \lim_{x \rightarrow 0}\frac{f'(x)}{2x} \\
 & = \frac{1}{2}\lim_{x \rightarrow 0}\frac{f'(x) - f'(0)}{x} = \frac{1}{2}f^{''}(0) \\
g'(x) & = \left\{ \begin{matrix}
\frac{xf'(x) - f(x)}{x^{2}}, & x \neq 0 \\
\frac{f^{''}(0)}{2}, & x = 0
\end{matrix}. \right.\ 
\end{aligned}$$

所以

显然，当 $x \neq 0$ 时， $g'(x)$ 连续；

当 $x = 0$ 时，因为

$$\begin{aligned}
\lim_{x \rightarrow 0}g'(x) & = \lim_{x \rightarrow 0}\frac{xf'(x) - f(x)}{x^{2}} = \lim_{x \rightarrow 0}\left( \frac{f'(x)}{x} - \frac{f(x)}{x^{2}} \right) \\
 & = \lim_{x \rightarrow 0}\frac{f'(x) - f'(0)}{x - 0} - \lim_{x \rightarrow 0}\frac{f(x)}{x^{2}} \\
 & = f^{''}(0) - \frac{1}{2}f^{''}(0) = \frac{1}{2}f^{''}(0) = g'(0)
\end{aligned}$$

所以 $g'(x)$ 在 $x = 0$ 处连续，故 $g(x)$ 具有一阶连续导数.

## 2.导数的计算

下面主要介绍复合函数、参数式函数、隐函数的求导以及高阶导数的计算

例 9 设 $\varphi(x) = \left\{ \begin{matrix}
x^{2}\arctan\frac{1}{x}, & x \neq 0, \\
0, & x = 0.
\end{matrix} \right.\$ ，f( )x 处处可导，求 $f\lbrack\varphi(x)\rbrack$ 的导数.

分析 由复合函数求导的链式法则，只需求出内外层函数的导数，再相乘即可. 但 $\varphi(x)$ 是分段函数，分段点的导数要用定义作计算.

1解 2 arctan 0(0) lim 0x x -′ = = ， ( )x′ = 1 2 arctanx㊣\| r² 2 0, x ≠x0x→ x0, \|㊣ 0.x =

由复合函数求导的链式法则
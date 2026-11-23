chars=11649 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 2 章 一元函数微分学 | part=4/10
$$F(1) = e^{- 1}f(1) = e^{- 1}k\int_{0}^{\frac{1}{k}}xe^{1 - x}f(x)dx = k\int_{0}^{\frac{1}{k}}xe^{- x}f(x)dx.$$

由积分中值定理知 $\mathsf{l}\eta \in \left\lbrack 0,\frac{1}{k} \right\rbrack \subset \lbrack 0,1)$ ，使 $F(1) = \eta e^{- \eta}f(\eta) = F(\eta)$

再由罗尔定理知∃ $\xi \in (\eta,1) \subset (0,1)$ ，使 $F'(\xi) = 0$ ，即

$$e^{- \xi}\lbrack\xi f'(\xi) + f(\xi) - \xi f(\xi)\rbrack = 0 \Rightarrow f'(\xi) = \left( 1 - \frac{1}{\xi} \right)f(\xi)$$

评注 条件 $f(1) = k\int_{0}^{\frac{1}{k}}xe^{1 - x}f(x)dx$ 的本质是给出f( )x 在区间\[0,1\]上某两点的函数值相等.

例4 已知函数f( )x 在\[0,1\]上三阶可导，且 $f(0) = - 1,f(1) = 0,f'(0) = 0$ ，试证至少存在一点$\xi \in (0,1)$ ，使 $f(x) = - 1 + x^{2} + \frac{x^{2}(x - 1)}{3!}f^{''}(\xi),x \in (0,1)$

分析 即证 $f^{''}(\xi) - \frac{3!}{x^{2}(x - 1)}\lbrack f(x) - x^{2} + 1\rbrack = 0$ ，将 $\xi$ 换为t，两边对t积分有

$f^{''}(t) - \frac{3!t}{x^{2}(x - 1)}\ \lbrack f(x) - x^{2} + 1\rbrack = C$ ，两边再对 t 积分两次，并利用 $f(0) = - 1,f'(0) = 0$ ，有$f(t) - \frac{t^{3}}{x^{2}(x - 1)}\lbrack f(x) - x^{2} + 1\rbrack = \frac{C}{2}t^{2} - 1$ ，再取 t = 1 得 $\frac{C}{2} = 1 - \frac{1}{x^{2}(x - 1)}\lbrack f(x) - x^{2} + 1\rbrack$ ，则有 $f(t) - t^{2} + 1$ $- \frac{t^{2}(t - 1)}{x^{2}(x - 1)}\lbrack f(x) - x^{2} + 1\rbrack = 0$ ，得辅助函数 $\varphi(t) = f(t) - t^{2} + 1 - \frac{t^{2}(t - 1)}{x^{2}(x - 1)}\lbrack f(x) - x^{2} + 1\rbrack$

证明 作辅助函数

$$\varphi(t) = f(t) - t^{2} + 1 - \frac{t^{2}(t - 1)}{x^{2}(x - 1)}\lbrack f(x) - x^{2} + 1\rbrack,x \in (0,1)$$

则有， $\varphi(0) = \varphi(1) = \varphi(x) = 0$ ，由罗尔定理知，存在 $\xi_{1} \in (0,x),\xi_{2} \in (x,1)$ ，使

$$\varphi'\left( \xi_{1} \right) = \varphi'\left( \xi_{2} \right) = 0.$$

又 $\varphi'(0) = 0$ ，对 $\varphi'(t)$ 用罗尔定理，存在点 $\eta_{1} \in (0,\xi_{1}),\eta_{2} \in (\xi_{1},\xi_{2})$ ，使

$$\varphi^{''}(\eta_{1}) = \varphi^{''}(\eta_{2}) = 0.$$

所以， $\exists\xi \in (\eta_{1},\eta_{2}) \subset (0,1)$ ，使

$$\varphi^{'''}(\xi) = 0.$$

而 $\varphi^{m}(t) = f^{m}(t) - \frac{3!}{x^{2}(x - 1)}\lbrack f(x) + 1 - x^{2}\rbrack$ ，所以原等式成立.

该题的另一种做法是将f( )x 在x=0展开为二阶泰勒公式：对 $x \in \lbrack 0,1\rbrack$ ，有

$$f(x) = - 1 + \frac{f^{''}(0)}{2}x^{2} + \frac{x^{3}}{3!}f^{'''}(\xi),\xi \in (0,x)$$

取x =1，得

$$0 = - 1 + \frac{f^{''}(0)}{2} + \frac{1}{3!}f^{'''}(\xi) \Rightarrow f^{''}(0) = 2\left( 1 - \frac{1}{3!}f^{'''}(\xi) \right)$$

将②式代入①式整理可得

$$f(x) = - 1 + x^{2} + \frac{x^{2}(x - 1)}{3!}f^{'''}(\xi).$$

需要注意的是，以上做法是不正确的. 原因在 \$\\operatorname { \\mathbb { F } } ( \\textcircled { 2 } \\sharp\$ 的 $\xi$ 并非①中的 \$\\xi ( \\textcircled { 1 } \\sharp \\sharp \\sharp \\xi\$ 与 x 的取值有关，②中的 $\xi \in (0,1)$ 与x无关）.

例 5 设 $f(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ，且 $\lim_{x \rightarrow a^{+}}\frac{f(2x - a)}{x - a}$ 存在，证明： $\exists\xi,\eta \in (a,b)$ ，使

$$f'(\eta)\left( b^{2} - a^{2} \right) = \frac{2\xi}{\xi - a}\int_{a}^{b}f(x)dx$$

分析 易知 $f(a) = 0$ ，而 $f'(\eta)(b^{2} - a^{2}) = \frac{2\xi}{\xi - a}\int_{a}^{b}f(x)dx \Leftrightarrow \frac{b^{2} - a^{2}}{\int_{a}^{b}f(x)dx} = \frac{2\xi}{f'(\eta)(\xi - a)}$ ，只需对 $x^{2}$ 与 $f(x)$ 的原函数在 $\lbrack a,b\rbrack$ 上用柯西定理，再对f( )x 用拉格朗日定理.

证明 $\lim_{x \rightarrow a^{+}}\frac{f(2x - a)}{x - a}$ 存在，故 $\lim_{x \rightarrow a^{+}}f(2x - a) = 0$ ，由 f( )x 在 $x = a$ 连续得 $f(a) = 0$

对 $F(x) = x^{2},G(x) = \int_{a}^{x}f(t)dt$ 在\[a,b\]上用柯西定理得

$$\frac{b^{2} - a^{2}}{\int_{a}^{b}f(x)dx} = \frac{2\xi}{f(\xi)}(a < \xi < b)$$

对 f ( ) x 在 $\lbrack a,\xi\rbrack$ 上用拉格朗日定理得

$$f(\xi) = f'(\eta)(\xi - a)(a < \eta < \xi)$$

将②式代入①式即得证.

评注 该例的等式中涉及两个中值，处理这种问题常用的方法是用两次微分中值定理. 可能是不同的函数各用一次，或者是同一函数在不同的区间各用一次.

例 6 设 $f(x) \in C\lbrack 0,1\rbrack \cap D(0,1),f(0) = 0,f(1) = 1$ . 试证：

（1）在(0,1)内存在不同的ξ,η 使 $f'(\xi)f'(\eta) = 1$ ；

（2）对任意给定的正数a, b，在(0, 1)内存在不同的 $\xi,\eta$ 使 $\frac{a}{f'(\xi)} + \frac{b}{f'(\eta)} = a + b$

分析 （1）只需将\[0,1\]分成两个区间，使f( )x 在两个区间各用一次微分中值定理，设分点为$x_{0} \in (0,1)$ ，由 $f(x_{0}) - f(0) = f'(\xi)(x_{0} - 0),f(1) - f(x_{0}) = f'(\eta)(1 - x_{0})(0 < \xi < x_{0} < \eta < 1)$ ，得 $f'(\xi) =$ $\frac{f(x_{0})}{x_{0}}\ ,f'(\eta) = \frac{1 - f(x_{0})}{1 - x_{0}}$ ，则 $f'(\xi)f'(\eta) = 1 \Leftrightarrow \frac{f(x_{0})}{x_{0}} \cdot \frac{1 - f(x_{0})}{1 - x_{0}} = 1$ $\Leftrightarrow x_{0}$ 是方程 $f(x)\lbrack 1 - f(x)\rbrack =$ $x(1 - x)$ 的根. 所以取 $x_{0}$ 是方程 $f(x) = 1 - x$ 的根即可.

证明 （1）令 $F(x) = f(x) - 1 + x$ ，则 F(x)在\[0, 1\]上连续，且 $F(0) = - 1 < 0,F(1) = 1 > 0$ ，由介值定理知，存在 $x_{0} \in (0,1)$ 使得 $F(x_{0}) = 0$ ，即 $f(x_{0}) = 1 - x_{0}$

在 $\lbrack 0,x_{0}\rbrack$ 和 $\lbrack x_{0},1\rbrack$ 上对 f(x)分别应用拉格朗日中值定理，知存在两个不同的点 $\xi \in (0,x_{0})$ $\eta \in (x_{0},1)$ ，使得 $f'(\xi) = \frac{f(x_{0}) - f(0)}{x_{0} - 0},f'(\eta) = \frac{f(1) - f(x_{0})}{1 - x_{0}}$ . 于是

$$f'(\xi)f'(\eta) = \frac{f(x_{0})}{x_{0}} \cdot \frac{1 - f(x_{0})}{1 - x_{0}} = \frac{1 - x_{0}}{x_{0}} \cdot \frac{x_{0}}{1 - x_{0}} = 1.$$

分析

$$\begin{aligned}
\frac{a}{f'(\xi)} + \frac{b}{f'(\eta)}a + b & \Leftrightarrow \frac{\frac{a}{a + b}}{f'(\xi)} + \frac{\frac{b}{a + b}}{f'(\eta)} = 1\overset{\text{记}f(x_{1}) = \frac{a}{a + b}}{\leftarrow}\frac{f(x_{1})}{f'(\xi)} + \frac{1 - f(x_{1})}{f'(\eta)} = 1 \\
 & \Leftrightarrow \frac{f(x_{1}) - f(0)}{f'(\xi)} + \frac{f(1) - f(x_{1})}{f'(\eta)} = 1 \Leftrightarrow x_{1} + (1 - x_{1}) = 1.
\end{aligned}$$

证明（2）因为 $0 < \frac{a}{a + b} < 1$ 而 $f(0) = 0,f(1) = 1$ ，由 $f(x)$ 连续知， $\exists x_{1} \in (0,1)$ ，使得 $f(x_{1}) = \frac{a}{a + b}$ $f(x)$ 在 $\lbrack 0,x_{1}\rbrack,\lbrack x_{1},1\rbrack$ 上分别用拉格朗日中值定理，有

$$f(x_{1}) - f(0) = (x_{1} - 0)f'(\xi),\xi \in (0,x_{1})$$

$$f(1) - f\left( x_{1} \right) = \left( 1 - x_{1} \right)f'(\eta),\eta \in \left( x_{1},1 \right)$$

注意到 $f(0) = 0,f(1) = 1$ ，由①，②式有

$$x_{1} = \frac{f(x_{1})}{f'(\xi)} = \frac{\frac{a}{a + b}}{f'(\xi)}$$

$$1 - x_{1} = \frac{1 - f(x_{1})}{f'(\eta)} = \frac{\overline{a + b}}{f'(\eta)}$$

③+④可得

$$\frac{a}{f'(\xi)} + \frac{b}{f'(\eta)} = a + b.$$

评注 该题（2）的结论可作如下推广：

在所给题设条件下，对任意给定的一组正数 $a_{1},a_{2},\cdots,a_{k}$ ，必存在(0,1)内的 k 个数：$0 < \xi_{1} < \xi_{2} < \ldots < \xi_{k} < 1$ ，使得

$$\frac{a_{1}}{f'\left( \xi_{1} \right)} + \frac{a_{2}}{f'\left( \xi_{2} \right)} + \ldots + \frac{a_{k}}{f'\left( \xi_{k} \right)} = a_{1} + a_{2} + \ldots + a_{k}.$$

例7 证明方程 $2^{x} - x^{2} = 1$ 有且仅有三个实根.

分析 要证明方程 $2^{x} - x^{2} = 1$ 有且仅有三个实根只需通过介值定理证明方程有三个根，再证明不能多于三个根.

证明 令 $F(x) = 2^{x} - x^{2} - 1$ ，显然F( )x 在 $( - \infty, + \infty)$ 上连续，且 $F(0) = F(1) = 0$

又 $F(2) = - 1 < 0,F(5) = 6 > 0$ ，所以 $F(x)$ 在 $^{(2,5)}$ 内还有一个根，这样 $F(x)$ 至少有三个根.

如果F( )x 的根多于三个，不妨假设其中四个根按大小依次为 $a < b < c < d$

显然 $F(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ，且 $F(a) = F(b)$ ，由罗尔定理知∃ $\xi_{1} \in (a,b)$ 满足 $F'(\xi_{1}) = 0$ ；同理，$\exists\xi_{2} \in (b,c)$ 满足 $F'(\xi_{2}) = 0;\exists\xi_{3} \in (c,d)$ 满足 $F'(\xi_{3}) = 0$

由于 $F'(\xi_{1}) = F'(\xi_{2})$ ，由罗尔定理知 $\exists\eta_{1} \in (\xi_{1},\xi_{2})$ 满足 $F^{''}(\eta_{1}) = 0$ ；同理， $\exists\eta_{2} \in (\xi_{1},\xi_{2})$ 满足$F^{''}(\eta_{2}) = 0$

又 $F^{''}(x) = 2^{x}(\ln 2)^{2} - 2 \in C\lbrack\eta_{1},\eta_{2}\rbrack\bigcap D(\eta_{1},\eta_{2})$ ，且 $F^{''}(\xi_{1}) = F^{''}(\xi_{2})$ ，由罗尔定理知∃ $|\theta \in \left( \eta_{1},\eta_{2} \right)$ 满足 $F^{''}(\theta) = 0$ ，而 $F^{'''}(x) = 2^{x}(\ln 2)^{3}$ 显然无根，这是矛盾的. 因此 $F(x)$ 的根不可能多于三个

综上所述，方程 $2^{x} - x^{2} = 1$ 有且仅有三个实根.

评注 （1）证明函数零点（方程根）存在性的常用方法是：连续函数的介值定理、罗尓定理. 一般首先考虑用介值定理，若函数中含有字母常数不易判断其符号或函数在所讨论的区间中有偶数个零点从而使得函数在两端点处不异号，则用罗尓定理.

（2）证明根唯一的常用方法是单调性；有多个根的情况常用罗尓定理

例 8 设 \$f ( x ) = a \_ { n } x \^ { n } + + a \_ { 1 } x + a \_ { 0 } \$ 是实系数多项式， $n \geq 2$ ，且某个 $a_{k} = 0(1 \leq k \leq n - 1)$ 及当 $l \neq k$ 时， $a_{l} \neq 0$ . 证明：若 $f(x)$ 有n个相异的实根，则 $a_{k - 1}a_{k + 1} < 0$

分析 由罗尔定理知，在函数的两个零点之间必有其导函数的一个零点. 由题设条件易知$f^{(k - 1)}(x)$ 有 $n - k + 1$ 个互异的实根. 若 $a_{k - 1}a_{k + 1} < 0$ 不成立，则会出现矛盾.

证明 方法 1 $f^{(k - 1)}(x) = C_{0} + C_{2}x^{2} + \cdots + C_{n - k + 1}x^{n - k + 1}$

这里 $C_{0} = (k - 1)!a_{k - 1},C_{2} = \frac{(k + 1)!}{2!}a_{k + 1},\cdots,C_{i} = \frac{(k + i - 1)!}{i!}a_{k + i - 1},\cdots$

由罗尔定理知，在函数的两个零点之间必有其导数的零点，因此 $f^{(k - 1)}(x)$ 有 $n - k + 1$ 个相异的实根，而 $f^{(k)}(x)$ 有 $n - k$ 个实根，且 $f^{(k)}(x)$ 的根位于 $f^{(k - 1)}(x)$ 的每两个相邻根之间.

假设 $a_{k - 1},a_{k + 1}$ 同号，不失一般性可设 $a_{k - 1} > 0,a_{k + 1} > 0$ ，因为

$$f^{(k)}(x) = 2C_{2}x + \ldots + (n - k + 1)C_{n - k + 1}x^{n - k}$$

易见 $f^{(k)}(0) = 0$ ，而在 $x = 0$ 左侧附近 $f^{(k)}(x) < 0$ ，右侧附近 $f^{(k)}(x) > 0\ ,\ f^{(k - 1)}(0) = C_{0} > 0$ 为极小值.若 $f^{(k)}(x)$ 无其他根，则处处有 $f^{(k - 1)}(x) > f^{(k - 1)}(0) = C_{0}$ ，因而 $f^{(k - 1)}(x)$ 也无实根，矛盾.

若 $x_{0}$ 是 $f^{(k)}(x)$ 的与 $x = 0$ 相邻的根，则在0与 $x_{0}$ 之间的区间上 $f^{(k - 1)}(x) \geq C_{0} > 0$ ，这与 $f^{(k - 1)}(x)$ 在此区间上存在根相矛盾.

方法 2

$$f^{(k - 1)}(x) = C_{0} + C_{1}x + C_{2}x^{2} + \ldots + C_{n - k + 1}x^{n - k + 1}$$

其中 $C_{0} = (k - 1)!a_{k - 1} \neq 0,C_{1} = k!a_{k} = 0,C_{2} = \frac{(k + 1)!}{2!}a_{k + 1} \neq 0$

$f^{(k - 1)}(x)$ 有 $n - k + 1$ 个互异的实根，设为 $x_{1},x_{2},\cdots,x_{n - k + 1}$ ，由于 $C_{0} \neq 0$ ，可见 $x_{1},x_{2},\cdots,x_{n - k + 1} \neq 0$

$$f^{(k - 1)}(x) = C_{n - k + 1}\left( x - x_{1} \right)\left( x - x_{2} \right)\ldots\left( x - x_{n - k + 1} \right),\quad C_{n - k + 1} \neq 0$$

由 $C_{0} = ( - 1)^{n - k + 1}C_{n - k + 1}x_{1}x_{2}\cdots x_{n - k + 1} \neq 0,C_{1} = ( - 1)^{n - k}C_{n - k + 1}\sum_{i = 1}^{n - k + 1}\frac{x_{1}x_{2}\cdots x_{n - k + 1}}{x_{i}} = 0$ ，有 $\sum_{i = 1}^{n - k + 1}\frac{1}{x_{i}} = 0$

由 $C_{2} = ( - 1)^{n - k - 1}C_{n - k + 1}\sum_{1 \leq i < j \leq n - k + 1}^{}\frac{x_{1}x_{2}\cdots x_{n - k + 1}}{x_{i}x_{j}} \neq 0$ ，有 $\sum_{1 \leq i < j \leq n - k + 1}^{}\frac{1}{x_{i}x_{j}} \neq 0$

若 $a_{k - 1}a_{k + 1} > 0$ ，有 $\frac{C_{2}}{C_{0}} > 0$ ，则有 $\sum_{1 \leq i < j \leq n - k + 1}^{}\frac{1}{x_{i}x_{j}} > 0$ ，于是有

$$0 = \left( \sum_{i = 1}^{n - k + 1}\frac{1}{x_{i}} \right)^{2} = \sum_{i = 1}^{n - k + 1}\frac{1}{x_{i}^{2}} + 2\sum_{1 \leq i < j \leq n - k + 1}^{}\frac{1}{x_{i}x_{j}}$$

因而 $\sum_{i = 1}^{n - k + 1}\frac{1}{x_{i}^{2}} = - 2\sum_{1 \leq i < j \leq n - k + 1}^{}\frac{1}{x_{i}x_{j}} < 0$ ，这不可能，只有 $a_{k - 1}a_{k + 1} < 0$

方法 3

$$f^{(k - 1)}(x) = C_{0} + C_{1}x + C_{2}x^{2} + \ldots + C_{n - k + 1}x^{n - k + 1}$$

其中 $C_{0} = (k - 1)!a_{k - 1} \neq 0,C_{1} = k!a_{k} = 0,C_{2} = \frac{(k + 1)!}{2!}a_{k + 1} \neq 0$

$f^{(k)}(x)$ 有n k- +1个互异的实根，设为 $x_{1},x_{2},\cdots,x_{n - k + 1}$ ，由于 $C_{0} \neq 0$ ，可见 $x_{1},x_{2},\cdots,x_{n - k + 1} \neq 0$

则多项式 $\varphi(x) = C_{n - k + 1} + C_{n - k}x + \cdots + C_{2}x^{n - k - 1} + C_{1}x^{n - k} + C_{0}x^{n - k + 1}$ 有互异的实根 $\frac{1}{x_{1}},\frac{1}{x_{2}},\cdots,\frac{1}{x_{n - k + 1}}$ 由罗尔定理知 $\varphi^{(n - k - 1)}(x) = (n - k - 1)!C_{2} + (n - k)!C_{1}x + \frac{(n - k + 1)!}{2!}C_{0}x^{2}$ 有不相等的二实根. 但 $C_{1} = 0$ 故 $(n - k - 1)!C_{2}\frac{(n - k + 1)!}{2!}C_{0} < 0$ ，即有 $a_{k - 1}a_{k + 1} < 0$

例 9 在 $( - \infty, + \infty)$ 上，函数 $f(x) = \sum_{k = 1}^{n}c_{k}e^{a_{k}x}$ 最多有几个不同的零点？这里 $a_{k}$ 为互不相同的实数，$c_{k}$ 为不同时等于零的实数.

分析 如果 $f(x) = \sum_{k = 1}^{n}c_{k}\mathbf{e}^{a_{k}x}$ 有p个不同实根，由罗尔定理 $f'(x) = \sum_{k = 1}^{n}c_{k}a_{k}e^{a_{k}x}$ 至少会有 $p - 1$ 个不同实根，但由于f( )x 与 $f'(x)$ 具有相同的形式，无法找到问题的解. 可是，如果考察 $g(x) = e^{- a_{n}x}f(x) =$ $\sum_{k = 1}^{n}c_{k}\mathbf{e}^{(a_{k} - a_{n})x}$ ，则 $g(x)$ 与f( )x 有相同的实根. 而 $g'(x) = \sum_{k = 1}^{n - 1}c_{k}(a_{k} - a_{n})e^{(a_{k} - a_{n})x}$ 与 $f(x)$ 有相同的形式，但项数少了一项. 如果 $p = n$ ，依次类推可得到 $me^{(a_{1} - a_{2})x} = 0(m \neq 1)$ ）至少有一个实根，但这是不可能的. 从而 $f(x) = 0$ 最多有n-1个实根.

解 方程f x( ) 0= 最多有n-1个不同的实根.

事实上，令 $g(x) = \sum_{k = 1}^{n}c_{k}e^{(a_{k} - a_{n})x}$ ，由于 \$ { } \^ { - a \_ { n } x } \$ ，则 $g(x) = e^{- a_{n}x}f(x)$ 与f( )x 有相同的零点.

若 $f(x) = 0$ 有n个不同的实根，由罗尔定理， $g'(x) = 0$ 至少有n-1个实根. 由于 $a_{k}(k = 1,2,\cdots,n)$ 为互不相同的实数，则 $g'(x)$ 与f( )x 有相同的形式，只是项数少1. 重复这种讨论，可知

$$\frac{d}{dx}\left( e^{- (a_{2} - a_{3})x}\ldots\frac{d}{dx}\left( e^{- (a_{n - 1} - a_{n})x}\frac{d}{dx}(e^{- a_{n}x}f(x)) \right) \right) = 0$$

至少有n n- - =( 1) 1个实根. 但上面方程为

$$me^{(a_{1} - a_{2})x} = 0,(m \neq 0)$$

显然没有实根. 从而f( )x 最多有n-1个不同零点.
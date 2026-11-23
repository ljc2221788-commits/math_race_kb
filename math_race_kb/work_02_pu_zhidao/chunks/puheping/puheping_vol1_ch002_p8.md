chars=8155 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第1章 函数、极限、连续 | part=8/8
因为 $f(x) \in C\lbrack a,b\rbrack,$ ，由最值定理知， $f(x)\# E\lbrack a,b\rbrack.$ M m上有最大值 最小值, ，即

$$\begin{matrix}
m \leq f(x) \leq M \Rightarrow mg(x) \leq f(x)g(x) \leq Mg(x) \\
 \Rightarrow \int_{a}^{b}mg(x)dx \leq \int_{a}^{b}f(x)g(x)dx \leq \int_{a}^{b}Mg(x)dx
\end{matrix}$$

若 $\int_{a}^{b}g(x)dx > 0.$ ，则 $m \leq \frac{\int_{a}^{b}f(x)g(x)dx}{\int_{a}^{b}g(x)dx} \leq M$ . 由介值定理知， $\exists\xi \in \lbrack a,b\rbrack$ 使得,

$$\frac{\int_{a}^{b}f(x)g(x)dx}{\int_{a}^{b}g(x)dx} = f(\xi)\quad\text{即}\quad\int_{a}^{b}f(x)g(x)dx = f(\xi)\int_{a}^{b}g(x)dx$$

若 $\int_{a}^{b}g(x)dx = 0,$ \*，由（ ）式知 $\int_{a}^{b}f(x)g(x)dx = 0$ , 则对 $\forall\xi \in \lbrack a,b\rbrack$ ，都有

$$\int_{a}^{b}f(x)g(x)dx = f(\xi)\int_{a}^{b}g(x)dx.$$

评注 该题的结论也叫积分第一中值定理. 当 $g(x) \equiv 1$ 时，就是通常的积分中值定理：

$$\int_{a}^{b}f(x)dx = f(\xi)(b - a).$$

习题 1.3

1.  设 $f(x) = \left\{ \begin{matrix}
    \ln\cos(x - 1) & x \neq 1 \\
    1 - \sin\frac{\pi}{2}x \\
    1, & x = 1
    \end{matrix} \right.\$ ( ) 1f x x=，问函数 在 处是否连续？若不连续，修改函数 $f(x)$

2.  求 $^{a,b}$ 的值，使函数 $f(x) = \left\{ \begin{matrix}
    \frac{\cos\pi x}{x^{2} + ax + b},x \neq \frac{1}{2} \\
    2,\quad\quad\quad x = \frac{1}{2}
    \end{matrix} \right.\$ 在 $x = \frac{1}{2}$ .处连续

3.  设 $f(x) = \left\{ \begin{matrix}
    x^{3} + ax + b \\
    2x^{3} + 3x^{2} - 1 \\
    c, & x = - 1
    \end{matrix} \right.\ ,x \neq - 1$ ，试确定 $a,b,c$ 的值使 f ( ) x 在 $x = - 1$ 连续.

4.  求 $f(x) = \lim_{t \rightarrow x}\left( \frac{\sin t}{\sin x} \right)^{\frac{x}{\sin t - \sin x}}$ .的间断点并指出其类型

5.  设函数 $f(x) = \left\{ \begin{matrix}
    \frac{\ln(1 + ax^{3})}{x - arcsinx}, & x < 0 \\
    6, & x = 0 \\
    \frac{e^{ax} + x^{2} - ax - 1}{xsin\frac{x}{4}}, & x > 0
    \end{matrix} \right.\$

问 a 为何值时f (x)在 $x = 0$ 处连续；a为何值时， $x = 0$ 是 $f(x)$ 的可去间断点？

6.  设 $\cdot f_{n}(x) = C_{n}^{1}\cos x - C_{n}^{2}\cos^{2}x + \cdots + ( - 1)^{n - 1}C_{n}^{n}\cos^{n}x,$ 求证 ：

（1） n对任意的自然数 ，方程 $f_{n}(x_{n}) = \frac{1}{2}$ 在区间 $\left( 0,\frac{\pi}{2} \right)$ 内仅有一根；

（2） 设 $x_{n} \in \left( 0,\frac{\pi}{2} \right)$ 满足 $f_{n}(x_{n}) = \frac{1}{2}$ ，则 $\lim_{x \rightarrow \infty}x_{n} = \frac{\pi}{2}.$

7.  设 $f \in C( - \infty, + \infty)$ ，试证：对一切 满足x $f(2x) = f(x)\mathbf{e}^{x}$ 的充分必要条件是 $f(x) = f(0)e^{x}$

8.  设 $f(x) \in C\lbrack 0,2\rbrack;$ ，且 $f(0) + f(1) + f(2) = 3,$ ，证明： $\exists\xi \in (0,2)$ 使 $f(\xi) = 1$

9.  设函数f( )x 在\[0,1\] 上非负连续，且 $f(0) = f(1) = 0$ . 证明：对实数 $a(0 < a < 1)$ ，必有 $\xi \in \lbrack 0,1)$ 使得 $f(a + \xi) = f(\xi)$

10. 依次求解下列问题：

（1）证明方程 $\mathbf{e}^{x} + x^{2n + 1} = 0$ 有唯一的实根 $x_{n}(n = 0,1,2,\cdots)$ ；

（2）证明 $\lim_{n \rightarrow \infty}x_{n}$ 存在，并求其值A；

（3）证明当 $n \rightarrow \infty$ 时， $x_{n} - A$ 与 $\frac{1}{n}$ 是同阶无穷小.

11. 设Ω 是定义在 $( - \infty, + \infty)$ 上某些连续函数所构成的集合，满足当 $f(x) \in \Omega$ 时，存在常数k，使得 $f(f(x)) = kx^{9}$ . 试确定常数k的取值范围.

12. 设函数 f( )x 在 $( - \infty, + \infty)$ 内连续，且 $f\lbrack f(x)\rbrack = x.$ 证明在 $( - \infty, + \infty)$ 内至少有一个 $x_{0}$ 满足$f(x_{0}) = x_{0}$

## 综合题 1

1.  求 $y = \sqrt[3]{x + \sqrt{1 + x^{2}}} + \sqrt[3]{x - \sqrt{1 + x^{2}}}$ 的反函数.

2.  设对∀x,y为实数，有 $\frac{f(x) + f(y)}{2} \leq f\left( \frac{x + y}{2} \right)$ 且 $f(x) \geq 0,f(0) = c$ ，证明： $f(x) = c$

3.  试构造一个整系数多项式 $ax^{2} + bx + c$ ，使它在(0,1)上有两个相异的根，同时给出a是满足所述条件的最小正整数，并证明之.

4.  炮弹击中距地面高度为h 的正在飞行的飞机. 已知炮弹在地面上发射时有初速度V，大炮位置及其仰角都是未知的. 试推断大炮位于一圆内，其圆心在飞机的正下方，半径是 $(V/g)\sqrt{V^{2} - 2gh}$ （忽略大气阻力）.

5.  设 $a_{1},a_{2},\cdots,a_{n}$ 为非负实数，试证： $\left| \sum_{k = 1}^{n}a_{k}\sin kx \right|$ \|sin \|x≤ 的充分必要条件为 $\sum_{k = 1}^{n}ka_{k} \leq 1$

6.  是否存在自然数n使得式子 $(2 + \sqrt{2})^{n}$ 的值的小数部分大于0.99 9... .

$$0.\underset{2014\text{个}9}{\underbrace{99\cdots 9}}$$

7.  设 $a_{1} = \sqrt{\frac{1}{2}},a_{n} = \sqrt{\frac{1 + a_{n - 1}}{2}}(n = 2,3,\cdots)$ ，求极限 $\lim_{n \rightarrow \infty}a_{1}a_{2}\cdots a_{n}$

8.  计算极限 $\lim_{x \rightarrow \infty}\sum_{k = 0}^{n}( - 1)^{k}C_{n}^{k}\sqrt{x^{2} + k}$

9.  设 $a_{n} = \sum_{k = 0}^{n}\ln C_{n + 1}^{k}/n^{2}$ ，求 $\lim_{n \rightarrow \infty}a_{n}$

10. 设 $x_{1} > 0,x_{n + 1} = \ln(1 + x_{n}),n = 1,2,\cdots$ ，证明： $\lim_{n \rightarrow \infty}x_{n} = 0$ 且 $x_{n} \sim \frac{2}{n}(n \rightarrow + \infty)$

11. 给定一个序列 $\{ x_{n}\}(n = 1,2,\cdots)$ 且具有性质 $\lim_{n \rightarrow \infty}(x_{n} - x_{n - 2}) = 0$ ，证明： $\lim_{n \rightarrow \infty}\frac{x_{n} - x_{n - 1}}{n} = 0$

12. 设 $a_{1} = 1,a_{k} = k(a_{k - 1} + 1)(k = 2,3,\cdots)$ ，求极限 $\lim_{n \rightarrow \infty}\prod_{k = 1}^{n}\left( 1 + \frac{1}{a_{k}} \right)$

13. 设 $b_{n} = \sum_{k = 0}^{n}\frac{1}{C_{n}^{k}}(n = 1,2,\cdots).$ . 证明：（1） $b_{n} = \frac{n + 1}{2n}b_{n - 1} + 1(n = 2,3,\cdots)$ ；（2） $\lim_{n \rightarrow \infty}b_{n} = 2.$

14. 设 $f_{1}(x) = x,f_{2}(x) = x^{x},f_{3}(x) = x^{x^{x}},\cdots,f_{n}(x) = x^{x^{\cdots^{x}}}\}\overset{}{*}n\cdots\Gamma$ . 求极限 $\lim_{x \rightarrow 0^{+}}f_{n}(x)$

15. 设 $x_{1} = 2,x_{2} = 2 + \frac{1}{x_{1}},\cdots,x_{n + 1} = 2 + \frac{1}{x_{n}},\cdots$ ，求证： $\lim_{n \rightarrow \infty}x_{n}$ 存在，并求其值.

$$\sqrt{7},\sqrt{7 - \sqrt{7}},\sqrt{7 - \sqrt{7 + \sqrt{7}}},\sqrt{7 - \sqrt{7 + \sqrt{7 - \sqrt{7}}}},\ldots$$

17. 一数列由递推公式 $u_{1} = b,u_{n + 1} = u_{n}^{2} + (1 - 2a)u_{n} + a^{2}(n = 1,2,\cdots)$ 所确定. 当a ,b 满足何种关系时，数列 $\left\{ u_{n} \right\}$ 收敛？它的极限是何值？

18. 序列 $\{ x_{n}\}$ 对一切m与n满足条件0≤ $x_{n + m} \leq x_{n} + x_{m}$ . 证明：序列 $\left\{ \frac{x_{n}}{n} \right\}$ 收敛.

19. 设 $x_{1},x_{2},\cdots$ 是非负序列，满足 $x_{n + 1} \leq x_{n} + \frac{1}{n^{2}}(n = 1,2,\cdots)$ . 证明： $\lim_{n \rightarrow \infty}x_{n}$ 存在.

20. 设 a ＞ 0 ，求证 $\lim_{n \rightarrow \infty}\sum_{s = 1}^{n}\left( \frac{a + s}{n} \right)^{n}$ 介于 \$ { } \^ { a }\$ 与 $e^{a + 1}$ 之间.

21. 设 $\cdot u_{n} = 1 + \frac{1}{2} - \frac{2}{3} + \frac{1}{4} + \frac{1}{5} - \frac{2}{6} + \cdots + \frac{1}{3n - 2} + \frac{1}{3n - 1} - \frac{2}{3n};$ , 求 $\lim_{n \rightarrow \infty}u_{n}$

22. 求极限：（1） \$ \_ { n } { { n } } { \[ n ( n + 1 ) ( n + 2 ) ( 2 n - 1 ) } \$ ；（2） $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\frac{e^{\overline{n}}}{n + \frac{1}{k}}.$

23. 设 $0 < x_{l} < 1$ 而 $x_{n + 1} = x_{n}(1 - x_{n}),n = 1,2,\cdots$ . 求证： $\lim_{n \rightarrow \infty}nx_{n} = 1$

24. 设\[ \]x 为不超x的最大整数，记 $\{ x\} = x - \lbrack x\rbrack$ . 求极限 $\lim_{n \rightarrow \infty}\{(2 + \sqrt{3})^{n}\}$

25. 设实函数f( )x 定义于 $0 < x < 1$ ，以 f( ) ( )x o x= 表示当 x → 0 时 $\frac{f(x)}{x} \rightarrow 0$

试证以下论断：若 $\lim_{x \rightarrow 0}f(x) = 0$ 以及 $f(x) - f\left( \frac{x}{2} \right) = o(x)$ ，则 $f(x) = o(x)$

26. 对于实数对 ( , )x y ，定义数列 $\left\{ a_{n} \right\}$ ，其中 $a_{0} = x,a_{n + 1} = \frac{a_{n}^{2} + y^{2}}{2}(n = 0,1,2,\cdots)$ . 设区域$D = \{(x,y)\}$ \|使得数列 $\left\{ a_{n} \right\}$ 收敛}，求D 的面积.

27. 设 $a_{1},b_{1}$ 是任意取定的实数，令

$$a_{n} = \int_{0}^{1}\max(b_{n - 1},x)dx,b_{n} = \int_{0}^{1}\min(a_{n - 1},x)dx,n = 2,3,4,\ldots$$

证明数列 $\{ a_{n}\},\{ b_{n}\}$ 都收敛，并求 $\lim_{n \rightarrow \infty}a_{n}$ 和 $\lim_{n \rightarrow \infty}b_{n}$

28. 空气通过盛有 ${CO}_{2}$ 吸收剂的圆柱形器皿，已知它吸收 ${CO}_{2}$ 的量与 ${CO}_{2}$ 的百分浓度及吸收层厚度成正比. 今有 ${CO}_{2}$ 含量为8%的空气，通过厚度为10厘米的吸收层，其 ${CO}_{2}$ 含量为2%. 问：

（1）若通过的吸收层厚度为30厘米，出口处空气中 ${CO}_{2}$ 的含量是多少？

（2）若要使出口处空气中 ${CO}_{2}$ 的含量为1%，其吸收层厚度应为多少？

29. 求证方程 $x^{n} + x^{n - 1} + \ldots + x^{2} + x = 1\ (n = 2,3,4,\cdots)$ 在(0,1)内必有唯一实根 $x_{n}$ ，并求 $\lim_{n \rightarrow \infty}x_{n}$

## 30. 设有一实值连续函数，对于所有的实数x和y 满足函数方程

$f\left( \sqrt{x^{2} + y^{2}} \right) = f(x)f(y)$ f(1) 2及 = ，证明： $f(x) = 2^{x^{2}}$

31. 对于每一个 $\ bx > \ be^{e}$ ，归纳定义一个数列， $u_{0},u_{1},u_{2},\cdots$ 如下： $u_{0} = \mathsf{e}\ ,\ u_{n + 1} = \log_{u_{\star}}x\ (n = 0,1,2,\cdots)$ 证明：该数列收敛，记 $g(x) = \lim_{n \rightarrow \infty}u_{n}$ ，并且 $\mathbf{x} > e^{e}$ 时 $g(x)$ 是连续的.

32. 设f( )x 是连续函数，使得对所有的x都有 $f(2x^{2} - 1) = 2xf(x)$ 成立. 证明：对于 $- 1 \leq x \leq 1$ 恒有 $f(x) = 0$

33. 设 $f(x),g(x)$ 在闭区间\[ , \]a b 上连续，并有数列 $\{ x_{n}\} \subset \lbrack a,b\rbrack$ ，使得 $f(x_{n + 1})\  = g(x_{n}),n = 1,2,\cdots$ 证明存在一点 $x_{0}$ ，使得 $f(x_{0}) = g(x_{0})$ .

34. 设 $f:\lbrack 0,1\rbrack\lbrack 0,1\rbrack$ 为连续函数， $f(0) = 0,f(1) = 1,f\lbrack f(x)\rbrack = x.$ 证明： $f(x) = x.$

35. 定义在R 上的函数 f 满足：f 在 $x = 0$ 连续，且对 $x,y \in \mathbf{R}$ 有 $f(x + y) = f(x) + f(y)$ . 证明：$\forall x \in \mathbf{R},f(x) = xf(1)$

36. 函数 $f(x)$ 在半直线 $\lbrack 0, + \infty)$ 上有定义且一致连续，已知 $\lim_{n\infty}f(x + n) = 0(n$ 为自然数）对任何x≥0成立. 证明： $\lim_{x \rightarrow \infty}f(x) = 0$
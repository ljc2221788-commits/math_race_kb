chars=11614 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=1/11
<!-- src_book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | volume=vol2 | chapter=# 第8章 无穷级数 -->
# 第8章 无穷级数

知识结构

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId122.jpg){width="6.0in" height="3.5978641732283463in"}

8.1 常数项级数

常数项级数的敛散性与和是级数研究中最基本的问题，将函数项级数中的变量相对固定，都可视为常数项级数。级数是否收敛表现为其部分和数列是否有极限，所以在第1章中有关数列极限的理论与方法对本节内容的学习是很有帮助的。

## 1. 正项级数

正项级数的显著特点是其部分和数列 $\{ S_{n}\}$ 单调增加. 因此, 级数是否收敛就取决于 $\{ S_{n}\}$ 是否有上界. 基于这个原理就产生了很多审敛法 (充分条件). 读者要熟记各种方法的条件与结论以及所适用的类型, 做到知识的灵活应用.

正项级数 $\sum_{n = 1}^{\infty}u_{n}$ 的敛散性判定常按以下步骤进行:

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId125.jpg){width="6.0in" height="4.723403324584427in"}

比较审敛法中两个常用的标准:

几何级数 $\sum_{n = 1}^{\infty}ar^{n - 1} = \left\{ \begin{aligned}
 & \frac{a}{1 - r},|r| < 1 \\
 & 发散,|r| \geq 1
\end{aligned} \right.\$ ；p 级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{p}}\left\{ \begin{aligned}
 & 收敛,p > 1 \\
 & 发散,p \leq 1
\end{aligned} \right.\$

例1 判别下列级数的敛散性：(1) $\sum_{n = 1}^{\infty}\frac{n^{n + \frac{1}{n}}}{\left( n + \frac{1}{n} \right)^{n}}$ ; (2) $\sum_{n = 3}^{\infty}\frac{\ln^{q}n}{n^{p}}(p,q > 0)$ .

分析（1）由于 $n^{\frac{1}{n}} \rightarrow 1$ ，则其通项 $u_{n} \sim \left( 1 + \frac{1}{n^{2}} \right)^{- n}$ ，属于 $1^{\infty}$ 型，其极限不为0.

（2）通项趋于0，但比值法失效. 由于 $\frac{\ln^{q}n}{n^{p}}$ 趋于0的快慢主要由 $p$ 值的大小来确定，而与 $q$ 值的关系甚微，所以会想到与 $p$ 级数作比较. 解（1） $u_{n} = \frac{n^{n} \cdot n^{\frac{1}{n}}}{\left( n + \frac{1}{n} \right)^{n}} = \frac{n^{\frac{1}{n}}}{\left( 1 + \frac{1}{n^{2}} \right)^{n}},$ 由于 $\lim_{n \rightarrow \infty}n^{\frac{1}{n}} = 1,\lim_{n \rightarrow \infty}\left( 1 + \frac{1}{n^{2}} \right)^{n} = \lim_{n \rightarrow \infty}\left\lbrack \left( 1 + \frac{1}{n^{2}} \right)^{n^{2}} \right\rbrack^{\frac{1}{n}} = e^{0} = 1.$ 所以 $\lim_{n \rightarrow \infty}u_{n} = 1 \neq 0$ ，级数发散.

$$p > 1$$

$$r:1 < r < p$$

$$\lim_{n \rightarrow \infty}\left( \frac{\ln^{q}n}{n^{p}}/\frac{1}{n^{r}} \right) = \lim_{n \rightarrow \infty}\frac{\ln^{q}n}{n^{p - r}} = 0,$$

因为级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{r}}$ 收敛，所以原级数收敛.

当 $p \leq 1$ 时， $\lim_{n \rightarrow \infty}\left( \frac{\ln^{q}n}{n^{p}}/\frac{1}{n} \right) = \lim_{n \rightarrow \infty}n^{1 - p}\ln^{q}n = + \infty$ 。因为 $\sum_{n = 1}^{\infty}\frac{1}{n}$ 发散，所以原级数发散。

评注（1）级数是否收敛取决于其通项趋于零的速度. 若通项是 $1^{\infty}$ 类型，则其极限一般不会为零，级数是发散的；

(2) 若通项是 $\frac{1}{n^{p}}(p > 0)$ 的同阶或低阶无穷小, 则不适宜用比值 (根值) 法判定 (比值极限总是 1,失效), 常用比较或其他审敛法. 一般说来, 如果级数的通项 $u_{n}$ 是仅由 $n$ 的对数函数、三角函数、幂函数等构成的分式, 则级数的敛散性都不适宜用比值 (根值) 法判定.

例 2 判别下列级数的敛散性: (1) $\frac{1}{3} + \frac{1}{3\sqrt{3}} + \frac{1}{3\sqrt{3}\sqrt[3]{3}} + \cdots + \frac{1}{3\sqrt{3}\sqrt[3]{3}\cdots\sqrt[n]{3}};$ (2) $\sum_{n = 1}^{\infty}\frac{\ln(n!)}{n^{\alpha}}.$

分析 易验证两道题都不宜用比值法或根值法（极限为 1），可考虑用比较审敛法.

解（1） $u_{n} = \frac{1}{3^{\frac{1 + \frac{1}{2} + \cdots + \frac{1}{n}}{n}}}$ 方法1由 $\frac{1}{n} > \ln\left( 1 + \frac{1}{n} \right)$ ，有 $1 + \frac{1}{2} + \ldots + \frac{1}{n} > \ln(1 + 1) + \ln\left( 1 + \frac{1}{2} \right) + \ldots + \ln\left( 1 + \frac{1}{n} \right) = \ln 2 + \ln\frac{3}{2} + \ldots + \ln\frac{n + 1}{n} = \ln(n + 1)$ $u_{n} < \frac{1}{3^{\ln(1 + n)}} < \frac{1}{3^{\ln n}} = \frac{1}{e^{\ln n \cdot \ln 3}} = \frac{1}{n^{\ln 3}},$

由于 $\ln 3 > 1$ ，级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{\ln 3}}$ 收敛，所以 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

方法 2 由于 $\lim_{n \rightarrow \infty}\left( 1 + \frac{1}{2} + \cdots + \frac{1}{n} - \ln n \right) = C$ （C 为欧拉常数，见 1.2 例 4），则

$$\lim_{n \rightarrow \infty}\frac{u_{n}}{1/3^{\ln n}} = \frac{1}{3^{\lim_{n \rightarrow \infty}\left( 1 + \frac{1}{2} + \cdots + \frac{1}{n} - \ln n \right)}} = \frac{1}{3^{C}},$$

由于 $\sum_{n = 1}^{\infty}\frac{1}{3^{\ln n}} = \sum_{n = 1}^{\infty}\frac{1}{n^{\ln 3}}$ 收敛，所以 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

(2) $u_{n} = \frac{\ln 1 + \ln 2 + \cdots + \ln n}{n^{\alpha}}$ ，由于

$$\frac{n - 2}{n^{\alpha}} < u_{n} < \frac{n\ln n}{n^{\alpha}} = \frac{\ln n}{n^{\alpha - 1}}$$

当 $\alpha \leq 2$ 时，级数 $\sum_{n = 1}^{\infty}\frac{n - 2}{n^{\alpha}}$ 发散，所以 $\sum_{n = 1}^{\infty}u_{n}$ 发散；

当 $\alpha > 2$ 时，由例1中（2）知，级数 $\sum_{n = 1}^{\infty}\frac{\ln n}{n^{\alpha - 1}}$ 收敛，所以 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.

评注 使用比较审敛法的关键在于选取适当的比较标准，这可通过对级数一般项的适当放缩去寻找，或通过同阶（等价）无穷小（大）去寻找.

例 3 研究级数 $\sqrt{2} + \sqrt{2 - \sqrt{2}} + \sqrt{2 - \sqrt{2 + \sqrt{2}}} + \sqrt{2 - \sqrt{2 + \sqrt{2 + \sqrt{2}}}} + \cdots$ 的收敛性.

分析 该级数的通项难以表示成 n 的显函数形式，但很容易找到相邻两项之间的关系，所以用比值法是首选.

解 令 $A_{1} = \sqrt{2},A_{n} = \sqrt{2 + A_{n - 1}}(n = 1,2,\ldots)$ ，则原级数可表示为 $\sqrt{2} + \sum_{n = 1}^{\infty}\sqrt{2 - A_{n}}$ .

$\{ A_{n}\}$ 单调增加且有上界2，则存在极限，设 $\lim_{n \rightarrow \infty}A_{n} = a$ ，在 $A_{n} = \sqrt{2 + A_{n - 1}}$ 的两边取极限得 $a = \sqrt{2 + a} \Rightarrow a = 2$ ：

由比值审敛法可知

$\lim_{n \rightarrow \infty}\frac{\sqrt{2 - A_{n + 1}}}{\sqrt{2 - A_{n}}} = \lim_{n \rightarrow \infty}\frac{\sqrt{2 - \sqrt{2 + A_{n}}}}{\sqrt{2 - A_{n}}} = \lim_{n \rightarrow \infty}\frac{1}{\sqrt{2 + \sqrt{2 + A_{n}}}} = \frac{1}{2} < 1$ ，原级数收敛.

例4 设正项级数 $\{ a_{n}\}$ 满足条件： $\lim_{n \rightarrow \infty}\frac{\ln a_{n}}{\ln n} = q$ ，证明：当 $q < - 1$ 时，级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛；当 $q > - 1$ 时，级数 $\sum_{n = 1}^{\infty}a_{n}$ 发散.

分析 对极限 $\lim_{n \rightarrow \infty}\frac{\ln a_{n}}{\ln n} = q$ 用定义来描述就是一组双边不等式，由此可得到 $a_{n}$ 的双边估计，可用比较审敛法判定.

解 由 $\lim_{n \rightarrow \infty}\frac{\ln a_{n}}{\ln n} = q$ ，对 $\forall\varepsilon > 0$ ， $\exists N > 0$ ，当 $n > N$ 时，有

$$q - \varepsilon < \frac{\ln a_{n}}{\ln n} < q + \varepsilon,\quad\text{即}\frac{1}{n^{- q + \varepsilon}} < a_{n} < \frac{1}{n^{- (q + \varepsilon)}}.$$

当 $q < - 1$ 时，取 $\varepsilon > 0$ ，且使 $q + \varepsilon < - 1$ ，即 $- (q + \varepsilon) > 1$ ，此时级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{- (q + \varepsilon)}}$ 收敛，所以 $\sum_{n = 1}^{\infty}a_{n}$ 收敛.

当 $q > - 1$ ，即 $- q < 1$ ，取 $\varepsilon > 0$ ，且使 $- q + \varepsilon < 1$ ，此时级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{- q + \varepsilon}}$ 发散，所以 $\sum_{n = 1}^{\infty}a_{n}$ 发散.

例 5 对于 x \> 1，证明级数 $\frac{x}{x + 1} + \frac{x^{2}}{(x + 1)(x^{2} + 1)} + \frac{x^{4}}{(x + 1)(x^{2} + 1)(x^{4} + 1)} + \cdots$ 收敛，并求级数的和.

分析 若能求出求级数的和也就回答了级数的收敛性问题. 为此可考虑部分和的极限, 将部分和化为有限运算形式是问题的关键.

解 级数的前 n 项和为

$$\begin{aligned}
S_{n} & = \frac{x}{x + 1} + \frac{x^{2}}{(x + 1)(x^{2} + 1)} + \ldots + \frac{x^{2^{n}}}{(x + 1)(x^{2} + 1)\cdots(x^{2^{n}} + 1)} \\
\frac{S_{n}}{x - 1} & = \frac{x}{x^{2} - 1} + \frac{x^{2}}{x^{4} - 1} + \ldots + \frac{x^{2^{n}}}{x^{2^{n + 1}} - 1} \\
 & = \left( \frac{1}{x - 1} - \frac{1}{x^{2} - 1} \right) + \left( \frac{1}{x^{2} - 1} - \frac{1}{x^{4} - 1} \right) + \ldots + \left( \frac{1}{x^{2^{n}} - 1} - \frac{1}{x^{2^{n + 1}} - 1} \right) = \frac{1}{x - 1} - \frac{1}{x^{2^{n + 1}} - 1}.
\end{aligned}$$

所以 $\lim_{n \rightarrow \infty}S_{n} = \lim_{n \rightarrow \infty}\left( 1 - \frac{x - 1}{x^{2^{n + 1}} - 1} \right) = 1$ ，故级数收敛，其和为1.

评注 求数项级数的和通常有以下四种方式:

$1^{0}$ 利用级数和的定义，即部分和的极限（缩项法、夹逼法则等）;

$2^{0}$ 转化为定积分计算（见 1.2 节）;

$3^{0}$ 利用已知的级数和公式（见8.1例24，8.2例12）;

$4^{0}$ 利用函数项级数（特别是幂级数）的和函数计算（见8.2例11、13）.

例 6 设 $m \geq 1$ 为正整数， $a_{n}$ 是 $(1 + x)^{n + m}$ 中 $x^{n}$ 的系数，证明级数 $\sum_{n = 0}^{\infty}\frac{1}{a_{n}}$ 收敛，并求其和.

分析 写出 $a_{n}$ 的表达式，用 "缩项法" 化简级数的部分和再求极限.

解

$$\begin{matrix}
a_{n} = C_{n + m}^{n} = \frac{(n + 1)\cdots(n + m)}{m!},\quad\sum_{n = 0}^{\infty}\frac{1}{a_{n}} = m!\sum_{n = 0}^{\infty}\frac{1}{(n + 1)(n + 2)\cdots(n + m)} \\
S_{n} = \sum_{k = 0}^{n - 1}\frac{1}{(k + 1)(k + 2)\cdots(k + m)} = \frac{1}{m - 1}\sum_{k = 0}^{n - 1}\left\lbrack \frac{1}{(k + 1)\cdots(k + m - 1)} - \frac{1}{(k + 2)\cdots(k + m)} \right\rbrack \\
 = \frac{1}{m - 1}\left( \frac{1}{1 \cdot 2\cdots(m - 1)} - \frac{1}{(n + 1)\cdots(n + m - 1)} \right) \rightarrow \frac{1}{(m - 1) \cdot (m - 1)!}(n \rightarrow \infty)
\end{matrix}$$

所以 $\sum_{n = 0}^{\infty}\frac{1}{a_{n}} = \frac{m}{m - 1}.$

评注 注意拆分式:

$$\frac{1}{(k + 1)(k + 2)\cdots(k + m)} = \frac{1}{(k + 1)\cdots(k + m - 1)} - \frac{1}{(k + 2)\cdots(k + m)}$$

对部分和的缩项是很有用的.

例7 设数列 $\{ a_{n}\}$ 是单调的，而且 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，试证： $\sum_{n = 1}^{\infty}n(a_{n} - a_{n + 1})$ 收敛.

分析 易得所证级数的部分和为 $S_{n} = \sum_{k = 1}^{n}a_{k} - na_{n + 1}$ ，所以只需证明 $na_{n + 1}$ 有极限

解 因 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，故 $\lim_{n \rightarrow \infty}a_{n} = 0$ 。又因数列 $\{ a_{n}\}$ 单调，所以有

$$a_{1} \geq a_{2} \geq a_{3} \geq \ldots \geq a_{n} \geq \ldots \geq 0\quad\text{或有}\quad a_{1} \leq a_{2} \leq a_{3} \leq \ldots \leq a_{n} \leq \ldots \leq 0$$

对第二种情形我们可以改变每项的符号而转化为一种. 于是只需考虑第一种情形而不失一般性.

令 $S_{n} = \sum_{k = 1}^{n}k(a_{k} - a_{k + 1})$ ，则

$$S_{n} = a_{1} + a_{2}(2 - 1) + \ldots + a_{n}(n - (n - 1)) - na_{n + 1} = \sum_{k = 1}^{n}a_{k} - na_{n + 1}(*)$$

因 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，由柯西准则推知 $\lim_{n \rightarrow \infty}(a_{n} + a_{n + 1} + \cdots + a_{2n}) = 0$ 。但 $a_{n} + a_{n + 1} + \cdots + a_{2n} \geq na_{2n}$ ，故 $\lim_{n \rightarrow \infty}2na_{2n} = 0$ ，由此得 $\lim_{n \rightarrow \infty}na_{n + 1} = 0$ 。

在（\*）式两边取极限，并注意 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，所以 $\lim_{n \rightarrow \infty}S_{n}$ 存在，原级数收敛.

例8 设 $\sum_{n = 1}^{\infty}\ln n(n + 1)^{a}(n + 2)^{b}$ ，问 $a,b$ 取何值时该级数收敛.

分析 可以有不同思路. 一是利用对数的性质化简部分和, 再讨论极限存在的情况; 二是利用泰勒公式将级数的通项展开, 再用比较法作讨论.

解 方法1 若级数收敛，则 $a_{n} = \ln n(n + 1)^{a}(n + 2)^{b} \rightarrow 0$ ， $(n \rightarrow \infty)$ ，必有 $a + b = - 1$

又

$$\begin{matrix}
\sum_{n = 1}^{\infty}\ln n(n + 1)^{a}(n + 2)^{b} = \sum_{n = 1}^{\infty}\ln\frac{n}{n + 1}\left( \frac{n + 2}{n + 1} \right)^{b} \\
 = \lim_{n \rightarrow \infty}\ln\left( \frac{1}{2} \cdot \frac{3}{2}\ldots\frac{n}{n + 1} \right)\left( \frac{3}{2} \cdot \frac{4}{3}\ldots\frac{n + 2}{n + 1} \right)^{b} \\
 = \lim_{n \rightarrow \infty}\ln\left( \frac{1}{n + 1} \right)\left( \frac{n + 2}{2} \right)^{b}
\end{matrix}$$

上面极限存在的充要条件是 b=1 。代入(\*)式得 a=-2 。

方法 2 将级数的通项变形，并由泰勒公式得

$$\begin{matrix}
u_{n} = \ln n(n + 1)^{a}(n + 2)^{b} = \ln n + a\ln(n + 1) + b\ln(n + 2) \\
 = (1 + a + b)\ln n + a\ln\left( 1 + \frac{1}{n} \right) + b\ln\left( 1 + \frac{2}{n} \right) \\
 = (1 + a + b)\ln n + a\left( \frac{1}{n} - \frac{1}{2n^{2}} + o\left( \frac{1}{n^{2}} \right) \right) + b\left( \frac{2}{n} - \frac{1}{2}\left( \frac{2}{n} \right)^{2} + o\left( \frac{1}{n^{2}} \right) \right) \\
 = (1 + a + b)\ln n + (a + 2b)\frac{1}{n} - \frac{1}{2}(a + 4b)\frac{1}{n^{2}} + o\left( \frac{1}{n^{2}} \right)
\end{matrix}$$

当且仅当 $1 + a + b = 0,a + 2b = 0$ ，即 $a = - 2$ ， $b = 1$ 时， $- u_{n} \sim \frac{1}{n^{2}}$ ，而级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{2}}$ 收敛，知原级数收敛.

评注 利用泰勒公式展开的目的是要找到通项 $u_{n}$ 关于无穷小 $\frac{1}{n}$ 的阶 $p$ ，以便于与 $\frac{1}{n^{p}}$ 作比较。确定通项 $u_{n}$ 关于无穷小 $\frac{1}{n}$ 的阶的常用方法是：等价无穷小，泰勒公式。

例 9 设实常数 $\alpha > 1$ ，证明：级数 $\sum_{n = 1}^{\infty}\frac{n}{1^{\alpha} + 2^{\alpha} + \cdots + n^{\alpha}}$ 收敛.

分析 利用极限公式 $\lim_{n \rightarrow \infty}\frac{1}{n}\sum_{k = 1}^{n}a_{k} = \lim_{n \rightarrow \infty}a_{n}$ 容易看出 $\frac{n}{1^{\alpha} + 2^{\alpha} + \cdots + n^{\alpha}}$ 是 $\frac{1}{n^{\alpha}}$ 的同价无穷小，所以级数收敛.

解 因为

$$\begin{aligned}
\lim_{n \rightarrow \infty} & \left( \frac{n}{1^{\alpha} + 2^{\alpha} + \cdots + n^{\alpha}}/\frac{1}{n^{\alpha}} \right) = \lim_{n \rightarrow \infty}\frac{1}{\left\lbrack \left( \frac{1}{n} \right)^{\alpha} + \left( \frac{2}{n} \right)^{\alpha} + \cdots + \left( \frac{n}{n} \right)^{\alpha} \right\rbrack\frac{1}{n}} \\
 & = \frac{1}{\lim_{n \rightarrow \infty}\sum_{i = 1}^{n}\left( \frac{i}{n} \right)^{\alpha} \cdot \frac{1}{n}} = \frac{1}{\int_{0}^{1}x^{\alpha}dx} = \frac{1}{\frac{1}{\alpha + 1}} = \alpha + 1.
\end{aligned}$$

由于 $\alpha > 1$ 时级数级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{\alpha}}$ 收敛，由比较审敛法知原级数收敛.

例 10 设级数 $\sum_{n = 1}^{\infty}u_{n}$ 的各项 $u_{n} > 0,n = 1,2,\cdots,\{ v_{n}\}$ 为一正实数列，记 $a_{n} = \frac{u_{n}v_{n}}{u_{n + 1}} - v_{n + 1}$ . 如果 $\lim_{n \rightarrow \infty}a_{n} = a$ ，且 a 为有限正数或正无穷，则 $\sum_{n = 1}^{\infty}u_{n}$ 收敛.
chars=11686 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第1章 函数、极限、连续 | part=6/8
1解 1n nx x \-- = 1 2( )2 n n x x - - - = 2 2 3 ( ) n n x x - - - = =... 2 2 1 ( ) 3x x - = 2

各式相加得

$$x_{n} - x_{1} = 3\left\lbrack 1 - \frac{1}{2} + \frac{1}{2^{2}} + \ldots + \left( - \frac{1}{2} \right)^{n - 2} \right\rbrack$$

所以

$$\lim_{n \rightarrow \infty}x_{n} = \sum_{n = 2}^{\infty}3\left( - \frac{1}{2} \right)^{n - 2} + x_{1} = \frac{3}{1 + \frac{1}{2}} + 1 = 3.$$

评注 若本例采用先证明 $\lim_{n \rightarrow \infty}x_{n}$ 存在，再对等式两边取极限的方法，则无法求得极限值

例 45 已知 $x_{0} = 1$ $x_{1} = \frac{1}{x_{0}^{3} + 4},\cdots,x_{n + 1} = \frac{1}{x_{n}^{3} + 4}$ ，求证：

（1）数列 $\{ x_{n}\}$ 收敛；（2） $\{ x_{n}\}$ 的极限值a是方程 $x^{4} + 4x - 1 = 0$ 的唯一正根.

分析 易证明数列 $\{ x_{n}\}$ 不具有单调性，所以不便于直接用单调有界原理作证明. 但容易证明级数$\sum_{n = 0}^{\infty}(x_{n + 1} - x_{n})$ 绝对收敛，从而得到数列 $\{ x_{n}\}$ 收敛.

证明 （1）易知 $0 < x_{n} < 1$ , 且有

$$\begin{aligned}
\left| x_{n + 1} - x_{n} \right| & = \left| \frac{1}{x_{n}^{3} + 4} - \frac{1}{x_{n - 1}^{3} + 4} \right| = \frac{\left| x_{n}^{3} - x_{n - 1}^{3} \right|}{(x_{n}^{3} + 4)(x_{n - 1}^{3} + 4)} \\
 & < \frac{\left| x_{n} - x_{n - 1} \right|\left| x_{n}^{2} + x_{n}x_{n - 1} + x_{n - 1}^{2} \right|}{4^{2}} < \frac{3\left| x_{n} - x_{n - 1} \right|}{16}
\end{aligned}$$

$$< \left( \frac{3}{16} \right)^{2}\left| x_{n - 1} - x_{n - 2} \right| < \ldots < \left( \frac{3}{16} \right)^{n}\left| x_{1} - x_{0} \right| = \frac{4}{5}\left( \frac{3}{16} \right)^{n}.$$

因为 $\sum_{n = 0}^{\infty}\left( \frac{3}{16} \right)'$ 收敛，所以 $\sum_{n = 0}^{\infty}(x_{n + 1} - x_{n})$ 收敛（绝对收敛），其部分和为 $S_{n} = x_{n + 1} - x_{0}$ . 故 $\{ x_{n}\}$ 收敛 .（2）令 $\lim_{n \rightarrow \infty}x_{n} = a$ ，由 $0 < x_{n} < 1$ ，知 $0 \leq a \leq 1$

由 $x_{n + 1} = \frac{1}{x_{n}^{3} + 4}$ 取极限得 $a = \frac{1}{a^{3} + 4},$ ，显然 $a \neq 0$ ，所以a是方程 $x^{4} + 4x - 1 = 0$ 的正根.

再由 $\left( x^{4} + 4x - 1 \right)' = 4x^{3} + 4 > 0,x \in \lbrack 0,1\rbrack$ ，知 $f(x) = x^{4} + 4x - 1$ 在\[0,1\]上严格单调增加，故根唯一.

评注 （1）数列 $\{ x_{n}\}$ 与级数 $\sum_{n = 1}^{\infty}(x_{n + 1} - x_{n})$ 有相同的敛散性. 要善于利用两者间的相互转化

（2）该题还可用以下两种方法证明有极限：

$1^{0}$ 数列的偶数项单调减少，奇数项单调增加. 用单调有界原理判定其奇、偶数项均有极限，再说明两极限相同.

$2^{0}$ 利用介值定理及函数的单调性说明方程 $x^{4} + 4x - 1 = 0$ 在区间(0, 1)内有唯一根，设为a. 则有

$$\left| x_{n} - a \right| = \left| \frac{1}{x_{n - 1}^{3} + 4} - \frac{1}{a^{3} + 4} \right| < \frac{3}{16}\left| x_{n - 1} - a \right| < \ldots < \left( \frac{3}{16} \right)^{n - 1}\left| x_{1} - a \right| \rightarrow 0(n \rightarrow \infty).$$

例 46 求证 $\lim_{n\infty}\frac{(2n - 1)!!}{(2n)!!} = 0.$

分析 只需证明 $\lim_{n\infty}\frac{(2n)!!}{(2n - 1)!!} = \infty$ . 取对数，可得到一个发散的正项级数

证明 方法1 记 $x_{n} = \frac{(2n - 1)!!}{(2n)!!} = \frac{1}{2} \cdot \frac{3}{4} \cdot \frac{5}{6} \cdot \cdots\frac{2n - 1}{2n}$

则

$$\begin{matrix}
\frac{1}{x_{n}} = \prod_{k = 1}^{n}\frac{2k}{2k - 1} = \prod_{k = 1}^{n}\left( 1 + \frac{1}{2k - 1} \right) = e^{\sum_{k = 1}^{n}\ln\left( 1 + \frac{1}{2k - 1} \right)}, \\
\lim_{n \rightarrow \infty}\frac{1}{x_{n}} = e^{\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\ln\left( 1 + \frac{1}{2k - 1} \right)},
\end{matrix}$$

因为 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\ln\left( 1 + \frac{1}{2k - 1} \right) = \sum_{n = 1}^{\infty}\ln\left( 1 + \frac{1}{2n - 1} \right)$ ，级数发散 $\mathcal{F} + \infty$ ，所以 $\lim_{n \rightarrow \infty}\frac{1}{x_{n}} = + \infty$ . 从而

$$\lim_{n \rightarrow \infty}\frac{(2n - 1)!!}{(2n)!!} = \lim_{n \rightarrow \infty}x_{n} = 0.$$

方法 2 由于 $\frac{2k - 1}{2k} < \sqrt{\frac{(2k - 1)^{2}}{(2k)^{2} - 1}} = \sqrt{\frac{2k - 1}{2k + 1}}(k = 1,2,\cdots)$

(2 1)!!n - 1 3 5 2 1n - 1 3 5 2 1n - 1所以 0 ＜ ＜ =(2 )!!n 2 4 6 2n r 3 5 7 2 1n + 2 1n +

则由夹逼原理知所证极限式成立.

习题 1.2

1.  求下列极限.

（1） $\lim_{n \rightarrow \infty}(\sqrt{n + 3\sqrt{n}} - \sqrt{n - \sqrt{n}})$ ；

（2） $\lim_{n \rightarrow \infty}\left\lbrack \frac{3}{1^{2} \times 2^{2}} + \frac{5}{2^{2} \times 3^{2}} + \cdots + \frac{2n + 1}{n^{2} \times (n + 1)^{2}} \right\rbrack$

（3） $\lim_{n\infty}(1 + x)(1 + x^{2})(1 + x^{4})\cdots(1 + x^{2n})$

2.  求下列极限.

（1） $\lim_{x \rightarrow \infty}\frac{e^{x} - x\arctan x}{e^{x} + x}$ ； （2） $\lim_{x \rightarrow 0}\left( \frac{2 + e^{\frac{1}{x}}}{1 + e^{\frac{4}{x}}} + \frac{\sin x}{|x|} \right)$

3.  求下列极限.（1） $\lim_{x \rightarrow 0^{+}}\frac{1 - \sqrt{\cos x}}{x(1 - \cos\sqrt{x})};$ （2） \$\\operatorname\* { l i m } \_ { n \\infty } n \^ { 2 } \\biggl \[ { \\tt e } \^ { 2 + \\frac { 1 } { n } } + { \\tt e } \^ { 2 - \\frac { 1 } { n } } - 2 { \\tt e } \^ { 2 } \\biggr \]\$ ；

（3） $\lim_{x \rightarrow 0}\frac{\left( 3 + 2\sin x \right)^{x} - 3^{x}}{\tan^{2}x}$

4.  已知 $\lim_{x \rightarrow 0}\frac{\sqrt{1 + \frac{f(x)}{x^{2}}} - 1}{\arctan x^{2}} = C \neq 0.$ , 求 $^{a,b,}$ 使 $x \rightarrow 0\ ,f(x) \sim ax^{b}$

5.  求下列极限.（1） $\lim_{x \rightarrow + \infty}\lbrack\cos\ln(1 + x) - \cos\ln x\rbrack$ ； （2） $\lim_{x \rightarrow 0}x\ln x\ln\lbrack(1 + \sin x + \cos^{2}x)/(1 - \sin x)\rbrack$

6.  求下列极限.

（1） $\lim_{n \rightarrow \infty}\left( \sin\frac{\pi}{\sqrt{n^{2} + 1}} + \sin\frac{\pi}{\sqrt{n^{2} + 2}} + \cdots + \sin\frac{\pi}{\sqrt{n^{2} + n}} \right)$

（2） $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n}\frac{n + k}{n^{2} + k}$ ； （3） $a_{n} = \sum_{k = 1}^{n}\frac{1}{\sqrt[k]{k}}.$ , 求 $\lim_{n \rightarrow \infty}\sqrt[n]{a_{n}}$

7.  设 $F(x) = \left( \frac{a_{1}^{x} + a_{2}^{x} + ... + a_{n}^{x}}{n} \right)^{\frac{1}{x}},a_{1},a_{2},\cdots,a_{n}$ 都是正数. 求下列极限：（1） $\lim_{x \rightarrow + \infty}F(x):$ （2） $\lim_{x \rightarrow - \infty}F(x)$ ； （3） $\lim_{x \rightarrow 0}F(x)$

8.  设 $\overset{\underset{L}{}}{\underset{\ell}{}}0 < x_{1} < 3,\ x_{n + 1} = \sqrt{x_{n}(3 - x_{n})}\ (n = 1,2,\cdots)$ ，证明数列 $\left\{ x_{n} \right\}$ ,的极限存在 并求此极限

9.  $0 < a < 1,x_{1} = \frac{a}{2},x_{n} = \frac{a}{2} + \frac{x_{n - 1}^{2}}{2}\quad(n = 2,\cdots),$ ，证明 $\lim_{n \rightarrow \infty}x_{n}$ .存在，并求此极限

10. 设数列 $\left\{ x_{n} \right\}$ 满足 $0 < x_{1} < \pi,x_{n + 1} = \sin x_{n}(n = 1,2,\cdots)$ ，求 $\lim_{n \rightarrow \infty}\left( \frac{x_{n + 1}}{\tan x_{n}} \right)^{\frac{1}{x_{n}^{2}}}$

11. 设 $x_{1} = \frac{1}{1},x_{2} = \frac{1}{1 + \frac{1}{1}},x_{3} = \frac{1}{1 + \frac{1}{1 + \frac{1}{1}}},\cdots$ , 求 $\lim_{n \rightarrow \infty}x_{n}$

12. 设 $x_{n + 1} = x_{n}(2 - Ax_{n}),n = 0,1,2,\cdots$ ，其中 $A > 0$ . 确定初始值 $x_{0}$ ，使得 $\{ x_{n}\}$ 收敛.

13. 设曲线 $y = f(x)$ 在原点与 $y = \sin x$ 相切，试求极限 $\lim_{n \rightarrow \infty}n^{\frac{1}{2}}\sqrt{f\left( \frac{2}{n} \right)}$

14. 设函数f (x) ＞ 0，在 x = a 处可导，试求 $\lim_{n \rightarrow \infty}\left\lbrack \frac{f\left( a + \frac{1}{n} \right)\rbrack^{n}}{f\left( a - \frac{1}{n} \right)} \right\rbrack^{n}$ 15. 求极限：（1） $\lim_{x \rightarrow + \infty}x^{2}\ln\frac{\arctan(x + 1)}{\arctan x}$ ；（2） $\lim_{x \rightarrow 0^{+}}\frac{\tan(\tan x) - \tan(\sin x)}{\tan x - \sin x}$ 16. 求 $\lim_{x \rightarrow \infty}x\left\lbrack \sin\ln\left( 1 + \frac{3}{x} \right) - \sin\ln\left( 1 + \frac{1}{x} \right) \right\rbrack$

15. 如图1.2所示，弦PQ所对的圆心角为θ，设A( )θ 是弦PQ与弧PQ之间的面积，B( )θ 是切线长PR、QR与弧之间的面积，求极限$\lim_{\theta \rightarrow 0^{+}}\frac{A(\theta)}{B(\theta)}$

16. 计算下列极限.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId30.jpg){width="4.652777777777778in" height="3.486111111111111in"}

（1） $\lim_{x \rightarrow 0}\left( \frac{\ln(1 + x)}{x} \right)^{\frac{1}{x}}$ ；（2） $\lim_{x \rightarrow \pi/2}\frac{1 - \sin^{\alpha + \beta}x}{\sqrt{(1 - \sin^{\alpha}x)(1 - \sin^{\beta}x)}}$

图 1.2

19. 试确定常数 a,b，使极限 $\lim_{x \rightarrow 0}\frac{1 + a\cos 2x + b\cos 4x}{x^{4}}$ 存在，并求出它的值.

20. 确定 a, b 的值，使当 0 ,x → 时 $f(x) = \mathbf{e}^{x} - \frac{1 + ax}{1 + bx}$ x为 的3阶无穷小.

21. 设 $\lim_{x \rightarrow 0}\frac{\sin 6x + xf(x)}{x^{3}} = 0.$ . (1)求 $\lim_{x \rightarrow 0}\frac{6 + f(x)}{x^{2}}$ ; (2) ( ) 0若 在 连续，求f x x = $f^{''}(0)$

22. 当 时x → 0 , $f(x) = \sqrt[5]{x^{2} + \sqrt[3]{x}} - \sqrt[3]{x^{2} + \sqrt[5]{x}}$ x是关于 的几阶无穷小？

23. 求下列极限

（1） $\lim_{x \rightarrow 0}\left( \frac{e^{\sin x} - x - \cos x}{\arcsin^{2}x} \right)$ （2） $\lim_{x \rightarrow 0}\left( \frac{\cos x - e^{- \frac{x^{2}}{2}} + \frac{x^{4}}{12}}{\sin^{6}x} \right)$

24. 已知 $\lim_{x \rightarrow 0}\frac{(1 + x)^{\frac{1}{x}} - (A + Bx + Cx^{2})}{x^{3}} = D \neq 0.$ , , , .A B C D，求常数

25. 求极限 $\lim_{n \rightarrow \infty}\sum_{k = 1}^{n - 1}\left( 1 + \frac{k}{n} \right)\sin\left( \frac{k\pi}{n^{2}} \right)$

26. 求下列极限

（1） $\lim_{n \rightarrow \infty}\left( \frac{1}{\sqrt{n^{2} + 1^{2}}} + \frac{1}{\sqrt{n^{2} + 2^{2}}} + \cdots + \frac{1}{\sqrt{n^{2} + n^{2}}} \right)$ （2） $\lim_{n \rightarrow \infty}\sum_{i = 1}^{n}\frac{1}{n + \frac{i^{2} + 1}{n}};$ （3） $\lim_{n \rightarrow \infty}\sqrt[n]{n!}\ln\left( 1 + \frac{2}{n} \right)$

27. 求 $\lim_{n \rightarrow \infty}\int_{0}^{\frac{\pi}{2}}\frac{\sin^{n}x}{1 + x}dx$

28. 设 $x_{n} = 1 + \frac{1}{\sqrt{2}} + \cdots + \frac{1}{\sqrt{n}} - 2\sqrt{n}$ ，证明数列 $\{ x_{n}\}$ 收敛.

29. 求下列极限

（1） $\lim_{n\infty}\frac{n^{k}}{a^{n}}\ (a > 1,k > 0)$ ； （2） $\lim_{n \rightarrow \infty}\left\lbrack \frac{1}{2!} + \frac{2}{3!} + \cdots + \frac{n}{(n + 1)!} \right\rbrack$

30. 序列 $x_{0},x_{1},x_{2},\cdots$ 由下列条件定义： $x_{0} = a,x_{1} = b,x_{n + 1} = \frac{x_{n - 1} + (2n - 1)x_{n}}{2n},n \geq 1$ 这里a与b是已知数，试用a与b表示 $\lim_{x \rightarrow \infty}x_{n}$

31. 证明压缩映射原理.

（1）设f( )x 在 $( - \infty, + \infty)$ 上连续，存在 $0 < a < 1$ ，使得对任何 $x,y$ 都有$\left| f(x) - f(y) \right| \leq \alpha|x - y|.$ 证明存在唯一的 $x_{0}$ 使得 $x_{0} = f(x_{0})\ (\ x_{0}$ 称为不动点）；

（2 ）设 f( )x 在 $( - \infty, + \infty)$ 上可导且 $|f'(x)| \leq \alpha$ ，其中常数 $\alpha < 1$ . 任取 $x_{1} \in ( - \infty,\quad + \infty)$ , 有$x_{n + 1} = f(x_{n})(n = 1,2,\cdots)$ ，证明： $\lim_{n \rightarrow \infty}x_{n}$ 存在，并且不依赖于初始值 $x_{1}$ .

32. 曲线 $y = \frac{1}{x} + \ln(1 + \mathbf{e}^{x})$ 有几条渐近线？

33. 求曲线 $y = (x - 1)e^{\frac{\pi}{2} + \arctan x}$ 的渐近线.

## 1.3 连续

连续的概念：

f( )x 在点 $x_{0}$ 连续 $\Leftrightarrow \lim_{xx_{0}}f(x) = f(x_{0}) \Leftrightarrow \lim_{\Delta x0}\Delta y = \lim_{\Delta x0}\lbrack f(x_{0} + \Delta x) - f(x_{0})\rbrack = 0$

间断点的分类：

$$\text{间断点}x_{0}\left\{ \begin{matrix}
\text{第一类间断点} & \left\{ \begin{matrix}
\text{可去间断点} \\
f(x_{0} - 0) = f(x_{0} + 0) \\
\text{即}\lim_{x \rightarrow x_{0}}f(x),\text{存在} \\
 & \text{跳跃间断点} \\
f(x_{0} - 0) \neq f(x_{0} + 0)
\end{matrix} \right.\  \\
\text{第二类间断点} & \left\{ \begin{matrix}
\text{无穷间断点} \\
f(x_{0} - 0) = \infty\text{或}f(x_{0} + 0) = \infty \\
 & \text{振荡间断点} \\
\lim_{x \rightarrow x_{0}}f(x),\text{不存在}( = \infty)
\end{matrix} \right.\  \\
(\text{非第一类}) & 
\end{matrix} \right.\ $$

函数的连续性是微积分的重要基础. 连续函数有许多良好的性质，它为问题的研究带来方便. 如，函数在连续点局部有界、局部保号，这对我们做出某些判断很有帮助；连续函数与极限符号可交换，这对极限的计算十分方便；闭区间上的连续函数具有良好的整体性质，如有界性定理、最值定理、介值定理和一致连续定理均成立. 连续是函数可微的必要条件，是可积的充分条件，函数的很多性质都与其连续性有关.

例 1 设 $f(x) = \lim_{n \rightarrow \infty}\frac{\ln(e^{n} + x^{n})}{n}(x > 0)$ , ( )f x讨论 在定义域内是否连续.

分析 求出极限得到函数的显表达式，再讨论其连续性.

解 当 $0 < x \leq \mathsf{e}$ 时 有 ,

$$f(x) = \lim_{n \rightarrow \infty}\frac{\ln\left( e^{n} + x^{n} \right)}{n} = \lim_{n \rightarrow \infty}\frac{\ln e^{n}\left( 1 + \frac{x^{n}}{e^{n}} \right)}{n} = \lim_{n \rightarrow \infty}\frac{n + \ln\left\lbrack 1 + \left( \frac{x}{e} \right)^{n} \right\rbrack}{n} = 1$$

当 $x > e$ 时 有 ,

得

$$\begin{matrix}
f(x) = \lim_{n \rightarrow \infty}\frac{\ln\left( e^{n} + x^{n} \right)}{n} = \lim_{n \rightarrow \infty}\frac{\ln x^{n}\left( \frac{e^{n}}{x^{n}} + 1 \right)}{n} = \lim_{n \rightarrow \infty}\frac{n\ln x + \ln\left\lbrack \left( \frac{e}{x} \right)^{n} + 1 \right\rbrack}{n} = \ln x \\
f(x) = \left\{ \begin{matrix}
1, & 0 < x \leq e \\
\ln x, & x > e
\end{matrix} \right.\ 
\end{matrix}$$

又 $\lim_{x \rightarrow e^{-}}f(x) = 1,\quad\lim_{x \rightarrow e^{+}}f(x) = \lim_{x \rightarrow e^{+}}\ln x = 1,$ 则 $\lim_{x \rightarrow e}f(x) = 1 = f(e)$

故 在 处连续 即在定义域f x x( ) e ,= $x > 0$ 内连续.

例2 已知 f (x) 是三次多项式，且有 $\lim_{x \rightarrow 2a}\frac{f(x)}{x - 2a} = \lim_{x \rightarrow 4a}\frac{f(x)}{x - 4a} = 1_{\ O}$ ，求 $\lim_{x \rightarrow 3a}\frac{f(x)}{x - 3a}$
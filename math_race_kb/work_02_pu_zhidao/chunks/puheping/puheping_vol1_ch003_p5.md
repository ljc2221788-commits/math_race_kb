chars=11697 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 2 章 一元函数微分学 | part=5/10
另外，取 $f(x) = \prod_{k = 1}^{n - 1}(\mathsf{e}^{x} - \mathsf{e}^{k})$ ，这里， $a_{1},\cdots,a_{n}$ 分别等于 $0,1,\cdots,n - 1$ ；而 $f(x) = 0$ 恰有实根$1,2,\cdots,n - 1$ ，即正好是n-1个实根.

例 10 设 $\mathsf{e} < a < b < \mathsf{e}^{2}$ ，证明： $\ln^{2}b - \ln^{2}a > \frac{4}{e^{2}}(b - a)$

分析 不等式左边是函数 $\ln^{2}x$ 在区间\[a, b\]的增量，右边是自变量在对应区间上的增量的常数倍，所以可考虑用拉格朗日定理来证明

证明 令 $f(x) = \ln^{2}x,(\mathsf{e} \leq x \leq \mathsf{e}^{2})$ ，在\[a, b\]上由拉格朗日定理，有

$$\ln^{2}b - \ln^{2}a = \frac{2\ln\xi}{\xi}(b - a),(a < \xi < b)$$

易求得函数 $\frac{\ln x}{x}$ 在区间 $\lbrack e,e^{2}\rbrack$ 上单调减少，其最小值为 \$f ( { \\bf e } \^ { 2 } ) = \\frac { 2 } { { \\bf e } \^ { 2 } }\$ ，所以

$$\frac{2\ln\xi}{\xi} > \frac{4}{e^{2}} \Rightarrow \ln^{2}b - \ln^{2}a > \frac{2}{e^{2}}(b - a).$$

评注 （1）利用微分中值公式证明不等式的方法是：

● 根据不等式的特点，选择适当的函数与适当的区间；

● 对等式中的导数部分作估计（放大或缩小），得到所证明的结果.

（2）由此容易证明：在有限区间上导数有界的函数一定是有界函数.

例 11 设 $a > \mathfrak{e}$ 且 $0 < x < y < \frac{\pi}{2}$ ，证明： $a^{y} - a^{x} > (\cos x - \cos y)a^{x}\ln a$

分析 所证不等式变形为 $\frac{a^{y} - a^{x}}{\cos x - \cos y} > a^{x}\ln a$ ，所以选函数 $f(t) = a^{t}\ ,\ g(t) = \cos t$ 在区间 $\lbrack x,y\rbrack$ 上用柯西中值定理.

证明 令 $f(t) = a^{t}\ ,g(t) = \cos t$ ，显然f( )t 与 $g(t)$ 在区间\[ , \]x y $\mathsf{c}\left( 0,\frac{\pi}{2} \right)$ 上满足柯西中值定理的条件，有

$$\frac{a^{y} - a^{x}}{\cos y - \cos x} = \frac{a^{\xi}\ln a}{- \sin\xi}\left( 0 < x < \xi < y < \frac{\pi}{2} \right)$$

即

$$a^{y} - a^{x} = (\cos x - \cos y)\frac{a^{\xi}\ln a}{\sin\xi}$$

因为 $\frac{1}{\sin\xi} > 1,a^{\xi} > a^{x}$ ，所以 $a^{y} - a^{x} > (\cos x - \cos y)a^{x}\ln a$

例 12 试确定A, ,B C 的值，使 $e^{x}(1 + Bx + Cx^{2}) = 1 + Ax + o(x^{3})$ ，其中 $o(x^{3})$ 是当 $x \rightarrow 0$ 时比 $x^{3}$ 高阶的无穷小.

分析 等式两边除 $e^{x}$ 以外都是多项式的形式，所以只需将 $e^{x}$ 作泰勒展开，再比较等式两边多项式的系数就能解出待定系数的值. 由于等式右边无穷小的最高阶项为 $o(x^{3})$ ，所以只需将 $e^{x}$ 展开到相同的阶数.

解 由泰勒公式 $\mathbf{e}^{x} = 1 + x + \frac{x^{2}}{2} + \frac{x^{3}}{6} + o(x^{3})$ 代入已知等式得

$$\left\lbrack 1 + x + \frac{x^{2}}{2} + \frac{x^{3}}{6} + o\left( x^{3} \right) \right\rbrack\left\lbrack 1 + Bx + Cx^{2} \right\rbrack = 1 + Ax + o\left( x^{3} \right)$$

整理得

$$1 + (B + 1)x + \left( C + B + \frac{1}{2} \right)x^{2} + \left( \frac{B}{2} + C + \frac{1}{6} \right)x^{3} + o\left( x^{3} \right) = 1 + Ax + o\left( x^{3} \right)$$

比较两边同次幂系数得

$$B + 1 = A,\quad C + B + \frac{1}{2} = 0,\quad\frac{B}{2} + C + \frac{1}{6} = 0.$$

解得： $A = \frac{1}{3},B = - \frac{2}{3},C = \frac{1}{6}$

评注 由于已知等式是一个局部表达式，所以 $e^{x}$ 的泰勒公式用了Peano余项.

例 13 设 f (x)在 $x = 0$ 的某领域内二阶可导，且 $\lim_{x \rightarrow 0}\left( \frac{\sin 3x}{x^{3}} + \frac{f(x)}{x^{2}} \right) = 0$ ，求 $f(0),f'(0),f^{''}(0)$ 及$\lim_{x \rightarrow 0}\frac{f(x) + 3}{x^{2}}$

分析 将已知极限式变形可得到所求的极限；再由所求的极限式可得到函数 $f(x)$ 在 $x = 0$ 附近的局部表达式，即函数的麦克劳林展开式. 由展开式的唯一性可得到所求的函数值及导数值

sin3x sin 3x( ) f x+ = 3 ( ) 3 f x - + +解 0 lim= sin 3x ( ) f x lim= x x0x→ 3x 2 x 0x→ 2 x 0x→ 2 x

则

$$\begin{aligned}
\lim_{x \rightarrow 0}\frac{f(x) + 3}{x^{2}} & = \lim_{x \rightarrow 0}\frac{3 - \frac{\sin 3x}{x}}{x^{2}} = \lim_{x \rightarrow 0}\frac{3x - \sin 3x}{x^{3}} \\
 & = \lim_{x \rightarrow 0}\frac{3 - 3\cos 3x}{3x^{2}} = \lim_{x \rightarrow 0}\frac{3\sin 3x}{2x} = \frac{9}{2}
\end{aligned}$$

从而

$$\frac{f(x) + 3}{x^{2}} = \frac{9}{2} + \alpha(x),\text{其中}\lim_{x \rightarrow 0}\alpha(x) = 0$$

故

$$f(x) = - 3 + \frac{9}{2}x^{2} + o(x^{2}),$$

由函数的麦克劳林公式知f(0) 3=- ， $f'(0) = 0\ ,\frac{1}{2!}f^{''}(0) = \frac{9}{2}$ ，即 $f^{''}(0) = 9$

例 14 若函数f( )x 在\[0,1\]上二阶可微，且 $f(0) = f(1)\ ,\ \left| f^{''}(x) \right| \leq 1$ ，证明：在\[0,1\]上 $\left| f'(x) \right| \leq \frac{1}{2}$

分析 只需将函数f( )x 在区间\[0,1\]上任意点展开为一阶泰勒公式，然后再根据已知条件对展开点处的一阶导数作估计.

证明 在(0, 1)内任取一点 $x_{0}$ ，由一阶泰勒公式：

$$f(x) = f\left( x_{0} \right) + f'\left( x_{0} \right)\left( x - x_{0} \right) + \frac{1}{2!}f^{''}(\xi)\left( x - x_{0} \right)^{2}(\xi\text{介于}x_{0}\text{与}x\text{之间})$$

分别用 $x = 0,x = 1$ 代入上式有

$$\begin{matrix}
f(0) = f(x_{0}) - f'(x_{0})x_{0} + \frac{1}{2!}f^{''}(\xi)x_{0}^{2}\quad(0 < \xi_{1} < x_{0}) \\
f(1) = f(x_{0}) + f'(x_{0})(1 - x_{0}) + \frac{1}{2!}f^{''}(\xi_{2})(1 - x_{0})^{2}\quad(x_{0} < \xi_{2} < 1)
\end{matrix}$$

因 $f(0) = f(1)$ ，将上面两式相减有

$$f'(x_{0}) = \frac{1}{2}f^{''}(\xi_{1})x_{0}^{2} - \frac{1}{2}f^{''}(\xi_{2})(1 - x_{0})^{2}$$

因 $\left| f^{''}(x) \right| \leq 1$ ，所以

$$\left| f'\left( x_{0} \right) \right| \leq \frac{1}{2}\left| f^{''}\left( \xi_{1} \right)x_{0}^{2} \right| + \frac{1}{2}\left| f^{''}\left( \xi_{2} \right)\left( 1 - x_{0} \right)^{2} \right|$$

$$\leq \frac{1}{2}x_{0}^{2} + \frac{1}{2}(1 - x_{0})^{2} = \left( x_{0} - \frac{1}{2} \right)^{2} + \frac{1}{4}$$

又由 $x_{0} \in (0,1)$ 知， $\left| x_{0} - \frac{1}{2} \right| < \frac{1}{2}$ ，于是有 $\left| f'(x_{0}) \right| \leq \frac{1}{2}$ . 由 $x_{0}$ 的任意性，故 $\forall x \in (0,1)$ ，有 $\left| f'(x) \right| \leq \frac{1}{2}$ 成立.

评注 泰勒公式给出了函数值与其各阶导数值之间的关系，当一个命题与函数二阶以及二阶以上的导数有关时，应考虑用泰勒公式.

例15 若f( )x 在(0,1)内二阶可导，有最小值 $\min_{x \in (0,1)}f(x) = 0$ ，又 $f\left( \frac{1}{2} \right) = 1$ ，求证： $\forall\xi \in (0,1)$ ，使$f^{''}(\xi) > 8$

分析 f( )x 在区间(0,1)内取得最小值，也是极小值，必有导数为零. 在该点的一阶泰勒公式会更简单.

证明 设 $\exists x_{0} \in (0,1)$ ，使 $f(x_{0}) = \min_{x \in (0,1)}f(x) = 0$ ，则 $f'(x_{0}) = 0$ ，f 在 $x_{0}$ 的一阶泰勒公式为

$$f(x) = 0 + 0 \cdot (x - x_{0}) = \frac{f^{''}(\xi)}{2!}(x - x_{0})^{2}$$

取 $x = \frac{1}{2}$ ，得

$$\begin{matrix}
1 = \frac{f^{''}(\xi)}{2!}\left( \frac{1}{2} - x_{0} \right)^{2} & \left( \xi\text{介于}x_{0}\text{与}\frac{1}{2}\text{之间} \right) \\
f^{''}(\xi) = \frac{2}{\left( \frac{1}{2} - x_{0} \right)^{2}},
\end{matrix}$$

上面等式中因为 $\left| \frac{1}{2} - x_{0} \right| < \frac{1}{2}$ ，所以 $\frac{1}{\left( \frac{1}{2} - x_{0} \right)^{2}} > 4$ ，即 $f^{''}(\xi) > 8$

例16 证明不等式： $\left| \frac{\sin x - \sin y}{x - y} - \cos y \right| \leq \frac{1}{2}|x - y|,x,y \in ( - \infty, + \infty)$

分析 由不等式的形式很容易使人想到微分中值定理，但由微分中值定理

$$\left| \frac{\sin x - \sin y}{x - y} - \cos y \right| = |\cos\xi - \cos y| = 2\left| \sin\left( \frac{\xi - y}{2} \right)\sin\left( \frac{\xi + y}{2} \right) \right| \leq |\xi - y|,$$

上面不等式没有精确到所要求证明的程度. 要有更精确的估计，需用泰勒公式

证明 将sin x在点y处展开成一阶泰勒公式

$$\sin x = \sin y + \cos y \cdot (x - y) - \frac{1}{2}\sin\xi \cdot (x - y)^{2},(\xi\text{介于}x\text{与}y\text{之间})$$

则

$$\left| \frac{\sin x - \sin y}{x - y} - \cos y \right| = \left| \frac{\left\lbrack \sin y + \cos y \cdot (x - y) - \frac{1}{2}\sin\xi \cdot (x - y)^{2} \right\rbrack - \sin y}{x - y} - \cos y \right|$$

$$= \left| - \frac{1}{2}\sin\xi \cdot (x - y) \right| \leq \frac{1}{2}|x - y|$$

评注 拉格朗日中值公式是0阶泰勒公式，泰勒公式的阶数越高，其多项式逼近 $EF_{1}$ 数的程度就越好，要根据情况选择适当的阶数使问题得以解决

例 17 设 f x( ) 在 $( - \infty, + \infty)$ 内二阶可导，并且 $\left| f(x) \right| < k_{0},\left| f'(x) \right| < k_{1}(k_{0},k_{1}$ 为常数）. 试证：

（1） $\forall h > 0$ ，有 $\left| f'(x) \right| \leq \frac{k_{0}}{h} + \frac{h}{2}k_{1}$ ；

（2）f x′( )是有界函数， $\ H\ |f'(x)| \leq \sqrt{2k_{0}k_{1}}$

分析 要用函数值的限以及二阶导数值的限来估计一阶导数值，只需对函数在任一点作一阶泰勒展开，变形后再作估计.

解

$$f(x + h) = f(x) + f'(x)h + \frac{f^{''}(x + \theta_{1}h)}{2!}h^{2}\left( 0 < \theta_{1} < 1 \right)$$

$$f(x - h) = f(x) - f'(x)h + \frac{f^{''}(x + \theta_{2}h)}{2!}h^{2}\quad(0 < \theta_{2} < 1)$$

则

$$f(x + h) - f(x - h) = 2f'(x)h + \frac{1}{2}\left\lbrack f^{''}\left( x_{1} + \theta_{1}h \right) - f^{''}\left( x + \theta_{2}h \right) \right\rbrack h^{2},$$

$$f'(x) = \frac{f(x + h) - f(x - h)}{2h} + \frac{1}{4}\left\lbrack f^{''}\left( x + \theta_{2}h \right) - f^{''}\left( x + \theta_{1}h \right) \right\rbrack h$$

$$\left| f'(x) \right| \leq \frac{\left| f(x + h) \right| + \left| f(x - h) \right|}{2h} + \frac{1}{4}\left\lbrack \left| f^{''}\left( x + \theta_{2}h \right) \right| + \left| f^{''}\left( x + \theta_{1}h \right) \right| \right\rbrack h$$

由于 $\left| f(x) \right| < k_{0},\left| f^{''}(x) \right| < k_{1}$ ，所以 $\left| f'(x) \right| \leq \frac{k_{0}}{h} + \frac{h}{2}k_{1}$

（2）令 $\varphi(h) = \frac{k_{0}}{h} + \frac{h}{2}k_{1},\ h \in (0, + \infty)$ . 因为 $\varphi'(h) = - \frac{k_{0}}{h^{2}} + \frac{k_{1}}{2}$

$\varphi'(h) = 0$ 得 $h_{0} = \sqrt{\frac{2k_{0}}{k_{1}}}$ ，又 $\varphi^{''}(h) = \frac{2k_{0}}{h^{3}},\varphi^{''}(h_{0}) > 0$ ，故 $h_{0}$ 为 $\varphi(h)$ 的最小值点. 且

$$\min\varphi(h) = \varphi(h_{0}) = \sqrt{2k_{0}k_{1}},$$

由（1）知 $\left| f'(x) \right| \leq \varphi(h_{0}) = \sqrt{2k_{0}k_{1}}$

## 2.导数的应用

由于导数刻画了函数的变化规律，因而成为研究函数的重要工具. 前面已经讨论过利用导数来求函数的极限，利用微分中值定理来证明一些等式与不等式以及判断方程的根等. 本节将利用导数来进一步研究函数的性态，并重点讨论函数的单调性与极值、凸凹性与拐点以及相关应用.

例18 证明导数的达布（Darboux）定理：设f x( ) 在\[ , \]a b 上可导且 $f'(a) \neq f'(b)$ ，则对介于$f'(a),f'(b)$ 之间的任何值r，都存在 $\xi \in (a,b)$ 使得 $r = f'(\xi)$

分析 作辅助函数 $F(x) = f(x) - rx$ ，只需证明存在 $\xi \in (a,b)$ 使得 $F'(\xi) = 0$ . 若用罗尔定理，难以找到使 $F(x)$ 满足定理条件的区间，由费马定理，只需证明 $F(x)$ 能在 $(a,b)$ 内取得极值即可.

证明 方法1 不妨设 $f'(a) < f'(b)$ ，r 介于 $f'(a),f'(b)$ 之间.

做辅助函数 $F(x) = f(x) - rx$ ，则 $F(x)$ 在 $\lbrack a,b\rbrack$ 上可导，且

$$F'(a) = f'(a) - r < 0,F'(b) = f'(b) - r > 0.$$

由 $F'(a) = \lim_{x \rightarrow a^{+}}\frac{F(x) - F(a)}{x - a} < 0$ ，知 $\exists\delta > 0$ ，当 $x \in (a,a + \delta)$ ，有 $\frac{F(x) - F(a)}{x - a} < 0$ ，所以 $\exists x_{1} > a$ 使 $F(x_{1}) < F(a)$ . 这表明 $F(a)$ 不是 $F(x)$ 在\[ , \] a b 上的最小值.

同理可得到F( )b 也不是F( )x 在\[ , \]a b 上的最小值.

因此，连续函数 $F(x)$ 的最小值在开区间( , )a b 内取到，设 $\xi \in (a,b)$ 是F( )x 的最小值点，当然也是极小值点，由费马定理可知 $F'(\xi) = 0$ ，即 $f'(\xi) = r$

方法 2 设 $f'(a) < r < f'(b)$ ，作函数

$$F(x) = \left\{ \begin{matrix}
\frac{f(x) - f(a)}{x - a}, & x \neq a \\
f'(a), & x = a
\end{matrix},G(x) = \left\{ \begin{matrix}
\frac{f(x) - f(b)}{x - b}, & x \neq b \\
f'(b), & x = b
\end{matrix}. \right.\  \right.\ $$

易知 $F(x),G(x) \in C\lbrack a,b\rbrack$ ，且r要么在 $F(a)$ 与 $F(b)$ 之间，要么在G a( ) 与G b( )之间.

如果r在 $F(a)$ 与 $F(b)$ 之间，由连续函数的介值定理，知 $\exists x_{0} \in (a,b)$ ，使 $F(x_{0}) = r$ ，即

$$\frac{f(x_{0}) - f(a)}{x_{0} - a} = r,$$

对 $f(x)$ 用拉格朗日定理知在a与 $x_{0}$ 之间存在 $\xi$ ，使 $f'(\xi) = r$

如果r在 $G(a)$ 与 $G(b)$ 之间，类似可证.

评注 （1）导数的达布定理也称为导数的介值定理，它是导函数的一个很重要的性质. 如由它可推出，若在区间I上 $f'(x) \neq 0$ ，则 $f'(x)$ 在区间I上恒大于零或恒小于零. 进而推出函数f x( )在区间I上是单调的.

（2）注意达布定理并不要求 $f'(x)$ 在区间 $\lbrack a,b\rbrack$ 上连续，这是达布定理与介值定理的差异之处，也是函数与导函数的不同之处.

例19 证明： $\arctan x - \frac{1}{2}arccos\frac{2x}{1 + x^{2}} \equiv \frac{\pi}{4},(x \geq 1).$

分析 只需证明左边函数是一个常函数，验证其导数为零即可. 再说明该常数就是 $\frac{\pi}{4}$ .

证明 令 $f(x) = \arctan x - \frac{1}{2}arccos\frac{2x}{1 + x^{2}}$ ，则 $x > 1$ 时

$$\begin{matrix}
f'(x) = \frac{1}{1 + x^{2}} - \frac{1}{2}\left( - \frac{1}{\sqrt{1 - \left( \frac{2x}{1 + x^{2}} \right)^{2}}} \right)\frac{2(1 + x^{2}) - 4x^{2}}{(1 + x^{2})^{2}} \\
 = \frac{1}{1 + x^{2}} + \frac{1}{\sqrt{(1 - x^{2})^{2}}} \cdot \frac{1 - x^{2}}{1 + x^{2}} = 0.
\end{matrix}$$

而 $f(1) = \arctan 1 - \frac{1}{2}arccos1 = \frac{\pi}{4}$ ，所以当 $x \geq 1$ 时， $\arctan x - \frac{1}{2}arccos\frac{2x}{1 + x^{2}} \equiv \frac{\pi}{4}$

评注 证明函数表达式恒为某个常数a的常用方法有：

（1）说明其导数恒为零，再说明该项函数在某个指定点的函数值为 $a;$

（2）说明在指定范围内其最大值和最小值都为 $^{a;}$

（3）用反证法.

例 20 设函数 f( )x 在 $( - \infty, + \infty)$ 上可微，且 $f(0) = 0,|f'(x)| \leq p|f(x)|,0 < p < 1$ . 证明： $f(x) \equiv 0$ $x \in ( - \infty, + \infty)$

分析 题设条件给出了函数与其导数的关系，可用拉格朗日中值定理. 在具体的证明中可尝试上题所总结的各种方法

证明 方法 1 先考虑 $x \in \lbrack 0,1\rbrack,f(x)$ 为连续函数且可导，所以 $\left| f(x) \right|$ 也为连续函数，可取到最大值M，设 $x_{0} \in \lbrack 0,1\rbrack$ ，有 $\left| f(x_{0}) \right| = M \geq 0$ ，由拉格朗日定理有：

$$M = \left| f(x_{0}) \right| = \left| f(x_{0}) - f(0) \right| = \left| f'(\xi)x_{0} \right|,\xi \in (0,x_{0}).$$

于是有

$$M = \left| f'(\xi)x_{0} \right| \leq \left| f'(\xi) \right| \leq p\left| f(\xi) \right| \leq pM,$$

即得 $(1 - p)M \leq 0$ ，而 $p < 1$ ，所以 $M \leq 0$ . 因此 $M = 0$ . 由此可知 $f(x) \equiv 0,x \in \lbrack 0,1\rbrack$

类似可得到f( )x 在区间 $\lbrack i,i + 1\rbrack(i = \pm 1, \pm 2,\cdots)$ 上恒等于 0. 所以 f ( ) x 在区间 $( - \infty, + \infty)$ 上恒等于0.

方法2 在0与x为端点的区间上用拉格朗日中值定理得

$$\left| f(x) \right| = \left| f(0) + f'\left( \xi_{1} \right)x \right| = \left| f'\left( \xi_{1} \right)x \right| \leq p\left| f\left( \xi_{1} \right)x \right|,\quad\left( \xi_{1}\text{介于}0\text{与}x\text{之间} \right)$$
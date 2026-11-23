chars=11662 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 2 章 一元函数微分学 | part=9/10
证明 令 $f(x) = x^{\alpha}\ ,x \geq 0$ ，则 $f^{''}(x) = \alpha(\alpha - 1)x^{\alpha}$ ，当 $\alpha > 1$ 时， $f^{''}(x) > 0$ ， f ( ) x 是下凸函数.

对任意一组非负实数 $p_{i}(i = 1,\cdots,n)$ ，记 $\lambda_{i} = \frac{p_{i}}{\sum_{i = 1}^{n}p_{i}}$ ，则 $\sum_{i = 1}^{n}\lambda_{i} = 1$ . 对任意 $x_{i} \geq 0(i = 1,\cdots,n)$ ，利用

凸函数的琴生（Jensen）不等式有

$$\left( \sum_{i = 1}^{n}\lambda_{i}x_{i} \right)^{\alpha} \leq \sum_{i = 1}^{n}\lambda_{i}x_{i}^{\alpha} \Rightarrow \left( \sum_{i = 1}^{n}\frac{p_{i}x_{i}}{\sum_{i = 1}^{n}p_{i}} \right)^{\alpha} \leq \sum_{i = 1}^{n}\frac{p_{i}x_{i}^{\alpha}}{\sum_{i = 1}^{n}p_{i}} \Rightarrow \sum_{i = 1}^{n}p_{i}x_{i} \leq \left( \sum_{i = 1}^{n}p_{i}x_{i}^{\alpha} \right)^{\frac{1}{\alpha}}\left( \sum_{i = 1}^{n}p_{i} \right)^{1 - \frac{1}{\alpha}}$$

取 $a_{i} = p_{i}^{\frac{1}{\alpha}}x_{i},\ b_{i} = p_{i}^{\frac{1}{\beta}}$ ，则有

$$\sum_{i = 1}^{n}a_{i}b_{i} \leq \left( \sum_{i = 1}^{n}a_{i}^{\alpha} \right)^{\frac{1}{\alpha}}\left( \sum_{i = 1}^{n}b_{i}^{\beta} \right)^{\frac{1}{\beta}}$$

同理可证 $\alpha < 1$ 的情况.

评注 （1）当 $\alpha = \beta = 2$ 时，赫尔德不等式即为常见的柯西不等式.

（2）凸函数的琴生（Jensen）不等式：

设 $f(x) \in C(I)$ ，则f( )x 是I上的下凸函数的充要条件为：对 $\forall x_{i} \in I$ ，以及 $\forall\lambda_{i} \in (0,1)(i = 1,\cdots,n)$ 且 $\sum_{i = 1}^{n}\lambda_{i} = 1$ ，恒有

$$f\left( \sum_{i = 1}^{n}\lambda_{i}x_{i} \right) \leq \sum_{i = 1}^{n}\lambda_{i}f(x_{i}).$$

例45 在区间 $\left( 0,\frac{\pi}{2} \right)$ 内，试比较函数 $\tan(\sin x)$ 与sin(tan )x 的大小，并证明你的结论.

分析 可用单调性判断 $f(x) = \tan(\sin x) - \sin(\tan x)$ 的符号，在确定其导数的符号时，要利用已有的不等式与函数的凸凹性质.

证明 设 $f(x) = \tan(\sin x) - \sin(\tan x)$ ，则

$$f'(x) = \sec^{2}(\sin x)\cos x - \cos(\tan x)\sec^{2}x = \frac{\cos^{3}x - \cos(\tan x)\cos^{2}(\sin x)}{\cos^{2}(\sin x)\cos^{2}x}.$$

当 $0 < x < \arctan\frac{\pi}{2}$ 时， $0 < \tan x < \frac{\pi}{2},0 < \sin x < \frac{\pi}{2}$

利用均值不等式，再由余弦函数在 $\left( 0,\frac{\pi}{2} \right)$ 上的凸性有

$$\sqrt[3]{\cos(\tan x)\cos^{2}(\sin x)} \leq \frac{1}{3}\lbrack\cos(\tan x) + 2\cos(\sin x)\rbrack \leq \cos\frac{\tan x + 2\sin x}{3}.$$

设 $\varphi(x) = \tan x + 2\sin x - 3x$ ，则

$$\varphi'(x) = \sec^{2}x + 2\cos x - 3 = \sec^{2}x + \cos x + \cos x - 3 \geq 3\sqrt[3]{\sec^{2}x \cdot \cos x \cdot \cos x} - 3 = 0$$

所以 $x > 0$ 时， $\varphi(x) > \varphi(0)$ ，于是 $\tan x + 2\sin x > 3x$ ，从而

$\cos\frac{\tan x + 2\sin x}{3} < \cos x$ ，由②式知 $\cos(\tan x)\cos^{2}(\sin x) < \cos^{3}x$

于是当 $x \in \left( 0,\arcsin\frac{\pi}{2} \right)$ 时， $f'(x) > 0$ ，又 $f(0) = 0$ ，所以 $f(x) > 0$

当 $x \in \left\lbrack \arcsin\frac{\pi}{2},\frac{\pi}{2} \right)$ 时， $\sin(\arctan\frac{\pi}{2}) < \sin x < 1$ ，由于

$$\sin\left( \arctan\frac{\pi}{2} \right) = \frac{\tan\left( \arctan\frac{\pi}{2} \right)}{\sqrt{1 + \tan^{2}\left( \arctan\frac{\pi}{2} \right)}} = \frac{\frac{\pi}{2}}{\sqrt{1 + \frac{\pi^{2}}{4}}} = \frac{\pi}{\sqrt{4 + \pi^{2}}} > \frac{\pi}{4}$$

故 $\frac{\pi}{4} < \sin x < 1$ ，于是 $1 < \tan(\sin x) < \tan 1$ ，所以当 $x \in \left\lbrack \arcsin\frac{\pi}{2},\frac{\pi}{2} \right)$ 时， $f(x) > 0$

综上可得，当 $x \in \left( 0,,\frac{\pi}{2} \right)$ 时， $\tan(\sin x) > \sin(\tan x)$

评注 本章有多处涉及不等式的证明，归纳起来有以下方法：

（1）利用导数的定义；

（2）利用微分中值定理；

（3）利用函数的单调性；

（4）利用泰勒公式；

（5）利用函数的极值与最值；

（6）利用函数的凸凹性.

在应用中要合理设置函数，注意方法的灵活性与综合运用.

## 习题 2.2

1.  证明当 $|x| \leq \frac{1}{2}$ 时，有 $3\arccos x - \arccos(3x - 4x^{3}) = \pi$

2.  设函数f( )x 在\[0, 1\]上可导，且满足 $f(1) - 2\int_{0}^{\frac{1}{2}}xf(x)dx = 0$ ，证明： $\exists\xi \in (0,1)$ ，使得 $f'(\xi) = - \frac{f(\xi)}{\xi}$

3.  已知 $a < b$ ，且 $a \cdot b > 0f(x)$ 在\[ , \]a b 上连续，在( , )a b 内可导. 试证：存在 $\xi \in (a,b)$ 满足$\frac{1}{a - b}\left| \begin{matrix}
    a & b \\
    f(a) & f(b)
    \end{matrix} \right| = f(\xi) - \xi \cdot f'(\xi)$

4.设函数f( )x 在区间\[0,3\]二阶可导，且 $2f(0) = \int_{0}^{2}f(x)dx = f(2) + f(3)$ ，证明 $\exists\xi \in (0,3)$ ，使得 $f^{''}(\xi) = 0$

5.  函数 f( )x 与 g( )x 在\[ , \]a b 上存在二阶导数，且 $g^{''}(x) \neq 0\ ,\ f(a) = f(b) = g(a) = f(b) = 0$ ，试证：

（1）在( , ) a b 内 $g(x) \neq 0$

（2）在( , )a b 内至少存在一点 $\xi$ ，满足 $\frac{f(\xi)}{g(\xi)} = \frac{f^{''}(\xi)}{g'(\xi)}$

6.  假设函数f( )x 在\[0, 1\]上连续，在(0, 1)内二阶可导，过点 $A(0,f(0))$ ，与点 $B(1,f(1))$ 的直线与曲线 $y = f(x)$ 相交于点 $C(c,f(c))$ ，其中 $0 < c < 1$ . 证明：在(0,1)内至少存在一点 $\xi$ ，使 $f^{''}(\xi) = 0$

7.  设 f 在 $\lbrack a,b\rbrack$ 上二阶可微， $f(a) = f(b) = 0\ ,f_{+}'(a)f_{-}'(b) > 0$ ，证明方程 $f^{''}(x) = 0$ 在 ( , ) a b 内至少有一个根.

8.  证明：无穷区间上的罗尔定理.

（1）设 f ( ) x 在 $\lbrack a, + \infty)$ 上连续，在 $(a, + \infty)$ 上可导，且 $f(a) = \lim_{x \rightarrow + \infty}f(x)$ ，证明：存在 $\xi \in (a, + \infty)$ 使得 $f'(\xi) = 0$

（2）设f( )x 在 $( - \infty,a\rbrack$ 上连续，在 $( - \infty,a)$ 上可导，且 $f(a) = \lim_{x - \infty}f(x)$ ，证明：存在 $\xi \in ( - \infty,a)$ 使得 $f'(\xi) = 0$

（3）设 f ( ) x 在 $( - \infty, + \infty)$ 上可导且 $\lim_{x \rightarrow - \infty}f(x) = \lim_{x \rightarrow + \infty}f(x)$ ，证明：存在 $\xi \in ( - \infty, + \infty)$ 使得 $f'(\xi) = 0$

9.  设 f( )x 在\[0, )+∞ 上可导，且 $0 \leq f(x) \leq \frac{x}{1 + x^{2}}$ ，证明：存在 $\xi \in (0, + \infty)$ 使得 $f'(\xi) = \frac{1 - \xi^{2}}{(1 + \xi^{2})^{2}}$

10. 设 $f(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ，且 $f'(x) \neq 0$ ，证明： $\exists\xi,\eta \in (a,b)$ ，使得 $\frac{f'(\xi)}{f'(\eta)} = \frac{e^{b} - e^{a}}{b - a} \cdot e^{- \eta}$

11. 设 f( )x 在闭区间 $\lbrack a,b\rbrack$ 上连续，开区间( , )a b 内可导， $0 \leq a \leq b \leq \frac{\pi}{2}$ . 证明在区间 $(a,b)$ 内至少存在两点 $\xi_{1},\xi_{2}$ ，使

$$f'\left( \xi_{2} \right)\tan\frac{a + b}{2} = f'\left( \xi_{1} \right)\frac{\sin\xi_{2}}{\cos\xi_{1}}.$$

12. 证明：多项式 $P_{n}(x) = \frac{1}{2^{n}n!} \cdot \frac{d^{n}}{dx^{n}}(x^{2} - 1)^{n}$ 的全部根都是实数，且均分布在( 1,1)- 上.

13. 证明不等式 $\frac{a^{\frac{1}{n + 1}}}{(n + 1)^{2}} < \frac{a^{\frac{1}{n}} - a^{\frac{1}{n + 1}}}{\ln a} < \frac{a^{\frac{1}{n}}}{n^{2}}\quad(a > 1,n \geq 1)$

14. 设 f 在\[a,b\]上连续，在(a,b)内可导，证明：存在 $x_{1},x_{2},x_{3} \in (a,b)$ ，使

$$f'\left( x_{1} \right) = (b + a)\frac{f'\left( x_{2} \right)}{2x_{2}} = \left( b^{2} + ab + a^{2} \right)\frac{f'\left( x_{3} \right)}{3x_{3}^{2}}.$$

15. 设 f ( ) x 在区间\[0, 1\]上可微， $f(0) = 0,f(1) = 1,\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 是n个正数，且 $\lambda_{1} + \lambda_{2} + \cdots + \lambda_{n} = 1$ 证明：存在n个不同的数 $x_{1},x_{2},\cdots,x_{n} \in (0,1)$ ，使得

$$\frac{\lambda_{1}}{f'\left( x_{1} \right)} + \frac{\lambda_{2}}{f'\left( x_{2} \right)} + \ldots + \frac{\lambda_{n}}{f'\left( x_{n} \right)} = 1.$$

16. 设函数 f( )x 在 $(x_{0} - \delta,x_{0} + \delta)$ 有n阶连续导数，且 $f^{(k)}(x_{0}) = 0(k = 2,3,\cdots,n - 1),f^{(n)}(x_{0}) \neq 0$ 当 $0 < |h| < \delta$ 时， $f(x_{0} + h) - f(x_{0}) = hf'(x_{0} + \theta h),(0 < \theta < 1)$ . 试证： $\lim_{h \rightarrow 0}\theta = \frac{1}{\sqrt[{n - 1}]{n}}$

17. 设f( )x 在\[0, 1\]上二阶可导，且满足条件 $|f(x)| \leq a,|f^{''}(x)| \leq b$ ，其中 $a,b$ 都是正实数，c是(0,1)内任意一点，证明： $\left| f'(c) \right| \leq 2a + \frac{b}{2}$

18. 设 $f(x) \in C^{3}\lbrack 0,1\rbrack$ ，且 $f(0) = 1,f(1) = 2,f'\left( \frac{1}{2} \right) = 0$ ，证明在(0,1)内至少存在一点 $\xi \in (0,1)$ 满足$\left| f^{''}(\xi) \right| \geq 24$

19. 设函数 f( )x 在\[ 1,1\]- 上三阶可导.

（1）证明当 $f( - 1) = 0,f(1) = 1,f'(0) = 0$ 时，存在一点 $\xi_{1} \in ( - 1,1)$ ，使得 $f^{''}(\xi_{1}) \geq 3$

（2）又设 $f^{''}(x)$ 在\[ 1,1\]- 上连续，证明存在一点 $\xi_{2} \in ( - 1,1)$ ，使得 $f^{''}(\xi_{2}) = 3$

20. 试证明：当 $0 < x < a$ 时，多项式 $(a - x)^{6} - 3a(a - x)^{5} + \frac{5}{2}a^{2}(a - x)^{4} - \frac{1}{2}a^{4}(a - x)^{2}$ 仅取负值.

21. 试比较 $\pi^{e}$ 与 $\mathtt{e}^{\pi}$ 的大小.

22. 比较 $\prod_{n = 1}^{25}\left( 1 - \frac{n}{365} \right)$ 与 $\frac{1}{2}$ 的大小.

23. 比较 $\left( \sqrt{n} \right)^{\sqrt{n + 1}}$ 与 $(\sqrt{n + 1})^{\sqrt{n}}$ 的大小，这里 $n > 8$

24. 求函数 $f(x) = \left( 1 + x + \cdots + \frac{x^{n}}{n!} \right)\mathbf{e}^{- x}$ 的极值.

25. 设 f( )x 满足方程 $3f(x) + 4x^{2}f\left( - \frac{1}{x} \right) + \frac{7}{x} = 0$ ，求f( )x 的极大值与极小值.

26. 求由参数方程 $\left\{ \begin{matrix}
    x = t - \lambda\sin t, \\
    y = 1 - \lambda\cos t
    \end{matrix} \right.\$ 所确定的函数y y x= ( )的极值，其中 $0 < \lambda < 1$

27.若 $0 < a < b$ ，证明： $(1 + a)\ln(1 + a) + (1 + b)\ln(1 + b) < (1 + a + b)\ln(1 + a + b).$

28. 设 $x \in (0,1)$ ，证明： $\frac{1}{\ln 2} - 1 < \frac{1}{\ln(1 + x)} - \frac{1}{x} < \frac{1}{2}$

29. 在区间( , )-∞ +∞ 内确定方程 $|x|^{\frac{1}{4}} + |x|^{\frac{1}{2}} - \cos x = 0$ 根的个数.

30. 方程 $x\mathbf{e}^{- x} = a(a > 0)$ 有几个实根.

31. 设 x ＞ 0 时，方程 $kx + \frac{1}{x^{2}} = 1$ 有且仅有一个实根，求k的取值范围.

32. 设曲线 $y = 4 - x^{2}$ 与 $y = 2x + 1$ 相交于A、B两点，C为弧段AB上的一点，问C点在何处时 $\bigtriangleup$ ABC的面积最大？并求此最大面积.

33. 求曲线 $y = x^{2}\ln(ax)(a > 0)$ 的拐点，并求当a 变动时，拐点的轨迹方程

34. 设 $a,b$ 是正数，证明： $a^{s}b^{t} \leq sa + tb$ ，其中s, t 是正数， $s + t = 1$

35. 对于 $i = 1,2,\cdots,n$ ，设 $0 < x_{i} < \pi$ 并且取 $\overline{x} = \frac{x_{1} + x_{2} + \cdots + x_{n}}{n}$ ，证明： $\prod_{i = 1}^{n}\frac{\sin x_{i}}{x_{i}} \leq \left( \frac{\sin\overline{x}}{\overline{x}} \right)^{n}$

36. 过正弦曲线 y x= sin 上点 $M\left( \frac{\pi}{2},1 \right)$ 处作一抛物线 $y = ax^{2} + bx + c$ ，使抛物线与正弦曲线在 M点具有相同的曲率与凹向，并写出M点处两曲线的公共曲率圆方程

## 综合题 2

1.  设 \$f ( x ) = { \\{ \\begin{array} { l l } { \\displaystyle \\operatorname\* { l i m } \_ { x \\infty } ( { \\frac { \| x \| \^ { 1 / n } } { n + { \\cfrac { 1 } { n } } } } + { \\frac { \| x \| \^ { 2 / n } } { n + { \\cfrac { 2 } { n } } } } + \\cdots + { \\frac { \| x \| \^ { n / n } } { n + { \\cfrac { n } { n } } } } ) , } & { x \\neq 0 } \\\\ { \\displaystyle \\operatorname\* { l i m } \_ { x \\infty } { \\frac { 1 } { n } } \\ln ( { \\frac { \\pi } { 2 } } - \\arctan n ) , } & { x = 0 } \\end{array} }\$ ，求 $f'(x)$

2.  求证极坐标方程 $r = f(\theta)$ 给出的曲线 C 在曲线上点 $M(\theta,f(\theta))$ 处的切线与向径 OM 的夹角$\varphi = \arctan\frac{f(\theta)}{f'(\theta)}$

3.  求证： $\frac{1}{2}\tan\frac{x}{2} + \frac{1}{4}\tan\frac{x}{4} + \cdots + \frac{1}{2^{n}}\tan\frac{x}{2^{n}} = \frac{1}{2^{n}}\cot\frac{x}{2^{n}} - \cot x$

4.  某人以 5/3(m/s)的速率，沿直径为 200/3(m)四周有围墙的圆形球场的一条直径前进，在与此直径相垂直的另一直径的一端有一灯，灯光照射人影于围墙上，问此人行进到离中心20/3(m)时，围墙上人影的移动速率是多少？

5.  设 $y = \cos(\beta\arcsin x)$ ，求 $y^{(n)}(0)$

6.  设 f ( ) x 在 $a \leq x \leq b$ 上有定义，并且有二阶导数. 证明：在 $a < x < b$ 内有

$\frac{1}{x - b}\left\lbrack \frac{f(x) - f(a)}{x - a} - \frac{f(b) - f(a)}{b - a} \right\rbrack = \frac{1}{2}f'(\xi)$ ，这里 $\xi$ 是a与b之间的某数.

7.  设 $f(x)\overleftarrow{if}(0,1)$ 内有三阶导数， $0 < a < b < 1$ ，证明：存在 $\xi \in (a,b)$ ，使得

$$f(b) = f(a) + \frac{1}{2}(b - a)\lbrack f'(a) + f'(b)\rbrack - \frac{(b - a)^{3}}{12}f^{'''}(\xi).$$

8.  证明方程 $\sum_{k = 0}^{2n + 1}\frac{x^{k}}{k!} = 0$ 有且仅有一个实数根，其中n为自然数

9.  设P(x)是一个实系数多项式. 构造多项式Q(x) 如下：

$$Q(x) = \left( x^{2} + 1 \right)P(x)P'(x) + x\left\lbrack \left( P(x) \right)^{2} + \left( P'(x) \right)^{2} \right\rbrack.$$

假定方程 $P(x) = 0$ 有n个大于1的互异实数根. 证明或否定下列结论：方程 $Q(x) = 0$ 至少有2n-1个互异的实数根.

10. 设函数在\[-2,2\]上二阶可导，且 $\left| f(x) \right| < 1$ ，又 $f^{2}(0) + \left\lbrack f'(0) \right\rbrack^{2} = 4$ . 试证在( 2,2)- 内至少存在一点 $\xi$ ，使得 $f(\xi) + f^{''}(\xi) = 0$

11. 设函数 f( )x 在 $(a, + \infty)$ 内有二阶导数，且 $f(a + 1) = 0,\lim_{xa^{+}}f(x) = 0,\lim_{x + \infty}f(x) = 0$ . 求证在$(a, + \infty)$ 内至少有一点 $\xi$ ，满足 $f^{''}(\xi) = 0$

12. 设s为正数，证明 $\frac{n^{s + 1}}{s + 1} < 1^{s} + 2^{s} + \cdots + n^{s} < \frac{(n + 1)^{s + 1}}{s + 1}$

13. 设函数 f( )x 二阶可导，且 $f(0) = 0,f'(0) = 0,f^{''}(0) > 0$ . 在曲线 $y = f(x)$ 上任意取一点$(x,f(x))(x \neq 0)$ 作曲线的切线，此切线在x轴上的截距记作u，求 $\lim_{x \rightarrow 0}\frac{xf(u)}{uf(x)}$

14. 设函数 f( )x 在 ( 1,1)- 上具有任意阶导数，且在 x=0 处所有导数都不等于零，设$f(x) = f(0) + f'(0)x + \cdots + \frac{f^{(n - 1)}(0)}{(n - 1)!}x^{n - 1} + \frac{f^{(n)}(\theta x)}{n!}x^{n},0 < \theta < 1$ . 试求 $\lim_{x \rightarrow 0}\theta$

15. 证明 sin1 是无理数.

16. 对于所有整数n＞1，证明： $\frac{1}{2ne} < \frac{1}{e} - \left( 1 - \frac{1}{n} \right)^{n} < \frac{1}{ne}$

17. 设n为自然数，试证 $\left( 1 + \frac{1}{2n + 1} \right)\left( 1 + \frac{1}{n} \right)^{n} < \mathbf{e} < \left( 1 + \frac{1}{2n} \right)\left( 1 + \frac{1}{n} \right)^{n}$

18 . 设 f( )x 是 二 次 可 微 的 函 数 ， 满 足 $f(1) = 6,f'(1) = 0$ ， 且 任 意 的 $x \geq 1$ 有$x^{2}f^{''}(x) - 3xf'(x) - 5f(x) \geq 0$ . 证明：对 $\forall x \geq 1$ ，都有 $f(x) \geq x^{5} + \frac{5}{x}$
chars=11667 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第 2 章 一元函数微分学 | part=7/10
$$\begin{aligned}
g'(x) & = - \sqrt{2}\sin\sqrt{2}x \cdot \left( x^{2} + \sqrt{1 + x^{4}} \right) + \cos\sqrt{2}x \cdot \left( 2x + \frac{2x^{3}}{\sqrt{1 + x^{4}}} \right) \\
 & = ( - \sqrt{2}\sin\sqrt{2}x \cdot \sqrt{1 + x^{4}} + 2x\cos\sqrt{2}x) \cdot \frac{x^{2} + \sqrt{1 + x^{4}}}{\sqrt{1 + x^{4}}}
\end{aligned}$$

设 $\varphi(x) = - \sqrt{2}\sin\sqrt{2}x \cdot \sqrt{1 + x^{4}} + 2x\cos\sqrt{2}x$ ，则

$$\varphi'(x) = - 2\cos\sqrt{2}x \cdot (\sqrt{1 + x^{4}} - 1) - \sqrt{2}\sin\sqrt{2}x \cdot \frac{2x^{3}}{\sqrt{1 + x^{4}}} - 2\sqrt{2}x\sin\sqrt{2}x < 0.$$

因此，当 $x \in \left( 0,\frac{\sqrt{2}\pi}{4} \right)$ 时， $\varphi(x)$ 单调减少，又 $\varphi(0) = 0$ ，所以 $\varphi(x) < 0$

由（\*）式知 $g'(x) < 0$ ，g( )x 在区间 $\left( 0,\frac{\sqrt{2}\pi}{4} \right)$ 单调减少，所以 $g(x) < g(0) = 1$ . 得证.

方法3 将所证不等式变形

$$\begin{aligned}
\cos\sqrt{2}x & < - x^{2} + \sqrt{1 + x^{4}} \Leftrightarrow (\cos\sqrt{2}x + x^{2})^{2} < 1 + x^{4} \\
 & \Leftrightarrow \cos^{2}\sqrt{2}x + 2x^{2}\cos\sqrt{2}x < 1 \\
 & \Leftrightarrow 2x^{2}\cos\sqrt{2}x < \sin^{2}\sqrt{2}x \Leftrightarrow 2x^{2} < \tan\sqrt{2}x \cdot \sin\sqrt{2}x.
\end{aligned}$$

令 $h(x) = \tan x \cdot \sin x - x^{2},\quad x \in \left( 0,\frac{\pi}{4} \right)$ ，则

$$h'(x) = \sec^{2}x\sin x + \tan x \cdot \cos x - 2x = \tan x\left( \frac{1}{\cos x} + \cos x \right) - 2x \geq 2(\tan x - x) > 0,$$

对 $x \in \left( 0,,\frac{\pi}{2} \right)$ ，有 $h(x) = \tan x \cdot \sin x - x^{2} > h(0) = 0$ ，从而

$$\tan\sqrt{2}x \cdot \sin\sqrt{2}x > 2x^{2},x \in \left( 0,\frac{\sqrt{2}\pi}{4} \right)$$

评注 用单调性用来证明不等式是很常用的方法，其步骤为：

（1）将不等式变形为 $F(x) \geq 0$ 或 $F(x) \leq 0$ 的形式，使 $F'(x)$ 容易计算；

（2）根据 $F'(x)$ 的符号讨论 $F(x)$ 的增减性或极值,由此确定 $F(x)$ 的符号；

（3）当 $F'(x)$ 的符号不易判断的时候，可再次求导利用单调性作判别.

涉及更高阶导数的情况有下面例题的结论：

例 26 设 f( )x 与 $g(x)$ 在 $\lbrack a, + \infty)$ 上 n 阶可导，且 $f^{(k)}(a) = g^{(k)}(a)(k = 0,1,2,\cdots,n - 1)$ $f^{(n)}(x) > g^{(n)}(x)(x > a)$ . 则当 $x > a$ 时，有 $f(x) > g(x)$

分析 令 $F(x) = f(x) - g(x)$ ，只需证 $x > a$ 时， $F(x) > 0$ . 题设条件涉及函数的高阶导数，考虑用泰勒公式.

证明 令 $F(x) = f(x) - g(x)\ ,x \geq a$ . 则

$$F^{(k)}(x) = f^{(k)}(x) - g^{(k)}(x),(k = 0,1,2,\ldots,n)$$

由 $f^{(k)}(a) = g^{(k)}(a)(k = 0,1,2,\cdots,n - 1)$ 及 $F(x)$ 在 $x = a$ 点的n - 1阶泰勒公式得

$$F(x) = \frac{F^{(n)}(\xi)}{n!}(x - a)^{n}\quad(a < \xi < x)$$

因为 $F^{(n)}(\xi) = f^{(n)}(\xi) - g^{(n)}(\xi) > 0$ ，所以 $F(x) > 0$ . 即 $f(x) > g(x)$

例27 证明不等式： $\left( \frac{\sin x}{x} \right)^{3} \geq \cos x,\ \left( 0 < |x| < \frac{\pi}{2} \right)$

分析 只需证 $\sin^{3}x \cdot (\cos x)^{- 1} \geq x^{3}\left( 0 < x < \frac{\pi}{2} \right)$ . 容易看出，该题要用函数的单调性来证明是比较困难的，可考虑借用上例的结论.

证明 记 $f(x) = \sin^{3}x \cdot (\cos x)^{- 1},g(x) = x^{3}$ ，则

$f'(x) = 2\sin^{2}x + (\cos x)^{- 2} - 1,g'(x) = 3x^{2}$ ，有 $f'(0) = g'(0) = 0$

$f^{''}(x) = 4\sin x\cos x + 2(\cos x)^{- 3}\sin x\ ,g^{''}(x) = 6x$ ，有 $f^{''}(0) = g^{''}(0) = 0$

$f^{''}(x) = 4\cos 2x - 6(\cos x)^{- 4}\sin x + 2(\cos x)^{- 2},g^{''}(x) = 6$ ，有 $f^{''}(0) = g^{''}(0) = 6$

$$f^{(4)}(x) = \left\lbrack 24(\cos x)^{- 5} - 8(\cos x)^{- 3} - 16\cos x \right\rbrack\sin x,\quad g^{(4)}(x) = 0$$

当 $0 < x < \frac{\pi}{2}$ 时， $0 < \cos x < 1$ ，则 $(\cos x)^{- 5} > (\cos x)^{- 3} > \cos x\ ,\ f^{(4)}(x) > 0 = g^{(4)}(x)$

由上例结论知 $f(x) > g(x)\left( 0 < x < \frac{\pi}{2} \right)$ ，即有 $\left( \frac{\sin x}{x} \right)^{3} \geq \cos x$

由于不等式两边都是偶函数，所以当 $0 < |x| < \frac{\pi}{2}$ 时，不等式仍成立

例 28 设f( )x 是二次可微的函数，满足 $f(0) = 1,f'(0) = 0$ ，且任意的 $x \geq 0$ 有 $f^{''}(x) - 5f'(x) +$ $6f(x) \geq 0$ . 证明：对每个 $x \geq 0$ ，都有 $f(x) \geq 3e^{2x} - 2e^{3x}$

分析 由于 $\lbrack f^{''}(x) - 2f'(x)\rbrack - 3\lbrack f'(x) - 2f(x)\rbrack \geq 0$ ，令 $g(x) = f'(x) - 2f(x)$ ，则 $g'(x) - 3g(x) \geq 0$ 因此 $\lbrack g(x)\mathbf{e}^{- 3x}\rbrack' \geq 0$ ，从而可利用函数的单调性.

证明 令 $g(x) = f'(x) - 2f(x)$ ，则 $g'(x) - 3g(x) \geq 0$ ，因此 $\lbrack g(x)e^{- 3x}\rbrack' \geq 0$ ，当 $x \geq 0$ 时 $g(x)e^{- 3x}$ 单调增加，有

$$g(x)e^{- 3x} \geq g(0) = - 2 \Rightarrow f'(x) - 2f(x) \geq - 2e^{3x}.$$

上式两边同乘以 \$ { } \^ { - 2 x }\$ ，又有

$$\lbrack f(x)e^{- 2x}\rbrack' \geq - 2e^{x},\text{即}\lbrack f(x)e^{- 2x} + 2e^{x}\rbrack' \geq 0,$$

再由单调性，得

$$f(x)e^{- 2x} + 2e^{x} \geq f(0) + 2 = 3,\text{即}f(x) \geq 3e^{2x} - 2e^{3x}.$$

评注 事实上，函数 $g(x) = 3e^{2x} - 2e^{3x}$ 是二阶线性齐次微分方程 $y^{''} - 5y' + 6y = 0$ 满足初值条件$y(0) = 1,y'(0) = 0$ 的解. 读者可由此得到更一般的结论.

例29 若a是一个正常数，证明方程 $a\mathbf{e}^{x} = 1 + x + \frac{x^{2}}{2}$ 恰有一个实根.

分析 利用连续函数的介值定理证明方程有根，由单调性或反证法证明根唯一.

解 方法1 设 $f(x) = ae^{x} - 1 - x - \frac{x^{2}}{2}$ ，显然 $f(x) \in C( - \infty, + \infty)$

又 $\lim_{x - \infty}f(x) = - \infty,\quad\lim_{x + \infty}f(x) = + \infty$ 故 $f(x) = 0$ 有实根.

下面证明根的唯一性：

$$f'(x) = ae^{x} - 1 - x = a\left( 1 + x + \frac{e^{\xi}}{2}x^{2} \right) - 1 - x(\xi\text{介于}0\text{与}x\text{之间})$$

当 $a \geq 1$ 时， $f'(x) \geq \frac{e^{\xi}}{2}x^{2} > 0$ ，f( )x 单调增加， $f(x) = 0$ 的根唯一；

当 $0 < a < 1$ 时，若f( )x 至少有两个根，设 $x_{1},x_{2}$ 是其中最小的两个，且 $x_{1} < x_{2}$ ，由 $f(0) \neq 0$ ，知$x_{1}x_{2} \neq 0$ . 又 $\lim_{x \rightarrow - \infty}f(x) = - \infty$ ，则必有 $f'(x_{1}) \geq 0,f'(x_{2}) \leq 0$

但 $f'(x_{2}) = ae^{x_{2}} - 1 - x_{2} = f(x_{2}) + \frac{x_{2}^{2}}{2} > 0$ ，矛盾. 所以方程不可能有两个以上的根.

方法2 设 $f(x) = \frac{1 + x + \frac{x^{2}}{2}}{e^{x}} - a$ （好处：避开a对 $e^{x}$ 的影响！）

则 $\lim_{x - \infty}f(x) = + \infty,\lim_{x + \infty}f(x) = - a < 0$ ，且

$$f'(x) = \frac{e^{x}(1 + x) - \left( 1 + x + \frac{x^{2}}{2} \right)e^{x}}{e^{2x}} = \frac{x^{2}}{2e^{x}} > 0.$$

所以原方程恰有一个实根.

评注 当方程中有字母参数不便讨论时，最好作恒等变形将字母参数分离出来.

例30 讨论方程 $a^{x} = bx(a > 1)$ 实根的个数.

分析 即求函数 $f(x) = a^{x} - bx$ 的零点个数. 用连续函数的介值定理，需对 f x( ) 的极值及$\lim_{x \rightarrow - \infty}f(x),\lim_{x \rightarrow + \infty}f(x)$ 的符号作讨论.

解 令 $f(x) = a^{x} - bx$ ，则 $f'(x) = a^{x}\ln a - b$

（1）当 $b < 0$ 时， $f'(x) > 0,\quad f(x)$ 单调增加，而

$$\lim_{x \rightarrow - \infty}f(x) = - \infty,\quad\lim_{x \rightarrow + \infty}f(x) = + \infty,$$

由介值定理知，方程f x( ) 0= 在 $( - \infty, + \infty)$ 内有且仅有一个根.

（2）当 $b > 0$ 时，令f x′( ) 0= 得唯一驻点 $x_{0} = \log_{a}\frac{b}{\ln a} = \frac{\ln b - \ln\ln a}{\ln a}$ ，因 $f^{''}(x_{0}) = a^{x_{0}}(\ln a)^{2} > 0$ 所以

$$f\left( x_{0} \right) = a^{\log_{a}\frac{b}{\ln a}} - b\log_{a}\frac{b}{\ln a} = \frac{b}{\ln a} - b\frac{\ln b - \ln\ln a}{\ln a} = \frac{b}{\ln a}\ln\frac{e\ln a}{b}$$

为 f x( ) 在 $( - \infty, + \infty)$ 上的最小值.

又 $\lim_{x - \infty}f(x) = + \infty,\quad\lim_{x + \infty}f(x) = + \infty.$

因此，当 $f(x_{0}) < 0$ ，即 $\frac{b}{\ln a}\ln\frac{elna}{b} < 0$ ，此时 $b > elna$ ，方程 $f(x) = 0$ 有两个实根；

当 $f(x_{0}) > 0$ ，即 $0 < b < \mathsf{eln}a$ 时，方程无实根；

当 $f(x_{0}) = 0$ ，即 $b = elna$ 时，方程有唯一实根.

（3）当 $b = 0$ 时，原方程为 $\mathbf{a}^{x} = 0$ ，无实根.

评注 确定连续函数的零点（方程的根）的个数方法如下：

（1）用函数的极值点将其定义区间分成若干个单调区间，这样每个单调区间至多只有一个零点；

（2）计算各单调区间端点的函数值（极值），若为开区间，则需计算端点的极限值，并由连续 $z = 3$ 数的介值定理判断在各单调区间内函数是否有零点.

例31 求方程 $x^{2}\sin\frac{1}{x} = 2x - 501$ 的近似解，精确到0.001.

分析 为求得满足题设条件的近似解，只需将 $sin\frac{1}{x}$ 作一阶泰勒展开，并估计其误差.

解 由泰勒公式 $\sin t = t - \frac{\sin(\theta t)}{2}t^{2}(0 < \theta < 1)$ ，令 $t = \frac{1}{x}$ 得

$$\sin\frac{1}{x} = \frac{1}{x} - \frac{\sin\left( \frac{\theta}{x} \right)}{2x^{2}},$$

代入原方程得

$$x - \frac{1}{2}\sin\left( \frac{\theta}{x} \right) = 2x - 501,\text{即}x = 501 - \frac{1}{2}\sin\left( \frac{\theta}{x} \right)$$

由此知 $x > 500$ $0 < \frac{\theta}{x} < \frac{1}{500}$ ，则有

$$|x - 501| = \frac{1}{2}\left| \sin\left( \frac{\theta}{x} \right) \right| \leq \frac{1}{2}\frac{\theta}{x} < \frac{1}{1000} = 0.001$$

所以， $x = 501$ 是满足题设条件的解.

例32 设函数f( )x 满足方程 $\frac{1}{x}f'(x) + 3x\lbrack f'(x)\rbrack^{2} = \left( 1 + \frac{1}{x} \right)\ln^{2}(1 + x) - x$ ，若 $x_{0} > 0$ 是f( )x 的一个驻点，能否确定 $x_{0}$ 是f( )x 的极值点？若是，说明是极大值点还是极小值点.

分析 由于 $f'(x_{0}) = 0$ ，若 $f^{''}(x_{0}) \neq 0$ ，则 $x_{0}$ 就是f( )x 的极值点，是极大还是极小取决于 $f^{''}(x_{0})$ 的符号.

解 由所给方程和 $f'(x_{0}) = 0$ 知 $f^{''}(x_{0}) = (1 + x_{0})\ln^{2}(1 + x_{0}) - x_{0}^{2}$

下证 $f^{''}(x_{0}) < 0$ ：

记 $\varphi(x) = (1 + x)\ln^{2}(1 + x) - x^{2}$ ，因为

$$\varphi'(x) = \ln^{2}(1 + x) + 2\ln(1 + x) - 2x,\quad\varphi^{''}(x) = \frac{2}{1 + x}\lbrack\ln(1 + x) - x\rbrack$$

当 $x > 0$ 时，由 $\ln(1 + x) < x$ ，知 $\varphi^{''}(x) < 0$ ，所以 $\varphi'(x)$ 单调减少，又 $\varphi'(0) = 0.$ , 得 $\varphi'(x) < 0$ ，故 $\varphi(x)$ 在 $x > 0$ 单调减少，又 $\varphi(0) = 0$ ，所以 $\varphi(x) < 0$

根据上面的判断知，f( )x 在 $x_{0}$ 点取得极大值.

例33 求函数 $f(x) = |x|e^{- |x - 1|}$ 的极值.

分析 去掉绝对值，将函数用分段函数表示. 求出函数的驻点与不可导点再确定其极值

解 $f(x) = |x|e^{- |x - 1|} = \left\{ \begin{matrix}
 - xe^{x - 1}, & x < 0 \\
0, & x = 0 \\
xe^{x - 1}, & 0 < x < 1 \\
1, & x = 1 \\
xe^{1 - x}, & 1 < x
\end{matrix} \right.\$ , 显然 f( )x 在 x = 0 , 1 处不可导. 且有

$f'(x) = \left\{ \begin{matrix}
e^{x - 1}( - 1 - x),x < 0, \\
e^{x - 1}(1 + x),0 < x < 1, \\
e^{1 - x}(1 - x),x > 1.
\end{matrix} \right.\$ , 令 f x′( ) 0= 得唯一驻点 $x = - 1$

列表讨论如下：

-------- --------- -------- -------- -------- -------- -------- --------
  x        (-∞,-1)   -1       (-1,0)   0        (0,1)    1        (1,+∞)

f\'(x)   \+                 \-                \+                \-

f(x)     ↗         极大     ↘        极小     ↗        极大     ↘
  -------- --------- -------- -------- -------- -------- -------- --------

由此可知 $f( - 1) = \mathtt{e}^{- 2}$ 是函数的极大值； $f(0) = 0$ 是函数的极小值；f(1) 1= 是函数的极大值.评注 （1）求函数的极值，要注意对不可导点的讨论；

（2）当可能的极值点较多时，采用列表的方式作讨论较为简便

例 34 设 $y = f(x)$ 在点 $x_{0}$ 处 $n(n \geq 3)$ 阶可导，且 $f^{(k)}(x_{0}) = 0,(k = 1,2,\cdots,n - 1)$ . 证明：若 $f^{(n)}$ $(x_{0}) \neq 0$ ，当 n 为奇数时， $x_{0}$ 不是函数 $f(x)$ 的极值点， $(x_{0},f(x_{0}))$ 是曲线 $y = f(x)$ 的拐点；当 n 为偶数时， $x_{0}$ 是函数 $f(x)$ 的极值点， $(x_{0},f(x_{0}))$ 不是曲线 $y = f(x)$ 的拐点.

分析 $x_{0}$ 是否是 $f(x)$ 的极值点，在于 $f'(x)$ 在点 x 的左右两侧附近是否异号； $x_{0}$ $(x_{0},f(x_{0}))$ 是否为曲线的拐点，在于 $f^{''}(x)$ 在点 $x_{0}$ 的左右两侧附近是否异号. 由于 $f^{(k)}(x_{0}) = 0,(k = 1,2,\cdots,n - 1)$ ，所以只需将 $f'(x)$ 与 $f^{''}(x)$ 在点 $x_{0}$ 分别作 $n - 1$ 与 $n - 2$ 阶泰勒展开.

解 将 $f'(x)$ 与 $f^{''}(x)$ 在点 $x_{0}$ 处分别作n-1与 $n - 2$ 阶泰勒展开，有

$$f'(x) = \frac{f^{(n)}(x_{0})}{(n - 1)!}(x - x_{0})^{n - 1} + o((x - x_{0})^{n - 1})$$

$$f^{''}(x) = \frac{f^{(n)}(x_{0})}{(n - 2)!}(x - x_{0})^{n - 2} + o((x - x_{0})^{n - 2})$$

由于 $f^{(n)}(x_{0}) \neq 0$ ，不妨设 $f^{(n)}(x_{0}) > 0$

（1）当n为奇数时，由①式知 $f'(x)$ 在点 $x_{0}$ 的左右两侧附近是同号的（为正），由②式知 $f^{''}(x)$ 在点 $x_{0}$ 的左右两侧附近是异号的，所以 $x_{0}$ 不是函数的极值点， $(x_{0},f(x_{0}))$ 是曲线 $y = f(x)$ 的拐点.

（2）当 n 为偶数时，由①式知 $f'(x)$ 在点 $x_{0}$ 的左右两侧附近是异号的，由②式知 $f^{''}(x)$ 在点 $x_{0}$ 的左右两侧附近是同号的（为正），所以 $x_{0}$ 是函数的极值点， $(x_{0},f(x_{0}))$ 不是曲线 $y = f(x)$ 的拐点.

例 35 设 f 是二次可微的实值函数，且满足 $f(x) + f^{''}(x) = - xg(x)f'(x)$ ，其中对所有实数$x,g(x) \geq 0$ . 证明： $\left| f(x) \right|$ 有界.

分析 等式左边乘以 $2f'(x)$ 便是 $\left( f(x) \right)^{2} + \left( f'(x) \right)^{2}$ 的导数，由此容易判定该函数在 $x = 0$ 取得最大值，从而有界. 所以 $\left| f(x) \right|$ 也有界.

$$\text{解}\quad\frac{1}{2}\lbrack(f(x))^{2} + (f'(x))^{2}\rbrack' = f(x)f'(x) + f'(x)f^{''}(x) = - xg(x)(f'(x))^{2}\left\{ \begin{matrix}
 > 0,x < 0 \\
 < 0,x > 0,
\end{matrix} \right.\ $$

所以 $F(x) = (f(x))^{2} + (f'(x))^{2}$ 在 $x = 0$ 处取得极大值也为最大值. 所以有 $0 \leq F(x) \leq F(0)$ ，故$F(x) = (f(x))^{2} + (f'(x))^{2}$ 有界，从而 $\left| f(x) \right|$ 有界.

例36 求所有实数α的集合，使得对于任意正数 $x,y$ ，有不等式 $x \leq \frac{\alpha - 1}{\alpha}y + \frac{1}{\alpha}\frac{x^{\alpha}}{y^{\alpha - 1}}$ 成立.

分析 记 $f(y) = \frac{\alpha - 1}{\alpha}y + \frac{1}{\alpha}.\frac{x^{\alpha}}{y^{\alpha - 1}}$ ，只需讨论α的范围，使f( )y 在 $(0, + \infty)$ 内的最小值大于或等于x即可.

解 记 $f(y) = \frac{\alpha - 1}{\alpha}y + \frac{1}{\alpha}.\frac{x^{\alpha}}{y^{\alpha - 1}},(y > 0)$ ，则 $f'(y) = \frac{\alpha - 1}{\alpha}\left\lbrack 1 - \left( \frac{x}{y} \right)^{\alpha} \right\rbrack$

当 $\alpha \neq 1$ 时，令 $f'(y) = 0$ 得唯一的驻点 $y = x$

（1）当 $\alpha < 1$ 时，若 $y < x$ ，则 $f'(y) > 0$ ；若 $y > x$ ，则 $f'(y) < 0$ ；所以 $y = x$ 是 $f(y)$ 的极大值点，也是最大值点. 其最大值为 $f(x) = x$ . 此时不等式不可能成立.

（2）当 $\alpha > 1$ 时，若 $y < x$ ，则 $f'(y) < 0$ ；若 $y > x$ ，则 $f'(y) > 0$ ；所以 $y = x$ 是 $f(y)$ 的极小值点，也是最小值点. 其最小值为 $f(x) = x$ . 此时有 f( )y x≥ .

（3）当 $\alpha = 1$ 时，有 $f(y) \equiv x$

故使所给不等式成立的α的范围是\[1, )+∞ .
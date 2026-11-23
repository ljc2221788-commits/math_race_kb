chars=11525 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol1 | ch=# 第4章 多元函数微分学 | part=1/7
<!-- src_book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | volume=vol1 | chapter=# 第4章 多元函数微分学 -->
# 第4章 多元函数微分学

知识结构

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId101.jpg){width="6.0in" height="4.0211406386701665in"}

## 4.1 多元函数的极限与连续

多元函数的极限是多元函数微分学的基础. 高等数学讨论了二元函数的极限（二重极限）. 二重极限保持了一元函数极限的很多良好性质，如唯一性、局部有界性、局部保号性、夹逼性质、四则运算性质与复合运算性质等. 但由于平面上点趋于某定点的方式的多样性，又使得二重极限较一元函数的极限更为复杂. 学习中要掌握求二重极限的一些常用方法，以及判定极限不存在的方法

例1 求对任意 $x,y \in \mathbf{R}$ ，满足条件 $\left| f(x + y) - f(x - y) - y \right| \leq y^{2}$ 的函数 f .

分析 作变量代换，将已知不等式转化为函数增量与自变量增量比的形式，再取极限转化为微分方程求解.

解 记 $u = x + y,\nu = x - y$ ，作函数 $g(t) = f(t) - \frac{t}{2}$ ，则条件 $\left| f(x + y) - f(x - y) - y \right| \leq y^{2}$ 转化为

$$\left| g(u) - g(v) \right| \leq \frac{(u - v)^{2}}{4}.$$

当 $u \neq \nu$ 时，有 $\left| \frac{g(u) - g(\nu)}{u - \nu} \right| \leq \frac{|u - \nu|}{4}$ ，令 $u \rightarrow \nu$ 得到

$\lim_{u \rightarrow \nu}\frac{g(u) - g(\nu)}{u - \nu} = 0$ ，即 \$g \^ { \\prime } ( \\nu ) = 0 ( \\nu \\in { \\bf R } )\$

所以 $g(t)$ 是常函数. 又 $g(0) = f(0)$ ，所以 $f(x) = \frac{x}{2} + f(0)$

例2 求极限 \$\\operatorname\* { l i m } \_ { x \\to 0 \\atop y \\to 0 } ( x \^ { 2 } + y \^ { 2 } ) \^ { x \^ { 2 } y \^ { 2 } }\$

分析 由于 $\lim_{u \rightarrow 0^{+}}u^{u} = 1$ ，可将极限变形为 $\lim_{\overset{x \rightarrow 0}{y \rightarrow 0}}(x^{2} + y^{2})^{x^{2}y^{2}} = \lim_{\overset{x \rightarrow 0}{y \rightarrow 0}}\lbrack(x^{2} + y^{2})^{x^{2} + y^{2}}\rbrack^{\frac{x^{2}y^{2}}{x^{2} + y^{2}}}$ ，只需计算\$\\operatorname\* { l i m } \_ { x \\to 0 \\atop y \\to 0 } { \\frac { x \^ { 2 } y \^ { 2 } } { x \^ { 2 } + y \^ { 2 } } }\$

解 由于 $0 \leq \mid xy \mid \leq \frac{x^{2} + y^{2}}{2}$ ，则

$$0 \leq \left| \frac{x^{2}y^{2}}{x^{2} + y^{2}} \right| \leq \frac{x^{2} + y^{2}}{4} \rightarrow 0(x \rightarrow 0,y \rightarrow 0)$$

由洛必达法则，易知 $\lim_{u \rightarrow 0^{+}}u^{u} = 1$ ，所以

$$\lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}(x^{2} + y^{2})^{x^{2}y^{2}} = \lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\lbrack(x^{2} + y^{2})^{x^{2} + y^{2}}\rbrack^{\frac{x^{2}y^{2}}{x^{2} + y^{2}}} = 1$$

例3 讨论函数的连续性 $f(x,y) = \left\{ \begin{matrix}
\sin(x^{2}y) \\
{x^{2} + y}^{2} \\
0,\quad(x,y) = (0,0)
\end{matrix} \right.\$

分析 当 $(x,y) \neq (0,0)$ 时，函数显然连续；当 $(x,y) = (0,0)$ 时，只需计算是否有 \$\\operatorname\* { l i m } \_ { x 0 \\atop y 0 } f ( x , y ) = 0\$

解 方法 $\text{ 1 }\overset{\because}{=}\lbrack(x,y) \neq (0,0)$ 时， $f(x,y) = \frac{\sin(x^{2}y)}{x^{2} + y^{2}}$ 是初等函数，在其定义区域内处处连续.

又

$$\lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}f(x,y) = \lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\frac{\sin(x^{2}y)}{x^{2} + y^{2}} = \lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\frac{\sin(x^{2}y)}{x^{2}y} \cdot \frac{x^{2}y}{x^{2} + y^{2}},$$

其中

$$\lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\frac{\sin(x^{2}y)}{x^{2}y}\overset{u = x^{2}y}{= = =}\lim_{u \rightarrow 0}\frac{\sin u}{u} = 1,\quad\left| \frac{x^{2}y}{x^{2} + y^{2}} \right| \leq \frac{1}{2}|x|\overset{x \rightarrow 0}{\rightarrow}0,$$

所以 \$\\operatorname\* { l i m } \_ { x \\to 0 \\atop \\nu \\to 0 } f ( x , y ) = 0 = f ( 0 , 0 )\$ ，函数在(0,0)点连续，所以函数在全平面上处处连续

方法2 取极坐标 $x = \rho\cos\theta,\ y = \rho\sin\theta$ ，则 $(x,y) \rightarrow (0,0)\mathbb{H},$ ，有 $\rho \rightarrow 0$ . 则

$$\lim_{\substack{x \rightarrow 0 \\ y \rightarrow 0}}\frac{\sin(x^{2}y)}{x^{2} + y^{2}} = \lim_{\rho \rightarrow 0}\frac{\sin(\rho^{3}\cos^{2}\theta\sin\theta)}{\rho^{2}} = \lim_{\rho \rightarrow 0}\frac{\rho^{3}\cos^{2}\theta\sin\theta}{\rho^{2}} = 0$$

评注 当极限式中有 $x^{2} + y^{2}$ 的因子时，用极坐标代换求极限是比较方便的，读者可考虑对例2中的极限用极坐标代换.

计算二重极限的常用方法有：

（1）通过恒等变形，将函数化为在极限点的连续函数，则极限值等于函数值；

（2）作变量代换(或用极坐标)，转化为一元函数的极限；

（3）利用极限的四则运算性质、无穷小的性质；

（4）利用夹逼原理.

例 4 设函数 $f(x,y) = \left\{ \begin{matrix}
\frac{x^{2}y}{x^{4} + y^{2}},\ x^{2} + y^{2} \neq 0 \\
\ 0,\ x^{2} + y^{2} = 0
\end{matrix} \right.\$ ，证明当 ( , )x y 沿过点 (0,0) 的每一条射线$\left\{ \begin{matrix}
x = t\cos\alpha \\
y = t\sin\alpha
\end{matrix} \right.\ (0 < t < + \infty)$ 趋于点 时，(0,0) $f(x,y)$ 的极限等于 ，即f(0,0) $\lim_{t \rightarrow 0}f(t\cos\alpha,t\sin\alpha) = f(0,0)$ 但 $f(x,y)$ 在点(0,0) 不连续.

分析 要说明 $f(x,y)$ 在点(0,0)不连续，只需说明 $\lim_{(x,y) \rightarrow (0,0)}f(x,y)$ 不存在，或 $\lim_{(x,y)(0,0)}f(x,y) \neq$ $f(0,0)$

$$\lim_{t \rightarrow 0}f(t\cos\alpha,t\sin\alpha) = \lim_{t \rightarrow 0}\frac{t\cos^{2}\alpha\sin\alpha}{t^{2}\cos^{4}\alpha + \sin^{2}\alpha} = 0 = f(0,0)$$

又 $\lim_{(x,y)(0,0)}f(x,y) = \lim_{x0}\frac{kx^{4}}{x^{4} + k^{2}x^{4}} = \frac{k}{1 + k^{2}}$ ，与 k 有关，所以极限 $\lim_{(x,y) \rightarrow (0,0)}f(x,y)$ 不存在，从而 $f(x,y)$

在点 (0,0) 不连续.

评注 极限 $\lim_{t \rightarrow 0}f(t\cos\alpha,t\sin\alpha)$ 与 $\lim_{(x,y) \rightarrow (0,0)}f(x,y)$ 的极坐标代换 $\lim_{\rho \rightarrow 0}f(\rho\cos\theta,\rho\sin\theta)$ 是两个不同的极限，计算中不要产生混淆. 前者中的α是与变量t 无关的常数，极限是一元函数的极限；极坐标中的 $\rho$ 与 $\theta$ 是两个独立的变量，后者是二重极限. 当选定某条确定的路径 $\rho = \rho(\theta)$ 时， $\rho$ 与 $\theta$ 又有相应的函数关系.

对本例来说，用极坐标代换，其极限也是不存在的. 因为

$$\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{\rho \rightarrow 0}\frac{\rho\cos^{2}\theta\sin\theta}{\rho^{2}\cos^{4}\theta + \sin^{2}\theta}$$

沿曲线 $\rho = \frac{k\sin\theta}{\cos^{2}\theta} \rightarrow 0\ (\theta \rightarrow 0)$ ，得

$$\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{\rho \rightarrow 0}\frac{k\sin^{2}\theta}{k^{2}\sin^{2}\theta + \sin^{2}\theta} = \frac{k}{k^{2} + 1}$$

与 k 有关，所以极限不存在.

例5 设二元函数 $f(x,y) = \left\{ \begin{matrix}
\frac{(x + y)^{n}}{x^{2} + y^{2}},\ x^{2} + y^{2} \neq 0 \\
0,\ 
\end{matrix} \right.\$ ，求使 $f(x,y)$ 在点 处连续的正整数(0,0) $.n$ .

分析 由于 $0 \leq \frac{(x + y)^{2}}{x^{2} + y^{2}} \leq 2$ ，可知当 $n > 2$ 时， $\lim_{(x,y)(0,0)}f(x,y) = 0$ 函数连续；当 $n = 1$ 或2时，取特殊路径 $y = kx$ ，易知极限不存在.

解 当n=1时，沿直线 $y = x \rightarrow 0$ ，有

$$\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{(x,y) \rightarrow (0,0)}\frac{x + y}{x^{2} + y^{2}} = \lim_{x \rightarrow 0}\frac{2x}{2x^{2}} = \lim_{x \rightarrow 0}\frac{1}{x}$$

极限不存在，所以函数 $f(x,y)$ 在点 (0,0) 不连续.

当 $n = 2$ 时，沿直线 $y = kx0$ ，有

$$\lim_{(x,y) \rightarrow (0,0)}f(x,y) = \lim_{x \rightarrow 0}\frac{x^{2}(1 + k)^{2}}{x^{2}\left( 1 + k^{2} \right)} = \frac{(1 + k)^{2}}{1 + k^{2}}$$

与 k 有关，极限不存在. 从而不连续.

当 $n > 2$ 时，由于 $0 \leq \frac{(x + y)^{2}}{x^{2} + y^{2}} \leq 2$ ，则

$$\mid f(x,y) \mid = \frac{\mid x + y \mid^{n}}{x^{2} + y^{2}} = \mid x + y \mid^{n - 2}\frac{(x + y)^{2}}{x^{2} + y^{2}} \leq 2 \mid x + y \mid^{n - 2} \rightarrow 0((x,y) \rightarrow (0,0))$$

所以 $\lim_{(x,y)(0,0)}f(x,y) = 0 = f(0,0),f(x,y)$ 在点 (0,0) 连续.

综上可知，使f( , )x y 在点(0,0)连续的正整数 $n = 3,4,\cdots$

评注 （1）否定一个极限存在的常用方法是：

● 取一条特殊路径，说明沿该路径极限不存在；

● 取两条（或多条）不同同的路径，说明沿不同的路径极限值也不同.

（2）该例用极坐标代换计算极限会更为简便（请读者自行完成）.

例 6 设 $z = f(x,y)$ 满足 $\frac{\partial z}{\partial x} = - \sin y + \frac{1}{1 - xy}$ ，且有 $f(1,y) = \sin y$ ，讨论 f( , )x y 在点(1,1)的连续性.

分析 先求出f( , )x y 的表达式，再讨论连续性.

解 $f(1,1) = \sin 1$ ，当 $(x,y) \neq (1,1)$ 时，由 $\frac{\partial z}{\partial x} = - \sin y + \frac{1}{1 - xy}$ 对 求积分得x

$$z = - x\sin y - \frac{1}{y}\ln|1 - xy| + \varphi(y),$$

$\varphi(y)$ . 为待定函数 又由 $f(1,y) = \sin y;$ ，得

$$- \sin y - \frac{1}{y}\ln|1 - y| + \varphi(y) = \sin y$$

所以

$$\varphi(y) = 2\sin y + \frac{1}{y}\ln|1 - y|,$$

从而

$$f(x,y) = (2 - x)\sin y + \frac{1}{y}\ln\left| \frac{1 - y}{1 - xy} \right|.$$

由于 \$\\operatorname\* { l i m } \_ { x \\to 1 \\atop y \\to 1 } f ( x , y ) = \\sin 1 + \\operatorname\* { l i m } \_ { x \\to 1 } \\ln \\left\| { \\frac { 1 - y } { 1 - x y } } \\right\|\$ ，取 $x = y^{k} \rightarrow 1(k \in \mathbf{N})$ ，则有

$$\lim_{\substack{x \rightarrow 1 \\ y \rightarrow 1}}\ln\left| \frac{1 - y}{1 - xy} \right| = \lim_{y \rightarrow 1}\ln\left| \frac{1 - y}{1 - y^{k + 1}} \right| = \lim_{y \rightarrow 1}\ln\left| \frac{1}{y^{k} + y^{k - 1} + \cdots + y + 1} \right| = \ln\frac{1}{k + 1}$$

该极限与k有关，所以 \$\\operatorname\* { l i m } \_ { x \\to 1 \\atop y \\to 1 } f ( x , y )\$ 不存在，故函数f x y( , )在点(1,1)不连续.

习题 4.1

1.  设 $u(x,y) = y^{2}F(3x + 2y)$ , 其中 $u\left( x,\frac{1}{2} \right) = x^{2};$ ，求 $u(x,y)$

2.  已知 $z = \sqrt{y} + f(\sqrt{x} - 1)$ ，若当 $y = 1$ 时， $z = x$ ，求函数 f ( )t 和 z .

3.  求下列各极限：

（1） \$\\operatorname\* { l i m } \_ { x \\to 0 \\atop \\left. \\right\| - \\cos ( x \^ { 2 } + y \^ { 2 } ) } \\operatorname { s i n } ( x y \^ { 2 } )\$ ； （2） \$\\operatorname\* { l i m } \_ { x \\to 0 \\atop y \\to 0 } \\ln ( 1 + x y ) \^ { \\frac { 1 } { x + y } }\$ ； （3） $\lim_{x + \infty}(\frac{xy}{x^{2} + y^{2}})^{x^{2}}\sin(xy).$

4.  讨论函数 $f(x,y) = \left\{ \begin{matrix}
    \frac{(xy)^{n}}{x^{2} + y^{2}},\ x^{2} + y^{2} \neq 0 \\
    \ 0,\ 
    \end{matrix} \right.\$ 在(0,0) 点的连续性.

5.  讨论函数 $f(x,y) = \{\begin{matrix}
    x\sin(x - 2y) \\
    x - 2y \\
    0,
    \end{matrix},\ x \neq 2y$ 的连续性.

6.  试证：若函数 $f(x,y)$ 在点 $P(x_{0},y_{0})$ 的某邻域U P( )内的两个偏导数 $f_{x}(x,y)$ 与f $f_{y}(x,y)$ 均有界，则 $f(x,y)$ 在 $U(P)$ 内连续.

## 4.2 多元函数的偏导数与全微分

本节主要讨论多元函数偏导数、方向导数及全微分的概念与计算. 由于这些概念是一元函数相关概念的推广，所以在处理方式与计算方法上都有很多相似之处，学习中要善于类比、归纳，要善于将多元问题转化为一元问题去解决. 另一方面，由于变量个数的增加使得多元函数的变化规律较一元函数更为复杂，在研究上也更为困难，一元函数中的某些性质在多元函数中也不再保持（如与单调性相关的命题；函数的连续、偏导数存在、可微之间的关系等），学习中要注意这些相异性. 要掌握定理、法则的应用，还要明确它们成立的条件.

我们将本节内容分为两个单元，一是偏导数、方向导数及全微分的概念与计算，二是复合函数与隐函数的微分法.

## 1.偏导数、方向导与全微分的概念与计算

例1 设函数 $f(x,y)$ 可微， $\frac{\partial f}{\partial x} = - f(x,y),\ f\left( 0,\frac{\pi}{2} \right) = 1$ ，且满足 $\lim_{n \rightarrow \infty}\left( \frac{f\left( 0,y + \frac{1}{n} \right))^{n}}{f(0,y)} \right)^{n} = e^{coty}$ ，求$f(x,y)$

分析 利用偏导数的定义可算出所给等式左边的极限，再与右边比较可得一个微分方程，求解微分方程即可求得函数f( , )x y .

解 利用偏导数的定义

$$\lim_{n \rightarrow \infty}\left\lbrack \frac{f(0,y + \frac{1}{n})}{f(0,y)} \right\rbrack^{n} = \lim_{n \rightarrow \infty}\left\lbrack 1 + \frac{f(0,y + \frac{1}{n}) - f(0,y)}{f(0,y)} \right\rbrack^{n} = e^{\lim_{n \rightarrow \infty}\frac{f(0,y + \frac{1}{n}) - f(0,y)}{\frac{1}{n}f(0,y)}} = e^{\frac{f_{y}(0,y)}{f(0,y)}}$$

所给等式化为

$$e^{\frac{f_{y}(0,y)}{f(0,y)}} = e^{\cot y},\text{即}\frac{f_{y}(0,y)}{f(0,y)} = \cot y$$

对 y 积分得

$$\ln f(0,y) = \ln\sin y + \ln C,\text{即}f(0,y) = C\sin y.$$

代入 $f\widehat{\left( 0,\frac{\pi}{2} \right)} = 1$ ，得C=1，所以 $f(0,y) = \sin y$

又已知 $\frac{\partial f}{\partial x} = - f(x,y)$ ，解得

$$f(x,y) = \varphi(y)e^{- x}(\varphi(y)\text{为待定函数})$$

由 $f(0,y) = \sin y$ ，得 $\varphi(y) = \sin y$ ，故 $f(x,y) = e^{- x}\sin y$

例 2 设 $f(x,y) = \left\{ \begin{matrix}
\frac{x^{5}}{\left( y - x^{2} \right)^{2} + x^{6}},\ x^{2} + y^{2} \neq 0, \\
0,\ x^{2} + y^{2} = 0,
\end{matrix} \right.\$ 求

（1）使方向导数 $\left. \ \frac{\partial f}{\partial l} \right|_{(0,0)} \neq 0$ （方向 $l = (\cos\alpha,\sin\alpha),\alpha \in \lbrack 0,2\pi))$ α）的最大 值（记为 $\mathbf{\alpha}_{0})$ ）；

（2）过点 M(2, 1,3)- ，与直线 $L_{1}:\frac{x - 1}{1} = \frac{y}{- 1} = \frac{z + 2}{1}$ 相交，且与平面 $\pi_{1}:3x - 2y + z + 5 = 0$ 夹角为$\alpha_{0}$ 的直线L方程.

分析 （1）由于(0,0)是函数的分段点，所以 $\left. \ \frac{\partial f}{\partial l} \right|_{(0,0)}$ 需用定义计算.

（2）求直线L方程的方法有多种，关键是要求得L的方向向量或与已知直线 $L_{1}$ 的交点.

解 （1）设过原点方向向量为l的射线为Γ，( cos , sin )r rα α 是Γ上的任一点，则

$$\begin{aligned}
\frac{\partial f}{\partial l}|_{(0,0)} & = \lim_{r \rightarrow 0}\frac{f(r\cos\alpha,r\sin\alpha) - f(0,0)}{r} = \lim_{r \rightarrow 0}\frac{\frac{r^{5}\cos^{5}\alpha}{(r\sin\alpha - r^{2}\cos^{2}\alpha)^{2} + r^{6}\cos^{6}\alpha}}{r} \\
 & = \lim_{r \rightarrow 0}\frac{r^{2}\cos^{5}\alpha}{(\sin\alpha - r\cos^{2}\alpha)^{2} + r^{4}\cos^{6}\alpha} = \left\{ \begin{matrix}
1, & \alpha = 0 \\
 - 1, & \alpha = \pi. \\
0, & \text{其他}
\end{matrix} \right.\ 
\end{aligned}$$

因此使 $\left. \ \frac{\partial f}{\partial l} \right|_{(0,0)} \neq 0$ α的最大 值 $\alpha_{0} = \pi$

（2）方法 1 设L 的方向向量为 $\mathbf{s} = (l,m,n)$ ，则由L 过点M(2, 1,3)- 及与直线 $L_{1}$ 相交知向量$\overrightarrow{M_{0}M},s_{1},s$ 共面（其中 $M_{0}(1,0, - 2) \in L_{1},s_{1} = (1, - 1,1)$ 是 $L_{1}$ 的方向向量），于是有
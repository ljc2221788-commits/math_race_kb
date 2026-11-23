# 卡片: puheping_vol1_ch003_p8
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 2 章 一元函数微分学
卷/分册: vol1 | 片段: _p8
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId52.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $g'(x) = \frac{(1 + x)\ln^{2}(1 + x) - x^{2}}{x^{2}(1 + x)\ln^{2}(1 + x)}$
- $$
\begin{aligned}
\lim_{n \rightarrow \infty}f(n) & = \lim_{x \rightarrow 0^{+}}\left( \frac{1}{\ln(1 + x)} - \frac{1}{x} \right) = \lim_{x \rightarrow 0^{+}}\frac{x - \ln(1 + x)}{x\ln(1 + x)} \\
 & = \lim_{x \rightarrow 0^{+}}\frac{x - \ln(1 + x)}{x^{2}} = \lim_{x \rightarrow 0^{+}}\frac{x}{2x(1 + x)} = \frac{1}{2}.
\end{aligned}
$$
- $y(0) = d = 0,y'(0) = c = 0,y\left( x_{0} \right) = ax_{0}^{3} + bx_{0}^{2} + cx_{0} + d = h,y'\left( x_{0} \right) = 3ax_{0}^{2} + 2bx_{0} + c = 0$
- $y = - \frac{2h}{x_{0}^{3}}x^{3} + \frac{3h}{x_{0}^{2}}x^{2} = - \frac{h}{x_{0}^{2}}\left( \frac{2}{x_{0}}x^{3} - 3x^{2} \right)$
- $\frac{dy}{dt} = \frac{dy}{dx} \cdot \frac{dx}{dt} = - \frac{h}{x_{0}^{2}}\left( \frac{6}{x_{0}}x^{2} - 6x \right) \cdot \frac{dx}{dt}$
- $y = \frac{f(b) - f(a)}{b - a}(x - a) + f(a),$
- $d = \frac{\left| f(a) + f(b) - 2f\left( \frac{a + b}{2} \right) \right|}{2\sqrt{1 + \left( \frac{f(b) - f(a)}{b - a} \right)^{2}}}$
- $f(a) - f\left( \frac{a + b}{2} \right) = f'\left( \frac{a + b}{2} \right)\frac{a - b}{2} + \frac{1}{2}f^{''}(\xi_{1})\left( \frac{a - b}{2} \right)^{2}$
- $$
\begin{matrix}
f(b) - f\left( \frac{a + b}{2} \right) = f'\left( \frac{a + b}{2} \right)\frac{b - a}{2} + \frac{1}{2}f^{''}(\xi_{2})\left( \frac{b - a}{2} \right)^{2} \\
\left( a < \xi_{1} < \frac{a + b}{2} < \xi_{2} < b \right)
\end{matrix}
$$
- $\left| f(a) + f(b) - f\left( \frac{a + b}{2} \right) \right| \geq \frac{1}{2}\left( \frac{b - a}{2} \right)^{2}\left| f^{''}\left( \xi_{1} \right) + f^{''}\left( \xi_{2} \right) \right| \geq \frac{1}{4}(b - a)^{2}$
- $S_{\bigtriangleup ABC} = \frac{1}{2}d \cdot \overline{AB} \geq \frac{(b - a)^{2}}{16\sqrt{1 + \left( \frac{f(b) - f(a)}{b - a} \right)^{2}}}\sqrt{(b - a)^{2} + (f(b) - f(a))^{2}} = \frac{(b - a)^{3}}{16}$
- $g(x) = g(x_{0}) + \frac{1}{2}g^{''}(\xi)(x - x_{0})^{2},\quad(\xi\text{在}x\text{与}x_{0}\text{之间}).$
- $\left| g\left( x_{0} \right) - g(x) \right| \geq \frac{m}{2}\left( x - x_{0} \right)^{2}.$
- $\left| g\left( x_{0} \right) \right| \geq \frac{m}{2}\left( x_{0} - a \right)^{2},\left| g\left( x_{0} \right) \right| \geq \frac{m}{2}\left( b - x_{0} \right)^{2},$
- $\left| g\left( x_{0} \right) \right| \geq \max\left\{ \frac{m}{2}\left( x_{0} - a \right)^{2},\frac{m}{2}\left( b - x_{0} \right)^{2} \right\} \geq \frac{m}{8}(b - a)^{2}.$
- $d = |\cos\theta||\varphi(x_{0})| \geq \frac{b - a}{\overline{AB}} \cdot \frac{(b - a)^{2}}{8},$
- $S_{\bigtriangleup ABC} = \frac{1}{2}\overline{AB} \cdot d \geq \frac{1}{16}(b - a)^{3}.$
- $F(a) = F(b) = 0,\quad\left| F^{''}(x) \right| = \left| \frac{1}{2}(b - a)f^{''}(x) \right| \geq \frac{b - a}{2},$
- $\left| F\left( x_{0} \right) \right| = \max_{a \leq x \leq b}|F(x)| \geq \frac{b - a}{2} \cdot \frac{(b - a)^{2}}{8} = \frac{(b - a)^{3}}{16},$
- $\frac{dy}{dx} = \frac{dy}{dt}/\frac{dx}{dt} = \frac{4t^{3} + 1}{3t^{2} - 1},\quad\frac{d^{2}y}{dx^{2}} = \frac{6t(2t^{3} - 2t - 1)}{(3t^{2} - 1)}.$

## 二级结论与解题套路
- 证明 方法 1 因为在( , )a b 内 $\left| f^{''}(x) \right| \geq 1$ ，由导数的达布（Darboux）定理（例 18）知，要么$f^{''}(x) \geq 1$ ，要么 $f^{''}(x) \leq - 1$
- 方法2 先证明一个引理. 再利用该引理推导题设的不等式.
- 下面用两种方法来证明本题的结论：
- 评注 由曲线拐点的判别法则易知：函数的拐点一定是其一阶导数的极值点.

## 典型例题一句话思路索引 (书名 | 章节)
- 例37 求最大的数α和最小的数β使得对所有的自然数n，有 $\left( 1 + \frac{1}{n} \right)^{n + \alpha} \leq \mathsf{e} \leq \left( 1 + \frac{1}{n} \right)^{n + \beta}$ — 设 $\left( 1 + \frac{1}{n} \right)^{n + f(n)} = \mathsf{e}$ 得 $f(n) = \frac{1}{\ln\left( 1 + \frac{1}{n} \right)} - n$ ，问题转化为求最大的数α 和最小的数 $\beta$ 使得$\a [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例32 中已 — 明， $g'(x)$ 的分子 $\varphi(x) = (1 + x)\ln^{2}(1 + x) - x^{2} < 0$ ，所以当 $x \in (0,1)$ 时， $g'(x) < 0,g(x)$ 在(0,1)内单调减少，从而f( )n 单调增加. 有 $f(1) \leq f(n) < \ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 38 已知 $y^{2} = 6x$ ，试从其所有与法线重合的弦中找出一条最短弦 — 抛物线的参数方程为 $\left\{ x = 6t^{2} \right.\$ ，其上点 $A(6t^{2},6t)$ 处的法线斜率为 $- \frac{dx}{dy} = - 2t$ 设 $B(6s^{2},6s)$ 是抛物线上的另一点，则线段AB的斜率为 $\frac{6(s - t)}{6(s [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 39 根据经验，一架水平飞行的飞机其降落曲线为一条三次抛物线，如图 2 — （1）设飞机的降落曲线为 $y = ax^{3} + bx^{2} + cx + d$ ，由题设条件知： $y(0) = 0,y(x_{0}) = h$ . 由于飞机的飞行曲线是光滑的，即y x( )连续可导，所以y x( )还应满足 $y'(0) = 0,y'(x_{0}) = 0$ . 将上述四 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 40 设函数f( )x 在\[ , \]a b 上连续，在( , )a b 内二阶可导，且对 $x \in (a,b),\ \left| f^{''}(x) \right| \geq 1$ — 在曲线 $y = f(x),(a \leq x \leq b)$ 上，存在三个点A、B、C，使 $\bigtriangleup ABC$ 的面积 $S_{\bigtriangleup ABC} \geq \frac{(b - a)^{3}}{16}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 18 ）知，要么$f^{''}(x) \geq 1$ ，要么 $f^{''}(x) \leq - 1$ — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例41 如果一个质点在平面内运动，它的坐标可以表示为时间t的函数， $x = t^{3} - t\ ,y = t^{4} + t$ — 明：曲线在 $t = 0$ 处有一个拐点，并且质点运动的速度在 $t = 0$ 有一个极大值. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例42 求曲线 $2y^{3} - 2y^{2} + 2xy - x^{2} = 1$ 在(1,1)处的曲率半径 — 方程两端对x求导， [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 43 设f (x)满足 $2f(x) + f\left( \frac{1}{x} \right) = \frac{1}{x}\ ,\ \rho = \rho(x)$ 是曲线 $y = f(x) + x$ 上任一点 $M(x,y)(x \geq 1)$ 处的曲率半径， $s = s(x)$ 是曲线上介于点A(1,1)与M之间的弧长，求 $\frac{d\rho}{ds}$ — 令 $\cdot t = \frac{1}{x}$ 则 $2f\left( \frac{1}{t} \right) + f(t) = t,$ ，联立已知条件有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例44  — 明赫尔德不等式：设实数 $\alpha,\beta$ 满足 $\frac{1}{\alpha} + \frac{1}{\beta} = 1$ ，且 $a_{i},b_{i}(i = 1,\cdots,n)$ 为非负实数，则当 $\alpha > 1$ 时， $\sum_{i = 1}^{n}a_{i [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]

---
*字符数: 11759 | 切片: puheping_vol1_ch003_p8*
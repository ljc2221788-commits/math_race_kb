# 卡片: puheping_vol1_ch003_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 2 章 一元函数微分学
卷/分册: vol1 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\ln^{2}b - \ln^{2}a = \frac{2\ln\xi}{\xi}(b - a),(a < \xi < b)$
- $\frac{2\ln\xi}{\xi} > \frac{4}{e^{2}} \Rightarrow \ln^{2}b - \ln^{2}a > \frac{2}{e^{2}}(b - a).$
- $\frac{a^{y} - a^{x}}{\cos y - \cos x} = \frac{a^{\xi}\ln a}{- \sin\xi}\left( 0 < x < \xi < y < \frac{\pi}{2} \right)$
- $a^{y} - a^{x} = (\cos x - \cos y)\frac{a^{\xi}\ln a}{\sin\xi}$
- $\left\lbrack 1 + x + \frac{x^{2}}{2} + \frac{x^{3}}{6} + o\left( x^{3} \right) \right\rbrack\left\lbrack 1 + Bx + Cx^{2} \right\rbrack = 1 + Ax + o\left( x^{3} \right)$
- $1 + (B + 1)x + \left( C + B + \frac{1}{2} \right)x^{2} + \left( \frac{B}{2} + C + \frac{1}{6} \right)x^{3} + o\left( x^{3} \right) = 1 + Ax + o\left( x^{3} \right)$
- $B + 1 = A,\quad C + B + \frac{1}{2} = 0,\quad\frac{B}{2} + C + \frac{1}{6} = 0.$
- $$
\begin{aligned}
\lim_{x \rightarrow 0}\frac{f(x) + 3}{x^{2}} & = \lim_{x \rightarrow 0}\frac{3 - \frac{\sin 3x}{x}}{x^{2}} = \lim_{x \rightarrow 0}\frac{3x - \sin 3x}{x^{3}} \\
 & = \lim_{x \rightarrow 0}\frac{3 - 3\cos 3x}{3x^{2}} = \lim_{x \rightarrow 0}\frac{3\sin 3x}{2x} = \frac{9}{2}
\end{aligned}
$$
- $\frac{f(x) + 3}{x^{2}} = \frac{9}{2} + \alpha(x),\text{其中}\lim_{x \rightarrow 0}\alpha(x) = 0$
- $f(x) = - 3 + \frac{9}{2}x^{2} + o(x^{2}),$
- $f(x) = f\left( x_{0} \right) + f'\left( x_{0} \right)\left( x - x_{0} \right) + \frac{1}{2!}f^{''}(\xi)\left( x - x_{0} \right)^{2}(\xi\text{介于}x_{0}\text{与}x\text{之间})$
- $$
\begin{matrix}
f(0) = f(x_{0}) - f'(x_{0})x_{0} + \frac{1}{2!}f^{''}(\xi)x_{0}^{2}\quad(0 < \xi_{1} < x_{0}) \\
f(1) = f(x_{0}) + f'(x_{0})(1 - x_{0}) + \frac{1}{2!}f^{''}(\xi_{2})(1 - x_{0})^{2}\quad(x_{0} < \xi_{2} < 1)
\end{matrix}
$$
- $f'(x_{0}) = \frac{1}{2}f^{''}(\xi_{1})x_{0}^{2} - \frac{1}{2}f^{''}(\xi_{2})(1 - x_{0})^{2}$
- $\left| f'\left( x_{0} \right) \right| \leq \frac{1}{2}\left| f^{''}\left( \xi_{1} \right)x_{0}^{2} \right| + \frac{1}{2}\left| f^{''}\left( \xi_{2} \right)\left( 1 - x_{0} \right)^{2} \right|$
- $\leq \frac{1}{2}x_{0}^{2} + \frac{1}{2}(1 - x_{0})^{2} = \left( x_{0} - \frac{1}{2} \right)^{2} + \frac{1}{4}$
- $f(x) = 0 + 0 \cdot (x - x_{0}) = \frac{f^{''}(\xi)}{2!}(x - x_{0})^{2}$
- $$
\begin{matrix}
1 = \frac{f^{''}(\xi)}{2!}\left( \frac{1}{2} - x_{0} \right)^{2} & \left( \xi\text{介于}x_{0}\text{与}\frac{1}{2}\text{之间} \right) \\
f^{''}(\xi) = \frac{2}{\left( \frac{1}{2} - x_{0} \right)^{2}},
\end{matrix}
$$
- $\left| \frac{\sin x - \sin y}{x - y} - \cos y \right| = |\cos\xi - \cos y| = 2\left| \sin\left( \frac{\xi - y}{2} \right)\sin\left( \frac{\xi + y}{2} \right) \right| \leq |\xi - y|,$
- $\sin x = \sin y + \cos y \cdot (x - y) - \frac{1}{2}\sin\xi \cdot (x - y)^{2},(\xi\text{介于}x\text{与}y\text{之间})$
- $\left| \frac{\sin x - \sin y}{x - y} - \cos y \right| = \left| \frac{\left\lbrack \sin y + \cos y \cdot (x - y) - \frac{1}{2}\sin\xi \cdot (x - y)^{2} \right\rbrack - \sin y}{x - y} - \cos y \right|$

## 二级结论与解题套路
- 分析 不等式左边是函数 $\ln^{2}x$ 在区间\[a, b\]的增量，右边是自变量在对应区间上的增量的常数倍，所以可考虑用拉格朗日定理来证明
- 证明 令 $f(x) = \ln^{2}x,(\mathsf{e} \leq x \leq \mathsf{e}^{2})$ ，在\[a, b\]上由拉格朗日定理，有
- 评注 （1）利用微分中值公式证明不等式的方法是：
- 分析 所证不等式变形为 $\frac{a^{y} - a^{x}}{\cos x - \cos y} > a^{x}\ln a$ ，所以选函数 $f(t) = a^{t}\ ,\ g(t) = \cos t$ 在区间 $\lbrack x,y\rbrack$ 上用柯西中值定理.
- 证明 令 $f(t) = a^{t}\ ,g(t) = \cos t$ ，显然f( )t 与 $g(t)$ 在区间\[ , \]x y $\mathsf{c}\left( 0,\frac{\pi}{2} \right)$ 上满足柯西中值定理的条件，有
- 评注 由于已知等式是一个局部表达式，所以 $e^{x}$ 的泰勒公式用了Peano余项.
- 评注 泰勒公式给出了函数值与其各阶导数值之间的关系，当一个命题与函数二阶以及二阶以上的导数有关时，应考虑用泰勒公式.
- 分析 由不等式的形式很容易使人想到微分中值定理，但由微分中值定理
- 评注 拉格朗日中值公式是0阶泰勒公式，泰勒公式的阶数越高，其多项式逼近 $EF_{1}$ 数的程度就越好，要根据情况选择适当的阶数使问题得以解决
- 由于导数刻画了函数的变化规律，因而成为研究函数的重要工具. 前面已经讨论过利用导数来求函数的极限，利用微分中值定理来证明一些等式与不等式以及判断方程的根等. 本节将利用导数来进一步研究函数的性态，并重点讨论函数的单调性与极值、凸凹性与拐点以及相关应用.
- 例18 证明导数的达布（Darboux）定理：设f x( ) 在\[ , \]a b 上可导且 $f'(a) \neq f'(b)$ ，则对介于$f'(a),f'(b)$ 之间的任何值r，都存在 $\xi \in (a,b)$ 使得 $r = f'(\xi)$
- 分析 作辅助函数 $F(x) = f(x) - rx$ ，只需证明存在 $\xi \in (a,b)$ 使得 $F'(\xi) = 0$ . 若用罗尔定理，难以找到使 $F(x)$ 满足定理条件的区间，由费马定理，只需证明 $F(x)$ 能在 $(a,b)$ 内取得极值即可.
- 证明 方法1 不妨设 $f'(a) < f'(b)$ ，r 介于 $f'(a),f'(b)$ 之间.
- 因此，连续函数 $F(x)$ 的最小值在开区间( , )a b 内取到，设 $\xi \in (a,b)$ 是F( )x 的最小值点，当然也是极小值点，由费马定理可知 $F'(\xi) = 0$ ，即 $f'(\xi) = r$

## 典型例题一句话思路索引 (书名 | 章节)
- 例 10 设 $\mathsf{e} < a < b < \mathsf{e}^{2}$ ， — 明： $\ln^{2}b - \ln^{2}a > \frac{4}{e^{2}}(b - a)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 11 设 $a > \mathfrak{e}$ 且 $0 < x < y < \frac{\pi}{2}$ ， — 明： $a^{y} - a^{x} > (\cos x - \cos y)a^{x}\ln a$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 12 试确定A, ,B C 的值，使 $e^{x}(1 + Bx + Cx^{2}) = 1 + Ax + o(x^{3})$ ，其中 $o(x^{3})$ 是当 $x \rightarrow 0$ 时比 $x^{3}$ 高阶的无穷小 — 出待定系数的值. 由于等式右边无穷小的最高阶项为 $o(x^{3})$ ，所以只需将 $e^{x}$ 展开到相同的阶数. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 13 设 f (x)在 $x = 0$ 的某领域内二阶可导，且 $\lim_{x \rightarrow 0}\left( \frac{\sin 3x}{x^{3}} + \frac{f(x)}{x^{2}} \right) = 0$ ，求 $f(0),f'(0),f^{''}(0)$ 及$\lim_{x \rightarrow 0}\frac{f(x) + 3}{x^{2}}$ — 0 lim= sin 3x ( ) f x lim= x x0x→ 3x 2 x 0x→ 2 x 0x→ 2 x [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 14 若函数f( )x 在\[0,1\]上二阶可微，且 $f(0) = f(1)\ ,\ \left| f^{''}(x) \right| \leq 1$ ， — 明：在\[0,1\]上 $\left| f'(x) \right| \leq \frac{1}{2}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例15 若f( )x 在(0,1)内二阶可导，有最小值 $\min_{x \in (0,1)}f(x) = 0$ ，又 $f\left( \frac{1}{2} \right) = 1$ ，求证： $\forall\xi \in (0,1)$ ，使$f^{''}(\xi) > 8$ — $\forall\xi \in (0,1)$ ，使$f^{''}(\xi) > 8$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例16  — 明不等式： $\left| \frac{\sin x - \sin y}{x - y} - \cos y \right| \leq \frac{1}{2}|x - y|,x,y \in ( - \infty, + \infty)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 17 设 f x( ) 在 $( - \infty, + \infty)$ 内二阶可导，并且 $\left| f(x) \right| < k_{0},\left| f'(x) \right| < k_{1}(k_{0},k_{1}$ 为常数） — （1） $\forall h > 0$ ，有 $\left| f'(x) \right| \leq \frac{k_{0}}{h} + \frac{h}{2}k_{1}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例18  — 明导数的达布（Darboux）定理：设f x( ) 在\[ , \]a b 上可导且 $f'(a) \neq f'(b)$ ，则对介于$f'(a),f'(b)$ 之间的任何值r，都存在 $\xi \in (a,b)$ 使得 $r = f'(\xi)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例19  — 明： $\arctan x - \frac{1}{2}arccos\frac{2x}{1 + x^{2}} \equiv \frac{\pi}{4},(x \geq 1).$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 20 设函数 f( )x 在 $( - \infty, + \infty)$ 上可微，且 $f(0) = 0,|f'(x)| \leq p|f(x)|,0 < p < 1$ — 明： $f(x) \equiv 0$ $x \in ( - \infty, + \infty)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]

---
*字符数: 11791 | 切片: puheping_vol1_ch003_p5*
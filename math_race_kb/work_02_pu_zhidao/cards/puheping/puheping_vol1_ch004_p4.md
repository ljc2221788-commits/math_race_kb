# 卡片: puheping_vol1_ch004_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 3 章 一元函数积分学
卷/分册: vol1 | 片段: _p4
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 & \int_{- 1}^{1}\frac{h}{h^{2} + x^{2}}f(x)dx = f(\xi_{1})\int_{- 1}^{- \sqrt{h}}\frac{h}{h^{2} + x^{2}}dx + f(\xi_{2})\int_{- \sqrt{h}}^{\sqrt{h}}\frac{h}{h^{2} + x^{2}}dx + f(\xi_{3})\int_{\sqrt{h}}^{1}\frac{h}{h^{2} + x^{2}}dx \\
 & \quad\quad = f(\xi_{1})\arctan\frac{x}{h}|_{- 1}^{- \sqrt{h}} + f(\xi_{2})\arctan\frac{x}{h}|_{- \sqrt{h}}^{\sqrt{h}} + f(\xi_{3})\arctan\frac{x}{h}|_{\sqrt{h}}^{1} \\
 & \quad\quad(\text{其中} - 1 \leq \xi_{1} \leq - \sqrt{h} \leq \xi_{2} \leq \sqrt{h} \leq \xi_{3} \leq 1)
\end{aligned}
$$
- $\lim_{h \rightarrow 0^{+}}f(\xi_{1})\arctan\frac{x}{h}|_{- 1}^{- \sqrt{h}} = \lim_{h \rightarrow 0^{+}}f(\xi_{1})\left\lbrack \arctan\frac{1}{h} - \arctan\frac{1}{\sqrt{h}} \right\rbrack = 0,$
- $\lim_{h \rightarrow 0^{+}}f\left( \xi_{3} \right)\arctan\frac{x}{h}|_{\sqrt{h}}^{1} = \lim_{h \rightarrow 0^{+}}f\left( \xi_{3} \right)\left\lbrack \arctan\frac{1}{h} - \arctan\frac{1}{\sqrt{h}} \right\rbrack = 0,$
- $\lim_{h \rightarrow 0^{+}}f(\xi_{2})\arctan\frac{x}{h}|_{- \sqrt{h}}^{\sqrt{h}} = \lim_{h \rightarrow 0^{+}}f(\xi_{2})2\arctan\frac{1}{\sqrt{h}} = \pi f(0).$
- $\lim_{h \rightarrow 0^{+}}\int_{- 1}^{1}\frac{h}{h^{2} + x^{2}}f(x)dx = \pi f(0)$
- $\lim_{h \rightarrow 0^{+}}\int_{- 1}^{1}\frac{h}{h^{2} + x^{2}}f(x)dx = \int_{- 1}^{1}\lim_{h \rightarrow 0^{+}}\frac{h}{h^{2} + x^{2}}f(x)dx = \int_{- 1}^{1}0dx = 0.$
- $$
g(x) = \left\{ \begin{matrix}
\frac{\int_{0}^{x}tf(t)dt}{\int_{0}^{x}f(t)dt}, & x \neq 0 \\
0, & x = 0
\end{matrix}, \right.\
$$
- $g'(x) = \frac{xf(x)\int_{0}^{x}f(t)dt - f(x)\int_{0}^{x}tf(t)dt}{\left\lbrack \int_{0}^{x}f(t)dt \right\rbrack^{2}}$
- $$
\begin{aligned}
 & g'(0) = \lim_{x \rightarrow 0}\frac{g(x) - g(0)}{x - 0} = \lim_{x \rightarrow 0}\frac{\int_{0}^{x}tf(t)dt}{x\int_{0}^{x}f(t)dt} = \lim_{x \rightarrow 0}\frac{xf(x)}{xf(x) + \int_{0}^{x}f(t)dt} \\
 & \quad\quad = \lim_{x \rightarrow 0}\frac{xf(x)}{xf(x) + xf(\xi_{1})} = \frac{1}{2}\quad(0 < \xi_{1} < x) \\
 & \lim_{x \rightarrow 0}g'(x) = \lim_{x \rightarrow 0}\frac{xf(x)\int_{0}^{x}f(t)dt - f(x)\int_{0}^{x}tf(t)dt}{\left\lbrack \int_{0}^{x}f(t)dt \right\rbrack^{2}} \\
 & \quad\quad = \lim_{x \rightarrow 0}\frac{x^{2}f(x)f(\xi_{1}) - f(x)f(\xi_{2})\int_{0}^{x}tdt}{x^{2}f^{2}(\xi_{1})}\quad(\xi_{1},\xi_{2}\text{在}0\text{与}x\text{之间}) \\
 & \quad\quad = \lim_{x \rightarrow 0}\frac{x^{2}f(x)f(\xi_{1}) - \frac{1}{2}x^{2}f(x)f(\xi_{2})}{x^{2}f^{2}(\xi_{1})} = \frac{1}{2}.
\end{aligned}
$$
- $\varphi_{k}'(x) = \int_{0}^{x}\frac{\partial}{\partial x}\left( \frac{(x - t)^{k}}{k!}e^{nt} \right)dt = \int_{0}^{x}\frac{(x - t)^{k - 1}}{(k - 1)!}e^{nt}dt = \varphi_{k - 1}(x),$
- $\lbrack\varphi_{k}(x)\rbrack^{(n)} = \lbrack\varphi_{k - 1}(x)\rbrack^{(n - 1)} = \ldots = \lbrack\varphi_{0}(x)\rbrack^{(n - k)} = n^{n - k - 1}e^{nx}.$
- $$
f^{(n)}(x) = \left\lbrack \varphi_{0}(x) + \varphi_{1}(x) + \ldots + \varphi_{n - 1}(x) \right\rbrack^{(n)} = \left( n^{n - 1} + n^{n - 2} + \ldots + n + 1 \right)e^{nx} = \left\{ \begin{matrix}
\frac{n^{n} - 1}{n - 1}e^{nx}, & \text{当}n \neq 1 \\
e^{x}, & \text{当}n = 1
\end{matrix}. \right.\
$$
- $$
\begin{aligned}
\int_{- \pi}^{\pi}f(x)\sin xdx & = \int_{- \pi}^{\pi}\frac{x\sin x}{1 + \cos^{2}x}dx + \int_{- \pi}^{\pi}l \cdot \sin xdx = 2\int_{0}^{\pi}\frac{x\sin x}{1 + \cos^{2}x}dx + 0 \\
 & = 2 \cdot \frac{\pi}{2}\int_{0}^{\pi}\frac{\sin x}{1 + \cos^{2}x}dx = - \pi\arctan(\cos x)|_{0}^{\pi} = \frac{\pi^{2}}{2} \\
f(x) & = \frac{x}{1 + \cos^{2}x} + \frac{\pi^{2}}{2}
\end{aligned}
$$
- $$
\begin{aligned}
 & \int_{0}^{\frac{\pi}{2}}\frac{e^{\sin x}}{e^{\sin x} + e^{\cos x}}dx = \frac{\pi}{4};\int_{0}^{\frac{\pi}{2}}\frac{dx}{1 + (\tan x)^{\alpha}} = \int_{0}^{\frac{\pi}{2}}\frac{(\cos x)^{\alpha}}{(\cos x)^{\alpha} + (\sin x)^{\alpha}}dx = \frac{\pi}{4}; \\
 & \quad\quad\int_{0}^{+ \infty}\frac{dx}{(1 + x^{2})(1 + x^{\alpha})}\overset{\text{令}x = \tan t}{=}\int_{0}^{\frac{\pi}{2}}\frac{dt}{1 + (\tan t)^{\alpha}} = \frac{\pi}{4}.\text{等}
\end{aligned}
$$
- $$
\begin{aligned}
\int_{a}^{b}\frac{f(x)dx}{f(x) + f(a + b - x)} & \overset{a + b - x = t}{=}\int_{a}^{b}\frac{f(a + b - t)}{f(t) + f(a + b - t)}dt, \\
I = \frac{1}{2}\int_{a}^{b}dx = \frac{b - a}{2}.
\end{aligned}
$$
- $$
\begin{aligned}
\text{原式} & = \int_{0}^{\frac{\pi}{4}}\frac{1 - \sin 2\left( \frac{\pi}{4} - x \right)}{1 + \sin 2\left( \frac{\pi}{4} - x \right)}dx = \int_{0}^{\frac{\pi}{4}}\frac{1 - \cos 2x}{1 + \cos 2x}dx = \int_{0}^{\frac{\pi}{4}}\frac{\sin^{2}x}{\cos^{2}x}dx \\
 & = \int_{0}^{\frac{\pi}{4}}(\sec^{2}x - 1)dx = (\tan x - x)|_{0}^{\frac{\pi}{4}} = 1 - \frac{\pi}{4}.
\end{aligned}
$$
- $$
\begin{aligned}
\int_{0}^{\frac{\pi}{4}}\frac{1 - \sin 2x}{1 + \sin 2x}dx & = \int_{0}^{\frac{\pi}{4}}\frac{(\sin x - \cos x)^{2}}{(\sin x + \cos x)^{2}}dx = \int_{0}^{\frac{\pi}{4}}(\sin x - \cos x)d\left( \frac{1}{\sin x + \cos x} \right) \\
 & = \left. \ \frac{\sin x - \cos x}{\sin x + \cos x} \right|_{0}^{\frac{\pi}{4}} - \int_{0}^{\frac{\pi}{4}}dx = 1 - \frac{\pi}{4}.
\end{aligned}
$$
- $\int_{0}^{a}f(x)dx = = = \int_{0}^{a}f(a - t)dt$
- $\int_{0}^{a}f(x)dx = \frac{1}{2}\int_{0}^{a}\lbrack f(x) + f(a - x)\rbrack dx.$
- $$
\begin{matrix}
I = \frac{1}{2}\int_{0}^{1}\frac{\arcsin\sqrt{x} + \arcsin\sqrt{1 - x}}{\sqrt{x(1 - x)}}dx \\
 = \frac{\pi}{4}\int_{0}^{1}\frac{1}{\sqrt{x(1 - x)}}dx\left( \because\arcsin t + \arcsin\sqrt{1 - t^{2}} = \frac{\pi}{2} \right) \\
 = \frac{\pi^{2}}{4}.
\end{matrix}
$$

## 二级结论与解题套路
- 评注 要注意，该题的以下做法是错误的：
- 关于极限符号与积分号的可交换性，有以下相关的"含参变量积分"结论：
- 定理 记 $D = \lbrack a,b\rbrack \times \lbrack c,d\rbrack$ ，若 $f \in C(D)$ ，则 $F(y) = \int_{a}^{b}f(x,y)$ d x 在 $\lbrack c,d\rbrack$ 上连续.
- 评注 题中 $\varphi_{k}'(x)$ 的计算用到了例1评注（2）中的公式.
- 一般来说，定积分的计算只要求出被积函数的一个原函数，再用牛顿-莱布尼茨公式即可得出结果.在不定积分部分我们已较详尽的介绍了各种寻找原函数的方法（积分法），但定积分还有它的一些特殊性. 如：积分对区间的可加性；积分与积分变量的选取无关；换元积分要同时改变积分限等. 这些特性进一步丰富了定积分的计算，使我们在处理分段函数的积分，对称区间上奇偶函数的积分，周期函数的积分等就更为方便；同时利用换元积分还可导出许多有意义的积分恒等式. 学习中，我
- 评注 在确定区间或区域上的积分（如定积分、重积分、线面积分等）都是一个常数，明确这一点有助于问题的解决.
- 评注 （1）赋予f( )x 的具体形式可得到一些相关的积分结果. 如
- 解 方法 1 令 $x = \frac{\pi}{4} - t$ ，则
- 评注 方法1中的代换比较常见（它特别适用于三角函数式的积分），其一般形式为：
- 评注 该题最简单的方法是作凑微分
- 分析 由被积函数分母的形式会想到作变量代换 \$x = t \$ ，将被积函数化为三角函数形式后再根据对应的积分区间作适当的换元，得到计算积分的方法；也可直接利用例14题评注中的公式作计算
- 解 方法 1 令 \$x = t \$ ，则 $dx = \sec^{2}tdt$ ，于是
- 方法 2 令 $x = \frac{1 - t}{1 + t}$ ，则
- 方法3 利用例14评注中的公式，有

## 典型例题一句话思路索引 (书名 | 章节)
- 例 9 设 $f(x)$ 是正值连续函数，且 — 当x ≠ 0时， [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 10 设 $f(x) = \int_{0}^{x}\left( 1 + \frac{(x - t)}{1!} + \frac{(x - t)^{2}}{2!} + \cdots + \frac{(x - t)^{n - 1}}{(n - 1)!} \right)e^{nt}dt$ ，求 $f^{(n)}(x)$ — 设 $\varphi_{k}(x) = \int_{0}^{x}\frac{(x - t)^{k}}{k!}e^{nt}dt$ ，当 $k > 0$ 时， [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例1 评注（2）中的公式 — 记 $\int_{- \pi}^{\pi}f(x)\sin xdx = l$ ，将 $f(x) = \frac{x}{1 + \cos^{2}x} + l$ 两边乘以sin x后，在 $\lbrack - \pi,\pi\rbrack$ 上积分，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 11 设 $f(x) \in C\lbrack - \pi,\pi\rbrack$ ，且 $f(x) = \frac{x}{1 + \cos^{2}x} + \int_{- \pi}^{\pi}f(x)\sin xdx$ ，求 $f(x)$ — 记 $\int_{- \pi}^{\pi}f(x)\sin xdx = l$ ，将 $f(x) = \frac{x}{1 + \cos^{2}x} + l$ 两边乘以sin x后，在 $\lbrack - \pi,\pi\rbrack$ 上积分，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例12 已知f( )x 是微分方程 $xf'(x) - f(x) = \sqrt{2x - x^{2}}$ 满足初始条件f(1) 0= 的特 — . 求 $\int_{0}^{1}f(x)dx$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 13 设 f ( ) x 在 $\left\lceil 0,\frac{\pi}{2} \right\rceil$ 上连续，求 $\int_{0}^{\frac{\pi}{2}}\frac{f(\sin x)}{f(\cos x) + f(\sin x)}dx$ — 因为 $\int_{0}^{\frac{\pi}{2}}\frac{f(\sin x)}{f(\cos x) + f(\sin x)}dx\frac{\sin^{\frac{\pi}{2} - u}}{2} - \int_{\frac{\pi}{2}}^{0}\frac{f(\cos u)}{f(\ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例14 计算积分 $\int_{0}^{\frac{\pi}{4}}\frac{1 - \sin 2x}{1 + \sin 2x},$ dx — 方法 1 令 $x = \frac{\pi}{4} - t$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例15 计算积分 $\int_{0}^{1}\frac{\arcsin\sqrt{x}}{\sqrt{x(1 - x)}}$ dx — $$\begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 16 计算 $\int_{0}^{1}\frac{\ln(1 + x)}{1 + x^{2}}dx$ — 方法 1 令 \$x = t \$ ，则 $dx = \sec^{2}tdt$ ，于是 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例14 题评注中的公式作计算 — 方法 1 令 \$x = t \$ ，则 $dx = \sec^{2}tdt$ ，于是 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例14 评注中的公式，有 — 令 $2x = t$ ，则 $\int_{0}^{\frac{\pi}{4}}\ln\sin 2xdx = \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\ln\sin tdt$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 17 计算 $\int_{0}^{\frac{\pi}{4}}\ln\sin 2xdx$ — 令 $2x = t$ ，则 $\int_{0}^{\frac{\pi}{4}}\ln\sin 2xdx = \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\ln\sin tdt$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例14 评注中的公式作计算，读者可自行验证 — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例18 计算积分 $\int_{- \pi}^{\pi}x\sin^{5}x\arctan e^{x}dx$ — 记 $f(x) = x\sin^{5}x\arctan e^{x}$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]

---
*字符数: 11643 | 切片: puheping_vol1_ch004_p4*
# 卡片: puheping_vol1_ch004_p9
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 3 章 一元函数积分学
卷/分册: vol1 | 片段: _p9
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId77.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
\text{原式} & = \int_{0}^{+ \infty}\frac{xe^{x}}{(1 + e^{x})^{2}}dx = \int_{1}^{+ \infty}\frac{t\ln t}{(1 + t)^{2}} \cdot \frac{dt}{t} = \lim_{b \rightarrow + \infty}\int_{1}^{b}\frac{\ln t}{(1 + t)^{2}}dt \\
 & = - \lim_{b \rightarrow + \infty}\int_{1}^{b}\ln td\left( \frac{1}{1 + t} \right) = - \lim_{b \rightarrow + \infty}\left\lbrack \frac{\ln t}{1 + t}|_{1}^{b} - \int_{1}^{b}\frac{dt}{t(1 + t)} \right\rbrack \\
 & = \lim_{b \rightarrow + \infty}\int_{1}^{b}\left( \frac{1}{t} - \frac{1}{t + 1} \right)dt = \lim_{b \rightarrow + \infty}\left\lbrack \ln\frac{b}{1 + b} - \ln\frac{1}{2} \right\rbrack = \ln 2.
\end{aligned}
$$
- $$
\begin{matrix}
\int_{0}^{2}\frac{\varphi'(x)}{4 + \varphi^{2}(x)}dx = \int_{0}^{1}\frac{1}{2^{2} + \varphi^{2}(x)}d\varphi(x) + \int_{1}^{2}\frac{1}{2^{2} + \varphi^{2}(x)}d\varphi(x) \\
 = \frac{1}{2}\arctan\left. \ \frac{\varphi(x)}{2} \right|_{0}^{1} + \frac{1}{2}\arctan\left. \ \frac{\varphi(x)}{2} \right|_{1}^{2} \\
 = \frac{1}{2}\left( - \frac{\pi}{2} + \arctan\frac{1}{2} \right) + \frac{1}{2}\left( \arctan\frac{3}{2} - \frac{\pi}{2} \right) \\
 = \frac{1}{2}(\arctan 8 - \pi).
\end{matrix}
$$
- $\int_{0}^{2}\frac{\varphi'(x)}{2^{2} + \varphi^{2}(x)}dx = \frac{1}{2}\arctan\left. \ \frac{\varphi(x)}{2} \right|_{0}^{2} = \frac{1}{2}\left( \arctan\frac{3}{2} + \arctan\frac{1}{2} \right) = \frac{1}{2}\arctan 8$
- $$
\begin{matrix}
A = \sum_{n = 0}^{\infty}{\int_{n\pi}^{(n + 1)\pi}e^{- x}}|\sin x|dx = \sum_{n = 0}^{\infty}\left\lbrack \int_{2n\pi}^{(2n + 1)\pi}e^{- x}\sin xdx - \int_{(2n + 1)\pi}^{(2n + 2)\pi}e^{- x}\sin xdx \right\rbrack \\
 = \sum_{n = 0}^{\infty}\left\lbrack - \frac{\sin x + \cos x}{2}e^{- x}|_{2n\pi}^{(2n + 1)\pi} + \frac{\sin x + \cos x}{2}e^{- x}|_{(2n + 1)\pi}^{(2n + 2)\pi} \right\rbrack \\
 = \frac{1}{2}\sum_{n = 0}^{\infty}\lbrack e^{- 2n\pi} + 2e^{- (2n + 1)\pi} + e^{- (2n + 2)\pi}\rbrack = \frac{1}{2} \cdot \frac{1 + e^{- \pi}}{1 - e^{- \pi}}.
\end{matrix}
$$
- $$
\begin{matrix}
I = - \int_{0}^{+ \infty}\frac{d\left( \frac{1}{x} \right)}{x\left( e^{\frac{\pi}{x}} - 1 \right)} = \int_{0}^{+ \infty}\frac{udu}{e^{\pi u} - 1} = \int_{0}^{+ \infty}\frac{ue^{- \pi u}}{1 - e^{- \pi u}}du = \int_{0}^{+ \infty}u\sum_{n = 0}^{+ \infty}e^{- (n + 1)\pi u}du \\
 = \sum_{n = 0}^{+ \infty}{\int_{0}^{+ \infty}u}e^{- (n + 1)\pi u}du = \sum_{n = 0}^{+ \infty}\frac{- 1}{(n + 1)\pi}\int_{0}^{+ \infty}u{de}^{- (n + 1)\pi u} \\
 = \sum_{n = 0}^{+ \infty}\frac{- 1}{(n + 1)^{2}\pi^{2}}e^{- (n + 1)\pi u}|_{0}^{+ \infty} = \frac{1}{\pi^{2}}\sum_{n = 0}^{+ \infty}\frac{1}{(n + 1)^{2}} = \frac{1}{6}.
\end{matrix}
$$
- $|x| = \frac{\pi}{2} - \frac{4}{\pi}\sum_{n = 1}^{\infty}\frac{1}{(2n - 1)^{2}}\cos(2n - 1)x$
- $\int_{0}^{\frac{\pi}{2}}\frac{dx}{\sin^{p}x\cos^{q}x} = \int_{0}^{\frac{\pi}{4}}\frac{dx}{\sin^{p}x\cos^{q}x} + \int_{\frac{\pi}{4}}^{\frac{\pi}{2}}\frac{dx}{\sin^{p}x\cos^{q}x}$
- $\int_{c}^{+ \infty}f(x)dx \leq \int_{c}^{+ \infty}f(c)dx = - \infty$
- $\left| \int_{x/2}^{x}f(t)dt \right| < \frac{\varepsilon}{2}.$
- $\left| \int_{x/2}^{x}f(t)dt \right| = \int_{x/2}^{x}f(t)dt \geq f(x)\left( x - \frac{x}{2} \right) = \frac{x}{2}f(x)$
- $$
\begin{aligned}
\int_{a}^{b}F(t)dt & = \int_{a}^{b}f(x)dx\int_{a}^{b}e^{- |t - x|}dt = \int_{a}^{b}f(x)(2 - e^{a - x} - e^{x - b})dx \\
 & = 2\int_{a}^{b}f(x)dx - \int_{a}^{b}f(x)e^{a - x}dx - \int_{a}^{b}f(x)e^{x - b}dx \\
 & \int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + \frac{1}{2}\int_{a}^{b}f(x)e^{- |a - x|}dx + \frac{1}{2}\int_{a}^{b}f(x)e^{- |b - x|}dx \leq \frac{b - a}{2} + 1.
\end{aligned}
$$
- $- e^{- x} \leq \left\lbrack e^{- x}f(x) \right\rbrack' \leq e^{- x}$
- $- \int_{t}^{+ \infty}e^{- x}dx \leq \int_{t}^{+ \infty}\left\lbrack e^{- x}f(x) \right\rbrack'dx \leq \int_{t}^{+ \infty}e^{- x}dx.$
- $$
\left\{ \begin{matrix}
xy = e,x \geq 1,y \geq 1 \\
y = ex,0 < x < 1,y \geq 1 \\
y = \frac{x}{e},x \geq 1,0 < y < 1 \\
xy = \frac{x}{e},0 < x < 1,0 < y < 1
\end{matrix} \right.\
$$
- $A = \int_{\frac{1}{e}}^{1}\left( ex - \frac{1}{ex} \right)dx + \int_{1}^{e}\left( \frac{e}{x} - \frac{x}{e} \right)dx = e - \frac{1}{e}.$
- $A = \frac{1}{2}\int_{\arctan\frac{1}{e}}^{\arctan e}\left( \frac{2e}{\sin 2\theta} - \frac{2}{e\sin 2\theta} \right)d\theta = \left( e - \frac{1}{e} \right) \cdot \frac{1}{2}\ln\tan\theta|_{\arctan\frac{1}{e}}^{\arctan e} = e - \frac{1}{e}.$

## 二级结论与解题套路
- 评注 为书写方便，在反常积分的计算中常常保留原积分限而略去极限符号.
- 评注 若不注意 $\varphi(x)$ 1在x= 的邻域内无界，将得出如下错误的结果：
- 评注 上面最后一个等式用到了结论： $\sum_{n = 1}^{+ \infty}\frac{1}{n^{2}} = \frac{\pi^{2}}{6}$ . 它可由 $f(x) = |x|$ 在 $\lbrack - \pi,\pi\rbrack$ 的傅里叶级数
- 评注 （1）当积分不易计算时，需用其他方法确定敛散性. 这需要首先确定反常积分的类型，对无界函数的积分，要找出被积函数的所有奇点，在积分区间中插入奇点将积分拆项（使每项积分只有一个奇点），再逐项讨论其敛散性.
- （2）比较判别法是确定反常积分敛散性的常用方法，常用的比较标准是无界函数与无穷区间的p---积分：
- 评注 积分 $\int_{a}^{+ \infty}f(x)$ dx收敛的柯西准则：
- 这里主要讨论定积分在几何与物理上的应用.用定积分解决问题的基本方法是微元法，要根据问题的背景正确建立微元，再将微元在对应的区间上作累加（定积分）.计算中要合理建立坐标系并充分利用对称性、奇偶性、周期性等使计算简化
- 解 方法1 曲线方程去掉绝对值后为
- 方法2 利用极坐标计算.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 55 设 $f(x^{2} - 1) = \ln\frac{x^{2}}{x^{2} - 2}$ , 且 $f\lbrack\varphi(x)\rbrack = \ln x$ ，求 $\int_{0}^{2}\frac{\varphi'(x)}{4 + \varphi^{2}(x)}dx$ — 因为 $f(x^{2} - 1) = \ln\frac{x^{2} - 1 + 1}{x^{2} - 1 - 1}$ ，所以 $f(x) = \ln\frac{x + 1}{x - 1}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例56 求曲线 $y = \mathbf{e}^{- x}\sin x$ 与其渐近线在 $x \geq 0$ 部分所围图形的面积 — 因为 $\lim_{x \rightarrow + \infty}e^{- x}\sin x = 0$ ，所以 $y = 0$ 为其渐近线. 所求面积为 $\mathcal{A} = \int_{0}^{+ \infty}|e^{- x}\sin x|dx$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例57 计算积分 $\int_{0}^{+ \infty}\frac{dx}{x^{3}(e^{\frac{\pi}{x}} - 1)}$ — $$\begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例58 讨论积分 $\int_{0}^{\frac{\pi}{2}}\frac{dx}{\sin^{p}x\cos^{q}x}(p > 0,q > 0)$ 的敛散性 — $x = 0,x = \frac{\pi}{2}$ 都是被积函数的奇点，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例59 讨论积分 $\int_{0}^{+ \infty}\frac{\ln(1 + x)}{x^{n}}$ dx（n为正数）的敛散性 — 因为 $\lim_{x \rightarrow 0^{+}}\frac{\ln(1 + x)}{x^{n}} = \lim_{x \rightarrow 0^{+}}\frac{1}{x^{n - 1}} = \left\{ \begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例60  — 明：若 $\int_{a}^{+ \infty}f(x)$ dx收敛，f( )x 为单调函数，则 $f(x) = o(1/x)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 61 设 $f(x) > 0$ ，在 $( - \infty, + \infty)$ 内连续，且对任意 t 有 $\int_{- \infty}^{+ \infty}e^{- |t - x|}\ f(x)dx \leq 1$ ，试证：对任意 $a$ 和 $b(a < b)$ ，有 $\int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + 1$ — 对任意 $a$ 和 $b(a < b)$ ，有 $\int_{a}^{b}f(x)dx \leq \frac{b - a}{2} + 1$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 62 设函数 f ( ) x 在 $( - \infty, + \infty)$ 上是导数连续的有界函数， $\left| f(x) - f'(x) \right| \leq 1$ ，求证： $\left| f(x) \right| \leq 1$ — $\left| f(x) \right| \leq 1$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例63 求曲线 $\left| \ln x \right| + \left| \ln y \right| = 1$ 所围成平面图形的面积 — 方法1 曲线方程去掉绝对值后为 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]

---
*字符数: 11648 | 切片: puheping_vol1_ch004_p9*
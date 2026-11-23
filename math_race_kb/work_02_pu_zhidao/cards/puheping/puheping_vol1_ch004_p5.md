# 卡片: puheping_vol1_ch004_p5
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 3 章 一元函数积分学
卷/分册: vol1 | 片段: _p5
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 & I = \int_{0}^{\pi}\lbrack f(x) + f( - x)\rbrack dx = \int_{0}^{\pi}(\arctan e^{x} + \arctan e^{- x})x\sin^{5}xdx \\
 & \quad = \int_{0}^{\pi}\frac{\pi}{2}x\sin^{5}xdx = \left( \frac{\pi}{2} \right)^{2}\int_{0}^{\pi}\sin^{5}xdx\left( \text{因为}\arctan e^{x} + \arctan e^{- x} = \frac{\pi}{2} \right) \\
 & \quad = 2\left( \frac{\pi}{2} \right)^{2}\int_{0}^{\frac{\pi}{2}}\sin^{5}xdx = 2\left( \frac{\pi}{2} \right)^{2}\frac{2 \cdot 4}{1 \cdot 3 \cdot 5} = \frac{4\pi^{2}}{15}
\end{aligned}
$$
- $1^{0}\int_{0}^{\pi}xf(\sin x)dx = \frac{\pi}{2}\int_{0}^{\pi}f(\sin x)dx;$
- $$
\int_{0}^{\frac{\pi}{2}}\sin^{n}xdx = \int_{0}^{\frac{\pi}{2}}\cos^{n}xdx = \left\{ \begin{matrix}
\frac{(n - 1)!!}{n!!} \cdot \frac{\pi}{2}, & n\text{为偶数} \\
\frac{(n - 1)!!}{n!!}, & n\text{为奇数}
\end{matrix}. \right.\
$$
- $$
\begin{aligned}
 & \int_{\pi}^{4\pi}\left( x - \frac{5}{2}\pi \right)\sin^{3}x\cos^{4}xdx = \int_{- \frac{3}{2}\pi}^{\frac{3}{2}\pi}t\cos^{3}t\sin^{4}tdt = 0(\text{被积函数为奇函数}) \\
 & \quad\quad I = \frac{5}{2}\pi\int_{\pi}^{4\pi}\sin^{3}x\cos^{4}xdx = \frac{5}{2}\pi\int_{\pi}^{4\pi}(\cos^{2}x - 1)\cos^{4}xd\cos x \\
 & \quad\quad = \frac{5}{2}\pi\lbrack\frac{1}{7}\cos^{7}x - \frac{1}{5}\cos^{5}x\rbrack_{\pi}^{4\pi} = - \frac{2}{7}\pi
\end{aligned}
$$
- $$
\begin{matrix}
\int_{0}^{1}(x - 1)^{2}f(x)dx = \frac{1}{3}(x - 1)^{3}f(x)|_{0}^{1} - \frac{1}{3}\int_{0}^{1}(x - 1)^{3}f'(x)dx \\
 = - \frac{1}{3}\int_{0}^{1}(x - 1)^{3}e^{- x^{2} + 2x}dx = - \frac{1}{6}\int_{0}^{1}(x - 1)^{2}e^{- (x - 1)^{2} + 1}d(x - 1)^{2} \\
\overset{t = (x - 1)^{2}}{=} - \frac{e}{6}\int_{1}^{0}te^{- t}dt = \frac{1}{6}(e - 2).
\end{matrix}
$$
- $$
\begin{matrix}
S_{n} = \int_{0}^{2}f(t)e^{- t - 2n}dt = e^{- 2n}\int_{0}^{2}f(t)e^{- t}dt = e^{- 2n}\left( \int_{0}^{1}xe^{- x}dx + \int_{1}^{2}(2 - x)e^{- x}dx \right) \\
 = e^{- 2n}\left( - \lbrack xe^{- x}\rbrack_{0}^{1} + \int_{0}^{1}e^{- x}dx - \lbrack(2 - x)e^{- x}\rbrack_{0}^{1} - \int_{1}^{2}e^{- x}dx \right) = e^{- 2n}(1 - e^{- 1})^{2}.
\end{matrix}
$$
- $$
\begin{aligned}
\int_{\pi}^{3\pi}f(x)dx & = \int_{\pi}^{3\pi}\lbrack f(x - \pi) + \sin x\rbrack dx = \int_{\pi}^{3\pi}f(x - \pi)dx\overset{x - \pi = t}{=}\int_{0}^{2\pi}f(t)dt \\
 & = \int_{0}^{\pi}f(t)dx + \int_{\pi}^{2\pi}f(t)dx = \int_{0}^{\pi}tdx + \int_{\pi}^{2\pi}\lbrack f(t - \pi) + \sin t\rbrack dt \\
 & = \frac{\pi^{2}}{2} - 2 + \int_{\pi}^{2\pi}f(t - \pi)dt = \frac{\pi^{2}}{2} - 2 + \int_{0}^{\pi}f(u)du = \pi^{2} - 2.
\end{aligned}
$$
- $$
f(x) = \left\{ \begin{matrix}
x - \pi + \sin x, & \quad x \in \lbrack\pi,2\pi\rbrack \\
x - 2\pi, & \quad x \in \lbrack 2\pi,3\pi\rbrack,
\end{matrix} \right.\
$$
- $\int_{\pi}^{3\pi}f(x)dx = \int_{\pi}^{2\pi}(x - \pi + \sin x)dx + \int_{2\pi}^{3\pi}(x - 2\pi)dx = \pi^{2} - 2.$
- $\int_{\pi}^{3\pi}f(x)dx = \int_{0}^{2\pi}f(x)dx = \int_{0}^{\pi}f(x)dx + \int_{\pi}^{2\pi}f(x)dx = \pi^{2} - 2.$
- $$
\begin{matrix}
\int_{e^{- 2n\pi}}^{1}\left| \left\lbrack \cos\left( \ln\frac{1}{x} \right) \right\rbrack' \right|\ln\frac{1}{x}dx = \int_{2n\pi}^{0}\left| \frac{d\cos u}{du} \cdot \frac{du}{dx} \right|ue^{- u}du = \int_{0}^{2n\pi}\left| e^{u} \cdot \sin u \right|ue^{- u}du = \int_{0}^{2n\pi}|\sin u|udu \\
 = \sum_{k = 1}^{2n}{\int_{(k - 1)\pi}^{k\pi}(} - 1)^{k - 1}u\sin udu = \sum_{k = 1}^{2n}( - 1)^{k - 1}( - u\cos u + \sin u)|_{(k - 1)\pi}^{k\pi} \\
 = \sum_{k = 1}^{2n}( - 1)^{k - 1}\lbrack - k\pi( - 1)^{k} + (k - 1)\pi( - 1)^{k - 1})\rbrack = \sum_{k = 1}^{2n}(2k - 1)\pi = 4n^{2}\pi.
\end{matrix}
$$
- $$
\begin{aligned}
\int_{0}^{2n\pi}|\sin u|udu & = - \int_{2n\pi}^{0}(2n\pi - t)|\sin u|dt = 2n\pi\int_{0}^{2n\pi}|\sin t|dt - \int_{0}^{2n\pi}t|\sin t|dt \\
 & \quad\int_{0}^{2n\pi}|\sin u|udu = n\pi\int_{0}^{2n\pi}|\sin t|dt = 2n^{2}\pi\int_{0}^{\pi}|\sin t|dt = 4n^{2}\pi.
\end{aligned}
$$
- $x^{3} - 1 > 1$
- $x > \sqrt[3]{2}$
- $\int_{0}^{x^{3} - 1}\max\left\{ 1,t^{2} \right\} dt = \int_{0}^{1}\max\left\{ 1,t^{2} \right\} dt + \int_{1}^{x^{3} - 1}\max\left\{ 1,t^{2} \right\} dt = 1 + \int_{0}^{x^{3} - 1}t^{2}dt = \frac{2}{3} + \frac{1}{3}(x^{3} - 1)^{3}.$
- $\int_{0}^{x^{3} - 1}\max\left\{ 1,t^{2} \right\} dt = \int_{0}^{- 1}\max\left\{ 1,t^{2} \right\} dt + \int_{1}^{x^{3} - 1}\max\left\{ 1,t^{2} \right\} dt = - \frac{2}{3} + \frac{1}{3}(x^{3} - 1)^{3}.$
- $$
\int_{0}^{x^{3} - 1}\max\left\{ 1,t^{2} \right\} dt = \left\{ \begin{matrix}
 - \frac{2}{3} + \frac{1}{3}(x^{3} - 1)^{3}, & x < 0 \\
x^{3} - 1, & 0 \leq x \leq \sqrt[3]{2}. \\
\frac{2}{3} + \frac{1}{3}(x^{3} - 1)^{3}, & x > \sqrt[3]{2}
\end{matrix} \right.\
$$
- $$
\begin{aligned}
I_{n} & = \int_{0}^{1}(\ln x)^{n}d\left( \frac{x^{m + 1}}{m + 1} \right) = \frac{x^{m + 1}}{m + 1}(\ln x)^{n}|_{0}^{1} - \int_{0}^{1}\frac{x^{m + 1}}{m + 1} \cdot n(\ln x)^{n - 1} \cdot \frac{1}{x}dx \\
 & = - \frac{n}{m + 1}\int_{0}^{1}x^{m}(\ln x)^{n - 1}dx\quad(\text{注意，不定式}\lim_{x \rightarrow 0}\frac{x^{m + 1}}{m - 1}(\ln x)^{n} = 0)
\end{aligned}
$$
- $$
\begin{matrix}
I_{n} = - \frac{n}{m + 1} \cdot I_{n - 1} = ( - 1)\frac{n}{m + 1} \cdot ( - 1)\frac{n - 1}{m + 1} \cdot I_{n - 2} = \ldots = \frac{( - 1)n}{m + 1} \cdot \frac{( - 1)(n - 1)}{m + 1}\ldots\frac{( - 1)2}{m + 1} \cdot I_{1} \\
I_{1} = \int_{0}^{1}x^{m}\ln xdx = \int_{0}^{1}\ln xd\left( \frac{x^{m + 1}}{m + 1} \right) = \frac{x^{m + 1}}{m + 1}\ln x|_{0}^{1} - \int_{0}^{1}\frac{x^{m + 1}}{m + 1} \cdot \frac{1}{x}dx = \frac{- 1}{(m + 1)^{2}} \\
I_{n} = \frac{( - 1)^{n} \cdot n!}{(m + 1)^{n + 1}}.
\end{matrix}
$$
- $$
\begin{aligned}
 & I_{n} = \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\cos^{n - 1}x\left\lbrack \sin(n - 1)x + \sin(n + 1)x \right\rbrack dx \\
 & = \frac{1}{2}I_{n - 1} + \frac{1}{2}\int_{0}^{\frac{\pi}{2}}\cos^{n - 1}x(\sin nx\cos x + \cos nx\sin x)dx \\
 & = \frac{1}{2}(I_{n - 1} + I_{n}) - \frac{1}{2n}\int_{0}^{\frac{\pi}{2}}\cos nxd(\cos^{n}x) = \frac{1}{2n} + \frac{1}{2}I_{n - 1}\quad(\text{分部积分}) \\
 & = \frac{1}{2n} + \frac{1}{2}\left( \frac{1}{2(n - 1)} + \frac{1}{2}I_{n - 2} \right) = \frac{1}{2n} + \frac{1}{2^{2}(n - 1)} + \frac{1}{2^{3}(n - 2)} + \ldots + \frac{1}{2^{n - 1} \cdot 2} + \frac{1}{2^{n - 1}}I_{1} \\
 & = \frac{1}{2n} + \frac{1}{2^{2}(n - 1)} + \frac{1}{2^{3}(n - 2)} + \ldots + \frac{1}{2^{n - 1} \cdot 2} + \frac{1}{2^{n}}\left( I_{1} = \int_{0}^{\frac{\pi}{2}}\cos x\sin xdx = \frac{1}{2} \right).
\end{aligned}
$$

## 二级结论与解题套路
- 评注 （1）对称区间上的积分首先要考察被积函数（或其部分项）的奇偶性，对不具奇偶性的可考虑应用公式 $\int_{- a}^{a}f(x)dx = \int_{0}^{a}\lbrack f(x) + f( - x)\rbrack dx$ 来化简.
- 评注 （1）用该例方法可得一般结论：
- 评注 解决这类积分的另一种方法是：将f( )x 代入积分式，则所求积分就是一个二重积分. 若直接计算有困难，可先交换积分次序，再作计算.
- 评注 注意区别分段函数的不定积分与定积分的差异.
- 方法2 先求出f (x)在区间\[π,3π\]上的表达式再作积分.
- 方法3 易验证f (x)是以2π为周期的函数，则
- 评注 若 $f(x)\nu\lambda\ T$ 为周期，则 $\int_{a}^{a + T}f(x)dx = \int_{0}^{T}f(x)dx$ . 即"周期函数在任一周期区间上的积分值相等".
- 评注 用换元积分法计算 $\int_{0}^{2n\pi}$ sin $.u|udu$ 会简单些：
- 评注 定积分的计算中常出现分段函数，除了明显的分段形式外，我们常见的分段函数还有：绝对值函数，符号函数，取整函数，最值函数，极限形式的函数等. 计算时要注意在积分区间中插入分段点，分段作积分.
- & = - \frac{n}{m + 1}\int_{0}^{1}x^{m}(\ln x)^{n - 1}dx\quad(\text{注意，不定式}\lim_{x \rightarrow 0}\frac{x^{m + 1}}{m - 1}(\ln x)^{n} = 0)
- 评注 若被积函数中含有自然数为参数，而积分又难以直接积出时，常用分部积分法建立积分的递推公式来求积分值. 关于求积分递推公式的方法可参见本章3.1例14及评注.
- 分析 这里的 $a,b$ 是任意参数，用前面所讲的积分法计算很困难. 这里有两种处理方法：一是将被积函数表示成\[a,b\]区间上的一个定积分，则原积分就是一个二次积分，交换二次积分次序就能算出所求的积分；二是将被积函数看成参数a或b的函数，对参数求导后算出积分，再对求导的参数积分即可.
- 方法 1 因为 $\frac{x^{b} - x^{a}}{\ln x} = \int_{a}^{b}x^{y}dy$
- 方法 2 记 $F(t) = \int_{0}^{1}\frac{x^{t} - x^{a}}{\ln x}dx$ ，则 $F'(b) = \int_{0}^{1}x^{b}dx = \frac{1}{1 + b}$ ，积分得 $F(b) = \ln(1 + b) + C$

## 典型例题一句话思路索引 (书名 | 章节)
- 例19 计算积分 $\int_{\pi}^{4\pi}x{sin}^{3}x{cos}^{4}xdx$ — $I = \int_{\pi}^{4\pi}\left( x - \frac{5}{2}\pi \right)\sin^{3}x\cos^{4}xdx + \frac{5}{2}\pi\int_{\pi}^{4\pi}\sin^{3}x\cos^{4}xdx$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 20 设 $f(x) = \int_{0}^{x}e^{- t^{2} + 2t}dt$ ，求 $\int_{0}^{1}(x - 1)^{2}f(x)dx$ — 设 $u = f(x),d\nu = (x - 1)^{2}dx$ ，则 $f(0) = 0,f'(x) = e^{- x^{2} + 2x}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例21 已知函数 $f(x) = \left\{ \begin{matrix} — 设 $x - 2n = t,$ ，则 $x = t + 2n.$ . 当 $x = 2n$ 时， $t = 0;$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 22 设 f ( ) x 在 $( - \infty, + \infty)$ 满足 $f(x) = f(x - \pi) + \sin x$ ，在\[0, π\] 上 $f(x) = x$ ，计算 $\int_{\pi}^{3\pi}f(x)dx$ — 方法 1 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 23 $\int_{\mathbf{\Phi}_{e^{- 2n\pi}}}^{1}\left\lbrack \left\lbrack \cos\left( \ln\frac{1}{x} \right) \right\rbrack' \right\rbrack\ln\frac{1}{x}dx$ （n为正整数） — 令 $u = \ln\frac{1}{x}$ ，则 $x = e^{- u},dx = - e^{- u}du$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 24 求 $\int_{0}^{x^{3} - 1}\max\{ 1,t^{2}\} dt,x \in ( - \infty, + \infty)$ — 当 $\left| x^{3} - 1 \right| \leq 1$ 时，即 $0 \leq x \leq \sqrt[3]{2}$ $\int_{0}^{x^{3} - 1}\max\{ 1,t^{2}\} dt = \int_{0}^{x^{3} - 1}dt = x^{3} - 1$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例25 计算积分 $\int_{0}^{1}x^{m}(\ln x)^{n}dx$ $(m,n$ 为自然数） — 记 $I_{n} = \int_{0}^{1}x^{m}(\ln x)^{n}dx$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例14 及评注 — $$\begin{aligned} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例26 计算积分 $\int_{0}^{\frac{\pi}{2}}\cos^{n}x\sin nxdx$ （n为自然数） — $$\begin{aligned} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例27 计算积分 $\int_{0}^{1}\frac{x^{b} - x^{a}}{\ln x}dx(0 < a < b)$ — 因为 $0 < a < b$ 时， $\lim_{x \rightarrow 0^{+}}\frac{x^{b} - x^{a}}{\ln x} = 0$ ，所以积分不是反常积分. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例28 计算积分 $\int_{\ 0\ }^{\pi}\ln(1 - 2a\cos x + a^{2})dx(a \neq 1)$ — 记 $I(t) = \int_{0}^{\pi}\ln(1 - 2t\cos x + t^{2})dx$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]

---
*字符数: 11785 | 切片: puheping_vol1_ch004_p5*
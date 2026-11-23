# 卡片: puheping_vol1_ch004_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 3 章 一元函数积分学
卷/分册: vol1 | 片段: _p3
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
\text{解} & \int\lbrack x\rbrack|\sin\pi x|dx = \int_{0}^{x}\lbrack t\rbrack|\sin\pi t|dt + C \\
 & = \int_{0}^{1}\lbrack t\rbrack|\sin\pi t|dt + \int_{1}^{2}\lbrack t\rbrack|\sin\pi t|dt + \int_{2}^{3}\lbrack t\rbrack|\sin\pi t|dt + \ldots + \int_{\lbrack x\rbrack - 1}^{\lbrack x\rbrack}\lbrack t\rbrack|\sin\pi t|dt + \int_{\lbrack x\rbrack}^{x}\lbrack t\rbrack|\sin\pi t|dt + C \\
 & = 0 - \int_{1}^{2}\sin\pi tdt + 2\int_{2}^{3}\sin\pi tdt + \ldots + ( - 1)^{\lbrack x\rbrack - 1}(\lbrack x\rbrack - 1)\int_{\lbrack x\rbrack - 1}^{\lbrack x\rbrack}\sin\pi tdt + ( - 1)^{\lbrack x\rbrack}\lbrack x\rbrack\int_{\lbrack x\rbrack}^{x}\sin\pi tdt + C \\
 & = \frac{1}{\pi} \cdot 2 + \frac{2}{\pi} \cdot 2 + \ldots + \frac{( - 1)^{\lbrack x\rbrack}(\lbrack x\rbrack - 1)}{\pi} \cdot 2( - 1)^{\lbrack x\rbrack} + \frac{( - 1)^{\lbrack x\rbrack + 1}\lbrack x\rbrack}{\pi}(\cos\pi x - ( - 1)^{\lbrack x\rbrack}) + C \\
 & = \frac{\lbrack x\rbrack}{\pi}(\lbrack x\rbrack - ( - 1)^{\lbrack x\rbrack}\cos x\pi) + C
\end{aligned}
$$
- $x = \frac{t^{3}}{t^{2} - 1},y = \frac{t}{t^{2} - 1},dx = \frac{t^{2}(t^{2} - 3)}{(t^{2} - 1)^{2}}dt,$
- $$
\begin{matrix}
\int\frac{dx}{x - 3y} = \int\frac{1}{\frac{t^{3}}{t^{2} - 1} - \frac{3t}{t^{2} - 1}} \cdot \frac{t^{2}(t^{2} - 3)}{(t^{2} - 1)^{2}}dt = \int\frac{t^{2} - 1}{t(t^{2} - 3)} \cdot \frac{t^{2}(t^{2} - 3)}{(t^{2} - 1)^{2}}dt = \int\frac{t}{t^{2} - 1}dt \\
 = \frac{1}{2}\ln|t^{2} - 1| + C = \frac{1}{2}\ln|(x - y)^{2} - 1| + C.
\end{matrix}
$$
- $$
\begin{aligned}
\int_{0}^{x}tf(2x - t)dt & = - \int_{2x}^{x}(2x - u)f(u)dt = 2x\int_{x}^{2x}f(u)du - \int_{x}^{2x}uf(u)du. \\
2x\int_{x}^{2x}f(u)du - \int_{x}^{2x}uf(u)du & = \frac{1}{2}\arctan x^{2}
\end{aligned}
$$
- $2\int_{x}^{2x}f(u)du = \frac{x}{1 + x^{4}} + xf(x)$
- $\int_{1}^{2}f(x)dx = \frac{3}{4}.$
- $\left( \int_{\psi(x)}^{\varphi(x)}f(t)dt \right)' = f\lbrack\varphi(x)\rbrack \cdot \varphi'(x) - f\lbrack\psi(x)\rbrack \cdot \psi'(x)$
- $F'(x) = \int_{\psi(x)}^{\varphi(x)}f_{x}(t,x)dt + f(\varphi(x),x)\varphi'(x) - f(\psi(x),x)\psi'(x).$
- $\frac{d}{dx}\int_{0}^{x}tf(2x - t)dt = 2\int_{0}^{x}tf'(2x - t)dt + xf(x)$
- $$
\begin{aligned}
F( - x) & = - x\int_{0}^{- x}f(u)du - 2\int_{0}^{- x}uf(u)du\overset{\text{令}u = - t}{=}x\int_{0}^{x}f( - t)dt - 2\int_{0}^{x}tf( - t)dt \\
 & = - x\int_{0}^{x}f(t)dt + 2\int_{0}^{x}tf(t)dt = - F(x)
\end{aligned}
$$
- $F'(x) = \int_{0}^{x}f(u)du + xf(x) - 2xf(x) = \int_{0}^{x}f(u)du - xf(x) = xf(\xi) - xf(x) < 0\quad(x > 0,0 < \xi < x)$
- $F(x + T) = \int_{a}^{x + T}\lbrack Tf(t) - k\rbrack dt = \int_{a}^{x}\lbrack Tf(t) - k\rbrack dt + \int_{x}^{x + T}\lbrack Tf(t) - k\rbrack dt$
- $F(x + T) = F(x) + \int_{0}^{T}\lbrack Tf(t) - k\rbrack dt = F(x)$
- $F(x) = \int_{0}^{x}f(t)dt = \int_{0}^{x}\left( f(t) - \frac{k}{T} \right)dt + \frac{k}{T}x$
- $$
\begin{aligned}
F(x) & = - \frac{1}{2}(1 + e^{- 1}) + \int_{- 1}^{x}(x - t)e^{- t^{2}}dt + \int_{x}^{1}(t - x)e^{- t^{2}}dt \\
 & = - \frac{1}{2}(1 + e^{- 1}) + x\int_{- 1}^{x}e^{- t^{2}}dt - \int_{- 1}^{x}te^{- t^{2}}dt + \int_{x}^{1}te^{- t^{2}}dt - x\int_{x}^{1}te^{- t^{2}}dt \\
 & = - \frac{1}{2} - \frac{3}{2}e^{- 1} + e^{- x^{2}} + x\int_{- 1}^{0}e^{- t^{2}}dt + x\int_{1}^{0}e^{- t^{2}}dt + 2x\int_{0}^{x}e^{- t^{2}}dt \\
 & = - \frac{1}{2} - \frac{3}{2}e^{- 1} + e^{- x^{2}} + 2x\int_{0}^{x}e^{- t^{2}}dt
\end{aligned}
$$
- $F(1) = - \left( \frac{1}{2} + \frac{1}{2e} \right) + 2\int_{0}^{t}e^{- t^{2}}dt > - \left( \frac{1}{2} + \frac{1}{2e} \right) + 2\int_{0}^{t}e^{- t}dt = \frac{3}{2} - \frac{5}{2e} > 0$
- $F'(x) = - 2xe^{- x^{2}} + 2xe^{- x^{2}} + 2\int_{0}^{x}e^{- t^{2}}dt = 2\int_{0}^{x}e^{- t^{2}}dt > 0(\text{当}x > 0\text{时}).$
- $$
\begin{aligned}
|\Delta F| & = \left| F(x + \Delta x) - F(x) \right| = \left| \int_{a}^{x + \Delta x}f(t)dt - \int_{a}^{x}f(t)dt \right| \\
 & = \left| \int_{x}^{x + \Delta x}f(t)dt \right| \leq \int_{x}^{x + \Delta x}|f(t)|dt < M\Delta x
\end{aligned}
$$
- $f(x + a) + f(x - a) = 2f(x),$
- $f'(x + a) - f'(x - a) = 0,$

## 二级结论与解题套路
- 评注 该题所用方法的本质仍是换元积分法.
- 变限积分给出了函数与其原函数的关系，是一种很重要的函数形式. 在应用中以抽象函数形式居多，并且常涉及其导数的计算. 由于这类函数是以定积分形式呈现的，所以它又具有定积分的各种性质.
- 基本定理：设函数f( )x 在区间I上有定义， ${\mathit{Φ}}(x) = \int_{x_{0}}^{x}f(t)dt(x_{0} \in I)$ . 若f( )x 在区间I上可积，则 $\phi(x)$ 在区间I上连续；若f( )x 在I上连续，则Φ( )x 在I上可导，且 $\phi'(x) = f(x)$
- 分析 无论是想解出f( )x 或找到计算 $\int_{1}^{2}f(x)$ dx的方法都需对所给方程两端关于变量 x 求导数由于被积函数中含有变量x，需先作积分变量代换将其从被积函数中置换出来
- 评注 （1）变限积分函数的求导公式：
- 本例是按第1种方法来求的，若按第2种方法中的求导公式，则有
- 评注 $\phi(x) = \int_{a}^{x}f(t)dt$ 与f( )t 的奇偶关系如下：
- 根据这两条性质，本例中函数F( )x 的奇偶性也可直接由①式看出.
- 分析 只需验证 $F(x + T) = F(x)$ . 推导中要抓住定积分 $\int_{0}^{T}f(t)dt$ 是常数这一概念，并注意周期函数在任意一个周期区间上的积分都相等
- 评注 设f (x)是以T为周期的连续函数， $F(x) = \int_{0}^{x}f(t)dt$ ，则F( )x 的周期性如下：
- 分析 用介值定理判断函数零点的存在性，用单调性判断零点的个数. 为判断函数值与导数的符号，需将积分化简. 为此，需将被积函数的分段点t x= 插入积分区间作分段积分.
- 又注意到： $F(0) = \frac{1}{2} - \frac{3}{2}e^{- 1} = \frac{e - 3}{2e} < 0,$
- 分析 由于 $\lim_{x + \infty}\frac{|\sin x|}{1}$ 不存在， 故不能用洛必达法则. 注意到\|sinx\|是以π为周期的函数，可将积分作适当的放大与缩小再用夹逼准则求极限.
- 评注 涉及积分变限函数的极限问题，通常有以下三种处理方式：

## 典型例题一句话思路索引 (书名 | 章节)
- 例 22 计算 $\int\lbrack x\rbrack|\sin\pi x|dx(x \geq 0)$ ，其中\[x\]为取整函数 — } & \int\lbrack x\rbrack|\sin\pi x|dx = \int_{0}^{x}\lbrack t\rbrack|\sin\pi t|dt + C \\ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 23 设 $y(x - y)^{2} = x$ ，求 $\int\frac{1}{x - 3y}dx$ — 已知 $y(x - y)^{2} = x$ ，令 $x - y = t$ ，则 $y = x - t$ ，代入前式，得 $(x - t)t^{2} = x$ ，可得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 24 已知 $\int\frac{x^{2}dx}{\sqrt{1 - x^{2}}} = (Ax + B)\sqrt{1 - x^{2}} + K\int\frac{dx}{\sqrt{1 - x^{2}}}$ ，试确定常数 $A,B,K — 由于 $\frac{x^{2}}{\sqrt{1 - x^{2}}}$ 是(-1,1)内的偶函数，它的原函数除常数项外为奇函数，于是由已知等式知 $B = 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例1 设函数f( )x 连续，且 $\int_{0}^{x}tf(2x - t)dt = \frac{1}{2}\arctan x^{2}$ ，已知 $f(1) = 1$ ，求 $\int_{1}^{2}f(x)dx$ — 出f( )x 或找到计算 $\int_{1}^{2}f(x)$ dx的方法都需对所给方程两端关于变量 x 求导数由于被积函数中含有变量x，需先作积分变量代换将其从被积函数中置换出来 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 2 设 f( )x 在 $( - \infty, + \infty)$ 连续，如果f( )x 为单调增加的奇函数，且 $F(x) = \int_{0}^{x}(2t - x)f(x - t)dt$ 试讨论F( )x 的奇偶性与单调性 — 令 $x - t = u$ ，则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例3 设f (x)是以T为周期的连续函数，试证 $F(x) = \int_{a}^{x}\left( Tf(t) - \int_{0}^{T}f(t)dt \right)dt$ 也是以T为周期的函数 — $F(x) = \int_{a}^{x}\left( Tf(t) - \int_{0}^{T}f(t)dt \right)dt$ 也是以T为周期的函数. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 4 设 $F(x) = - \frac{1}{2}(1 + \mathbf{e}^{- 1}) + \int_{- 1}^{1}|x - t|\mathbf{e}^{- t^{2}}dt$ ，判断函数F( )x 在区间(-1, 1)内有几个零点 — $$\begin{aligned} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 5 设f (x)对任意 x 及 a 满足 $\frac{1}{2a}\int_{x - a}^{x + a}f(t)dt = f(x)(a \neq 0)$ ， — 明f (x)是线性函数. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例6 求极限 $\lim_{x \rightarrow 0}\frac{\int_{0}^{x}\left\lbrack \int_{0}^{u^{2}}\arctan(1 + t)dt \right\rbrack du}{\sin x\int_{0}^{1}\tan(xt)^{2}dt}$ — 令 $\nu = xt$ ，则 $\int_{0}^{1}\tan(xt)^{2}dt = \frac{1}{x}\int_{0}^{x}\tan\nu^{2}d\nu$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例7 计算极限 $\lim_{x \rightarrow + \infty}\frac{\int_{0}^{x}\left| \sin t \right|dx}{x}$ — 对任意 $x > 0,\exists n \in \mathbf{N}$ ，使 $n\pi \leq x < (n + 1)\pi$ ，于是 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]
- 例 8 设 $f(x) \in C\lbrack - 1,1\rbrack$ ，求 $\lim_{h0^{+}}\int_{- 1}^{1}\frac{h}{h^{2} + x^{2}}f(x)$ dx — 若直接利用积分中值定理，则无法确定其极限过程中中值的变化规律，极限也就无法确定. 为此可作以下运算 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 3 章 一元函数积分学]

---
*字符数: 11754 | 切片: puheping_vol1_ch004_p3*
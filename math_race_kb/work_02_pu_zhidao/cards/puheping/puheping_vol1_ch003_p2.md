# 卡片: puheping_vol1_ch003_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 2 章 一元函数微分学
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\frac{df\lbrack\varphi(x)\rbrack}{dx} = f'\lbrack\varphi(x)\rbrack \cdot \varphi'(x) = \left\{ \begin{matrix}
f'\left( x^{2}\arctan\frac{1}{x} \right)\left( 2x\arctan\frac{1}{x} - \frac{x^{2}}{1 + x^{2}} \right), & x \neq 0, \\
0, & x = 0.
\end{matrix} \right.\
$$
- $$
\begin{matrix}
\frac{df\lbrack\varphi(x)\rbrack}{dx}|_{x = 0} = \lim_{x \rightarrow 0}\frac{f\lbrack\varphi(x)\rbrack - f\lbrack\varphi(0)\rbrack}{x - 0} \\
 = \lim_{x \rightarrow 0}\frac{f\left( x^{2}\arctan\frac{1}{x} \right) - f(0)}{x^{2}\arctan\frac{1}{x}} \cdot \frac{x^{2}\arctan\frac{1}{x}}{x} = f'(0) \cdot 0 = 0.
\end{matrix}
$$
- $\lim_{n \rightarrow \infty}\left( \frac{n}{(n + 1)^{2}} + \frac{n}{(n + 2)^{2}} + \ldots + \frac{n}{(n + n)^{2}} \right) = \lim_{n \rightarrow \infty}\sum_{i = 1}^{n}\frac{1}{\left( 1 + \frac{i}{n} \right)^{2}}\frac{1}{n} = \int_{0}^{1}\frac{1}{(1 + x^{2})}dx = \frac{- 1}{1 + x} = \frac{1}{2};$
- $\lim_{n \rightarrow \infty}\left( 1 + \frac{x^{2} + n(x + b)}{n^{2}} \right)^{- n} = \exp\left( \lim_{n \rightarrow \infty}\frac{- n\lbrack x^{2} + n(x + b)\rbrack}{n^{2}} \right) = e^{- (x + b)}$
- $$
f(x) = \left\{ \begin{matrix}
\frac{1}{2}(ax + 1),x \leq 0 \\
e^{- (x + b)},\quad x > 0
\end{matrix}, \right.\
$$
- $f_{-}'(0) = \frac{1}{2}a,f_{+}'(0) = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x} = \lim_{x \rightarrow 0}\frac{\frac{1}{2}e^{- x} - \frac{1}{2}}{x} = \frac{1}{2}\lim_{x \rightarrow 0}\frac{e^{- x} - 1}{x} = - \frac{1}{2}$
- $$
f'(x) = \left\{ \begin{matrix}
 - \frac{1}{2},x \leq 0 \\
\frac{1}{2}e^{- x},x > 0
\end{matrix} \right.\
$$
- $f_{-}'(0) = \lim_{x \rightarrow 0^{-}}\frac{1}{2}(ax + 1)' = \frac{1}{2}a,f_{+}'(0) = \lim_{x \rightarrow 0^{+}}\frac{1}{2}(e^{- x})' = - \frac{1}{2}.$
- $f_{-}'\left( x_{0} \right) = \lim_{x \rightarrow x_{0}^{-}}\varphi'(x),f_{+}'\left( x_{0} \right) = \lim_{x \rightarrow x_{0}^{+}}g'(x)$
- $$
\left\{ \begin{matrix}
\dot{x} = 2t + 2 \\
2t - \dot{y} + a\cos y \cdot \dot{y} = 0
\end{matrix} \Rightarrow \left\{ \begin{matrix}
\dot{x} = 2(t + 1) \\
\dot{y} = \frac{2t}{1 - a\cos y}
\end{matrix} \right.\  \right.\
$$
- $\frac{dy}{dx} = \frac{\dot{y}}{\dot{x}} = \frac{t}{(t + 1)(1 - a\cos y)},\left. \ \frac{dy}{dx} \right|_{t = 0} = 0$
- $\frac{d^{2}y}{dx^{2}} = \frac{\left( \frac{dy}{dx} \right)_{t}'}{\dot{x}} = \frac{\frac{(1 - a\cos y) - at(t + 1)\sin y \cdot \dot{y}}{(t + 1)^{2}(1 - a\cos y)^{2}}}{2(t + 1)}.$
- $\left. \ \frac{d^{2}y}{dx^{2}} \right|_{t = 0} = \frac{1}{2(1 - a\cos b)}.$
- $\left. \ \frac{d^{2}y}{dx^{2}} \right|_{t = 0} = \lim_{t \rightarrow 0}\frac{\frac{t}{(t + 1)(1 - a\cos y)} - 0}{t^{2} + 2t - 0} = \lim_{t \rightarrow 0}\frac{1}{(t + 1)(t + 2)(1 - a\cos y)} = \frac{1}{2(1 - a\cos b)}.$
- $$
\begin{matrix}
f'(f(x)) = 2\cos(2f(x)) = 2\cos(2\sin 2x); \\
' = f'(f(x)) \cdot f'(x) = 2\cos(2\sin 2x) \cdot 2\cos 2x \\
 = 4\cos(2\sin 2x) \cdot \cos 2x; \\
^{''} = \lbrack f'(f(x)) \cdot f'(x)\rbrack' = f^{''}(f(x)) \cdot \lbrack f'(x)\rbrack^{2} + f'(f(x))f^{''}(x) \\
 = - 4\sin(2\sin 2x) \cdot (2\cos 2x)^{2} + 2\cos(2\sin 2x) \cdot ( - 4\sin 2x) \\
 = - 16\sin(2\sin 2x) \cdot \cos 2x - 8\cos(2\sin 2x) \cdot \sin 2x.
\end{matrix}
$$
- $\frac{du}{dx} = f'\left\lbrack \varphi(x) + y^{2} \right\rbrack\left( \varphi'(x) + 2y\frac{dy}{dx} \right)$
- $\frac{dy}{dx} + e^{y}\frac{dy}{dx} = 1,\text{则}\frac{dy}{dx} = \frac{1}{1 + e^{y}}$
- $\frac{du}{dx} = f'\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi'(x) + \frac{2y}{1 + e^{y}} \right)$
- $$
\begin{matrix}
\frac{d^{2}u}{dx^{2}} = f^{''}\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi'(x) + \frac{2y}{1 + e^{y}} \right)^{2} + f'\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi^{''}(x) + 2 \cdot \frac{\frac{dy}{dx} \cdot (1 + e^{y}) - ye^{y}\frac{dy}{dx}}{(1 + e^{y})^{2}} \right) \\
 = f^{''}\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi'(x) + \frac{2y}{1 + e^{y}} \right)^{2} + f'\lbrack\varphi(x) + y^{2}\rbrack\left( \varphi^{''}(x) + \frac{2}{(1 + e^{y})^{2}} - \frac{2ye^{y}}{(1 + e^{y})^{3}} \right)
\end{matrix}
$$
- $\frac{df^{- 1}(x)}{dx} = \frac{dy}{dx} = \frac{1}{\frac{dx}{dy}} = \frac{1}{f'(y)} = \frac{1}{f'\lbrack f^{- 1}(x)\rbrack}$

## 二级结论与解题套路
- 评注 （1）函数在 $x = 0$ 处的导数也可由定义来计算
- 评注 题中函数f (x)在x = 0点的左右导数也可以用导数的左右极限来计算. 即
- 注意到 $y|_{t = 0} = b,\dot{y}|_{t = 0} = 0$ ，得
- 评注 反函数的导数公式可由复合函数求导法则得到：
- 评注 （1）函数 $\max\{ f(x),g(x)\}$ 的分段点是方程 $f(x) = g(x)$ 的根；因为函数在分段点连续，所以其左右导数等于导数的左右极限.
- 方法2 利用欧拉公式.
- 评注 （1）若采用逐阶求导的方法计算n阶导数，有时需对前几阶导数作必要的恒等变形，将它们化为同类型的函数，以利于寻找规律写出一般表达式. 必要时可用数学归纳法证明其结论的正确性.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 10 设 $f(x) = \left\{ \begin{matrix} — 当 $x \leq 0$ 时，应用定积分求极限，有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 11 设 $y = f(x)$ 由 $\left\{ \begin{matrix} — 方程组两边对t求导，得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 12 设 $f\left( \frac{x}{2} \right) = \sin x$ ，求 $f'(f(x)),\lbrack f(f(x))\rbrack',\lbrack f(f(x))\rbrack^{''}$ — 令 $t = \frac{x}{2}$ ，则 $f(t) = \sin 2t$ ， f t t′( ) 2cos 2= ， $f^{''}(t) = - 4\sin 2t$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 13 设 $u = f\lbrack\varphi(x) + y^{2}\rbrack$ ，其中 $x,y$ 满足方程 \$y + \^ { y } = x \$ ，且 $f,\varphi$ 均二阶可导，求 $\frac{du}{dx},\frac{d^{2}u}{dx^{2}}$ — $$\frac{du}{dx} = f'\left\lbrack \varphi(x) + y^{2} \right\rbrack\left( \varphi'(x) + 2y\frac{dy}{dx} \right)$$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例14 设 $x = f(y)$ 的反函数 $y = f^{- 1}(x)$ 及 $f'\lbrack f^{- 1}(x)\rbrack,f^{''}\lbrack f^{- 1}(x)\rbrack$ 均存在，且 $f'\lbrack f^{- 1}(x)\rbrack \neq 0$ ，求$\frac{d^{2}f^{- 1}(x)}{dx^{2}}$ — 因为 $f'\lbrack f^{- 1}(x)\rbrack \neq 0$ ，由反函数的导数公式有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 15 设 $f(x) = \max\left\{ \sin^{4}x + \cos^{4}x,\frac{7}{8} \right\}( - \infty < x < + \infty)$ ，求 $f^{''}(x)$ — 因为 $\sin^{4}x + \cos^{4}x = (\sin^{2}x + \cos^{2}x)^{2} - 2\sin^{2}x\cos^{2}x = 1 - \frac{1}{2}\frac{1 - \cos 4x}{2} = \frac{3}{4} + \frac{1}{4}\cos 4 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例3 ） — 方法 1 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 16 设 $y = \mathsf{e}^{ax}\sin bx(a,b$ 为非零常数），求 $y^{(n)}$ — 方法 1 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 17 设 $P(x) = \frac{d^{n}}{dx^{n}}{(1 - x^{m})}^{n}$ ，其中m, n为正整数，求P(1)的值 — 决. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]

---
*字符数: 11648 | 切片: puheping_vol1_ch003_p2*
# 卡片: puheping_vol1_ch003_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第 2 章 一元函数微分学
卷/分册: vol1 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $F(1) = e^{- 1}f(1) = e^{- 1}k\int_{0}^{\frac{1}{k}}xe^{1 - x}f(x)dx = k\int_{0}^{\frac{1}{k}}xe^{- x}f(x)dx.$
- $e^{- \xi}\lbrack\xi f'(\xi) + f(\xi) - \xi f(\xi)\rbrack = 0 \Rightarrow f'(\xi) = \left( 1 - \frac{1}{\xi} \right)f(\xi)$
- $\varphi(t) = f(t) - t^{2} + 1 - \frac{t^{2}(t - 1)}{x^{2}(x - 1)}\lbrack f(x) - x^{2} + 1\rbrack,x \in (0,1)$
- $\varphi'\left( \xi_{1} \right) = \varphi'\left( \xi_{2} \right) = 0.$
- $\varphi^{''}(\eta_{1}) = \varphi^{''}(\eta_{2}) = 0.$
- $\varphi^{'''}(\xi) = 0.$
- $f(x) = - 1 + \frac{f^{''}(0)}{2}x^{2} + \frac{x^{3}}{3!}f^{'''}(\xi),\xi \in (0,x)$
- $0 = - 1 + \frac{f^{''}(0)}{2} + \frac{1}{3!}f^{'''}(\xi) \Rightarrow f^{''}(0) = 2\left( 1 - \frac{1}{3!}f^{'''}(\xi) \right)$
- $f(x) = - 1 + x^{2} + \frac{x^{2}(x - 1)}{3!}f^{'''}(\xi).$
- $f'(\eta)\left( b^{2} - a^{2} \right) = \frac{2\xi}{\xi - a}\int_{a}^{b}f(x)dx$
- $\frac{b^{2} - a^{2}}{\int_{a}^{b}f(x)dx} = \frac{2\xi}{f(\xi)}(a < \xi < b)$
- $f(\xi) = f'(\eta)(\xi - a)(a < \eta < \xi)$
- $f'(\xi)f'(\eta) = \frac{f(x_{0})}{x_{0}} \cdot \frac{1 - f(x_{0})}{1 - x_{0}} = \frac{1 - x_{0}}{x_{0}} \cdot \frac{x_{0}}{1 - x_{0}} = 1.$
- $$
\begin{aligned}
\frac{a}{f'(\xi)} + \frac{b}{f'(\eta)}a + b & \Leftrightarrow \frac{\frac{a}{a + b}}{f'(\xi)} + \frac{\frac{b}{a + b}}{f'(\eta)} = 1\overset{\text{记}f(x_{1}) = \frac{a}{a + b}}{\leftarrow}\frac{f(x_{1})}{f'(\xi)} + \frac{1 - f(x_{1})}{f'(\eta)} = 1 \\
 & \Leftrightarrow \frac{f(x_{1}) - f(0)}{f'(\xi)} + \frac{f(1) - f(x_{1})}{f'(\eta)} = 1 \Leftrightarrow x_{1} + (1 - x_{1}) = 1.
\end{aligned}
$$
- $f(x_{1}) - f(0) = (x_{1} - 0)f'(\xi),\xi \in (0,x_{1})$
- $f(1) - f\left( x_{1} \right) = \left( 1 - x_{1} \right)f'(\eta),\eta \in \left( x_{1},1 \right)$
- $x_{1} = \frac{f(x_{1})}{f'(\xi)} = \frac{\frac{a}{a + b}}{f'(\xi)}$
- $1 - x_{1} = \frac{1 - f(x_{1})}{f'(\eta)} = \frac{\overline{a + b}}{f'(\eta)}$
- $\frac{a}{f'(\xi)} + \frac{b}{f'(\eta)} = a + b.$
- $\frac{a_{1}}{f'\left( \xi_{1} \right)} + \frac{a_{2}}{f'\left( \xi_{2} \right)} + \ldots + \frac{a_{k}}{f'\left( \xi_{k} \right)} = a_{1} + a_{2} + \ldots + a_{k}.$

## 二级结论与解题套路
- 由积分中值定理知 $\mathsf{l}\eta \in \left\lbrack 0,\frac{1}{k} \right\rbrack \subset \lbrack 0,1)$ ，使 $F(1) = \eta e^{- \eta}f(\eta) = F(\eta)$
- 再由罗尔定理知∃ $\xi \in (\eta,1) \subset (0,1)$ ，使 $F'(\xi) = 0$ ，即
- 评注 条件 $f(1) = k\int_{0}^{\frac{1}{k}}xe^{1 - x}f(x)dx$ 的本质是给出f( )x 在区间\[0,1\]上某两点的函数值相等.
- 则有， $\varphi(0) = \varphi(1) = \varphi(x) = 0$ ，由罗尔定理知，存在 $\xi_{1} \in (0,x),\xi_{2} \in (x,1)$ ，使
- 又 $\varphi'(0) = 0$ ，对 $\varphi'(t)$ 用罗尔定理，存在点 $\eta_{1} \in (0,\xi_{1}),\eta_{2} \in (\xi_{1},\xi_{2})$ ，使
- 需要注意的是，以上做法是不正确的. 原因在 \$\\operatorname { \\mathbb { F } } ( \\textcircled { 2 } \\sharp\$ 的 $\xi$ 并非①中的 \$\\xi ( \\textcircled { 1 } \\sharp \\sharp \\sharp \\xi\$ 与 x 的取值有关，②中的 $\xi \in (0,1)$ 与x无关）.
- 分析 易知 $f(a) = 0$ ，而 $f'(\eta)(b^{2} - a^{2}) = \frac{2\xi}{\xi - a}\int_{a}^{b}f(x)dx \Leftrightarrow \frac{b^{2} - a^{2}}{\int_{a}^{b}f(x)dx} = \frac{2\xi}{f'(\eta)(\xi - a)}$ ，只需对 $x^{2}$ 与 $f(x)$ 的原函数在 $\lbrack a,b\rb
- 对 $F(x) = x^{2},G(x) = \int_{a}^{x}f(t)dt$ 在\[a,b\]上用柯西定理得
- 对 f ( ) x 在 $\lbrack a,\xi\rbrack$ 上用拉格朗日定理得
- 评注 该例的等式中涉及两个中值，处理这种问题常用的方法是用两次微分中值定理. 可能是不同的函数各用一次，或者是同一函数在不同的区间各用一次.
- 分析 （1）只需将\[0,1\]分成两个区间，使f( )x 在两个区间各用一次微分中值定理，设分点为$x_{0} \in (0,1)$ ，由 $f(x_{0}) - f(0) = f'(\xi)(x_{0} - 0),f(1) - f(x_{0}) = f'(\eta)(1 - x_{0})(0 < \xi < x_{0} < \eta < 1)$ ，得 $f'(\xi) =$ $\frac{f(x_{0})}{x_{0}}\ ,f'(
- 证明 （1）令 $F(x) = f(x) - 1 + x$ ，则 F(x)在\[0, 1\]上连续，且 $F(0) = - 1 < 0,F(1) = 1 > 0$ ，由介值定理知，存在 $x_{0} \in (0,1)$ 使得 $F(x_{0}) = 0$ ，即 $f(x_{0}) = 1 - x_{0}$
- 在 $\lbrack 0,x_{0}\rbrack$ 和 $\lbrack x_{0},1\rbrack$ 上对 f(x)分别应用拉格朗日中值定理，知存在两个不同的点 $\xi \in (0,x_{0})$ $\eta \in (x_{0},1)$ ，使得 $f'(\xi) = \frac{f(x_{0}) - f(0)}{x_{0} - 0},f'(\eta) = \frac{f(1) - f(x_{0})}{1 - x_{0}}$ 
- 证明（2）因为 $0 < \frac{a}{a + b} < 1$ 而 $f(0) = 0,f(1) = 1$ ，由 $f(x)$ 连续知， $\exists x_{1} \in (0,1)$ ，使得 $f(x_{1}) = \frac{a}{a + b}$ $f(x)$ 在 $\lbrack 0,x_{1}\rbrack,\lbrack x_{1},1\rbrack$ 上分别用拉格朗日中值定理，有

## 典型例题一句话思路索引 (书名 | 章节)
- 例4 已知函数f( )x 在\[0,1\]上三阶可导，且 $f(0) = - 1,f(1) = 0,f'(0) = 0$ ，试证至少存在一点$\xi \in (0,1)$ ，使 $f(x) = - 1 + x^{2} + \frac{x^{2}(x - 1)}{3!}f^{''}(\xi),x \in (0,1)$ — 至少存在一点$\xi \in (0,1)$ ，使 $f(x) = - 1 + x^{2} + \frac{x^{2}(x - 1)}{3!}f^{''}(\xi),x \in (0,1)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 5 设 $f(x) \in C\lbrack a,b\rbrack \cap D(a,b)$ ，且 $\lim_{x \rightarrow a^{+}}\frac{f(2x - a)}{x - a}$ 存在， — 明： $\exists\xi,\eta \in (a,b)$ ，使 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 6 设 $f(x) \in C\lbrack 0,1\rbrack \cap D(0,1),f(0) = 0,f(1) = 1$ — （1）在(0,1)内存在不同的ξ,η 使 $f'(\xi)f'(\eta) = 1$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例7  — 明方程 $2^{x} - x^{2} = 1$ 有且仅有三个实根. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 8 设 \$f ( x ) = a \_ { n } x \^ { n } + + a \_ { 1 } x + a \_ { 0 } \$ 是实系数多项式， $n \geq 2$ ，且某个 $a_{k} = 0(1 \leq k \leq n - 1)$ 及当 $l \neq k$ 时， $a_{l} \neq 0$ — 明：若 $f(x)$ 有n个相异的实根，则 $a_{k - 1}a_{k + 1} < 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]
- 例 9 在 $( - \infty, + \infty)$ 上，函数 $f(x) = \sum_{k = 1}^{n}c_{k}e^{a_{k}x}$ 最多有几个不同的零点？这里 $a_{k}$ 为互不相同的实数，$c_{k}$ 为不同时等于零的实数 — . 可是，如果考察 $g(x) = e^{- a_{n}x}f(x) =$ $\sum_{k = 1}^{n}c_{k}\mathbf{e}^{(a_{k} - a_{n})x}$ ，则 $g(x)$ 与f( )x 有相同的实根. 而 $g'(x) = \sum_{k = 1}^{n - 1}c_{ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第 2 章 一元函数微分学]

---
*字符数: 11743 | 切片: puheping_vol1_ch003_p4*
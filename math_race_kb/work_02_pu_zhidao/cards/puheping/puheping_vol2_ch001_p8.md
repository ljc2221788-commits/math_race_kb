# 卡片: puheping_vol2_ch001_p8
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第6章 多元向量值函数积分学
卷/分册: vol2 | 片段: _p8
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $g(g' - g)f' - g^{2}f = 0$
- $f(x) = C\exp\int\frac{g^{'2}}{g(g' - g)}dx\quad(\text{任意常数}C \neq 0)$
- $fz^{2} - f'z + f' = 0$
- $g(x) = C\exp\int\frac{f' \pm \sqrt{f^{'2} - 4f'f}}{2f}dx\text{(任意常数}C \neq 0)$
- $v = \max_{w}\left( c_{1}e^{- \int_{0}^{t}\lbrack g(x) - 2w(x)\rbrack dx} - \int_{0}^{t}e^{\int_{t}^{s}\lbrack g(x) - 2w(x)\rbrack dx}w^{2}(s)ds \right)$
- $\frac{dw}{dt} + g(t)w = \varphi(t)(\varphi(t) \geq 0),\quad w(0) = 0.$
- $w(t) = e^{- \int_{0}^{t}g(x)dx}\left( \int_{0}^{t}e^{\int_{0}^{s}g(x)dx}\varphi(s)ds \right) \geq 0 \Rightarrow v(t) \geq u(t).$
- $\frac{dv}{dt} + (g - 2w)v \geq - w^{2},v(0) = c_{1}$
- $\frac{du}{dt} + (g - 2w)u = - w^{2},\quad u(0) = c_{1}$
- $$
\begin{matrix}
u(t) = e^{- \int_{0}^{t}\lbrack g(x) - 2w(x)\rbrack dx}\left( c_{1} - \int_{0}^{t}e^{\int_{0}^{s}\lbrack g(x) - 2w(x)\rbrack dx}w^{2}(s)ds \right) \\
 = c_{1}e^{- \int_{0}^{t}(g(x) - 2w(x))dx} - \int_{0}^{t}e^{\int_{t}^{s}(g(x) - 2w(x))dx}w^{2}(s)ds
\end{matrix}
$$
- $v(t) = \max_{w}\left( c_{1}e^{- \int_{0}^{t}\lbrack g(x) - 2w(x)\rbrack dx} - \int_{0}^{t}e^{\int_{t}^{s}\lbrack g(x) - 2w(x)\rbrack dx}w^{2}(s)ds \right)$
- $(1 - x)p' = \frac{1}{5}\sqrt{1 + p^{2}} \Rightarrow \frac{dp}{\sqrt{1 + p^{2}}} = \frac{dx}{5(1 - x)}$
- $y = - \frac{5}{8}(1 - x)^{\frac{4}{5}} + \frac{5}{12}(1 - x)^{\frac{6}{5}} + \frac{5}{24}$
- $p\frac{dp}{dy} + p^{2} = 2e^{- y}$
- $z = e^{- \int 2dy}\left\lbrack \int 4e^{- y}e^{\int 2dy}dy + c_{1} \right\rbrack = 4e^{- y} + c_{1}e^{- 2y}$
- $\pm \frac{1}{2}\sqrt{4e^{y} + c_{1}} = x + c_{2},\text{化简得}e^{y} + c_{3} = (x + c_{2})^{2}\left( \text{其中}c_{3} = \frac{c_{1}}{4} \right),$
- $pq\frac{dq}{dp} - 2q^{2} = 0.$
- $\frac{dq}{q} = 2\frac{dp}{p} \Rightarrow q = {\widetilde{c}}_{1}p^{2} \Rightarrow \frac{dp}{dx} = {\widetilde{c}}_{1}p^{2},$
- $y = \frac{1}{c_{1}}\ln\left| c_{1}x + c_{2} \right| + c_{3}$
- $\left( \frac{y^{''}}{\left( y' \right)^{2}} \right)' = 0 \Rightarrow \frac{y^{''}}{\left( y' \right)^{2}} = c \Rightarrow \left( \frac{1}{y'} \right)' = c_{1} \Rightarrow \frac{1}{y'} = c_{1}x + c_{2} \Rightarrow y' = \frac{1}{c_{1}x + c_{2}},$

## 二级结论与解题套路
- 评注 有关 "齐次微分方程" 的概念与求解，请参看本节例 20 评注.
- （2）借用（1）的结果，需要构造 $u(t)$ 所对应的一阶线性微分方程. 由需证结论可看出该方程应该是 $\frac{du}{dt} + (g - 2w)u = - w^{2}$ .
- 评注 在解出 p 的通解后，应及时利用初值条件 $y'(x_{0}) = y_{0}$ 确定通解中的任意常数，这样可能使后面的计算简化；同时要将关于 p 的通解 $F(p,x) = 0$ 化为显函数 $p = p(x)$ 的形式，以便于下一步求解 y.
- 评注 注意不显含 $x$ 与不显含 $y$ 两类可降阶微分方程求解中，其二阶导数在形式上的差异.
- 分析 此方程不显含 x，也不显含 y，因此可按两种方法分别求解.
- 方法2 $y'y^{'''} - 2(y^{''})^{2} = 0 \Rightarrow \frac{y'y^{'''} - 2(y^{''})^{2}}{(y')^{3}} = 0$ （当 $y' \neq 0$ 时），即
- 评注 方程变形时，可能会丢失某些解. 只要求出的解中含有独立的任意常数的个数与方程的阶数相同，它就是通解. 若题目是求通解，则无须考虑丢失的解. 否则，还是应将丢失的解补上.
- 评注 若微分方程 $F(x,y,y',\cdots,y^{(n)}) = 0$ 中的函数 F 是关于未知函数 y 及其导数的齐次函数，即对 $\forall t,\exists k$ 使 $F(x,ty,ty',\cdots,ty^{(n)}) = t^{k}F(x,y,y',\cdots,y^{(n)})$ ，则称该方程叫齐次微分方程。对齐次微分方程，令 $y = e^{\int zdx}$ ，可达到降阶的效果。

## 典型例题一句话思路索引 (书名 | 章节)
- 例 20 评注 — (1) $v(t) \geq u(t)(t \geq 0).$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 15 设实函数 $g(t)$ 与 $h(t)$ 当 $t \geq 0$ 时连续，且有函数 $v(t)$ 与 $u(t)$ 分别满足下列具有初值的微分不等式与微分方程 $\frac{dv}{dt} + g(t)v \geq h(t),v(0) = c,\quad\frac{du}{dt} + g(t)u = h(t),u(0) = c$ — (1) $v(t) \geq u(t)(t \geq 0).$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 16 求微分方程 $(1 - x)y'' = \frac{1}{5}\sqrt{1 + y'^{2}}$ 满足 $y(0) = 0,y'(0) = 0$ 的特 — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 17 求方程 $y'' + (y')^{2} = 2e^{- y}$ 的通 — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 18 求 — 微分方程 $y'y''' - 2(y'')^{2} = 0$ . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例19 设函数 $y(x)$ 满足方程 — . 为达到去掉积分号的效果，求导前需对方程作适当的变形. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 20 求方程 $x^{2}yy'' = (y - xy')^{2}$ 的通 — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例21 设 $x > - 1$ 时，可微函数 $f(x)$ 满足条件 $f'(x) + f(x) - \frac{1}{x + 1}\int_{0}^{x}f(t)dt = 0$ ，且 $f(0) = 1$ ，试证：当 $x \geq 0$ 时，有 $\mathsf{e}^{- x} \leq f(x) \leq 1$ 成立 — 当 $x \geq 0$ 时，有 $\mathsf{e}^{- x} \leq f(x) \leq 1$ 成立. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 22 求 $y'' + 2ay' + a^{2}y = e^{bx}$ 的通 — ，a \> 0, a, b 为常数. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]

---
*字符数: 11773 | 切片: puheping_vol2_ch001_p8*
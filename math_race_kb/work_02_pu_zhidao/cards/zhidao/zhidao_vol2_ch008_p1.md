# 卡片: zhidao_vol2_ch008_p1
来源书名: 《大学数学竞赛指导》
章节: 非数学类模拟试题 3 参考解答
卷/分册: vol2 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
f(x) & = e^{\frac{x}{1 + x}} = 1 + \frac{x}{1 + x} + \frac{1}{2!}\left( \frac{x}{1 + x} \right)^{2} + \ldots + \frac{1}{5!}\left( \frac{x}{1 + x} \right)^{5} + o(x^{5}) \\
 & = 1 + x(1 - x + x^{2} - x^{3} + x^{4} + o(x^{4})) \\
 & \quad + \frac{x^{2}}{2!}(1 - x + x^{2} - x^{3} + o(x^{3}))^{2} \\
 & \quad + \frac{x^{3}}{3!}(1 - x + x^{2} + o(x^{2}))^{3} + \frac{x^{4}}{4!}(1 - x + o(x))^{4} \\
 & \quad + \frac{x^{5}}{5!}(1 + o(x))^{5} + o(x^{5}),
\end{aligned}
$$
- $a_{5} = 1 + \frac{1}{2!} \cdot ( - 4) + \frac{1}{3!} \cdot 6 + \frac{1}{4!} \cdot ( - 4) + \frac{1}{5!} \cdot 1 = - \frac{19}{120},$
- $a_{5} = 1 + \frac{1}{2!} \cdot ( - 4) + \frac{1}{3!} \cdot 6 + \frac{1}{4!} \cdot ( - 4) + \frac{1}{5!} \cdot 1 = - \frac{19}{120},$
- $D = \{(x,y) \mid x \geq 0,y \geq 0,x + y \leq 1\}.$
- $V = \int_{0}^{1}dy\int_{0}^{\frac{1 - y}{1 + y}}xydx + \int_{0}^{1}dy\int_{\frac{1 - y}{1 + y}}^{1 - y}(1 - x - y)dx$
- $= \left( 4\ln 2 - \frac{11}{4} \right) + \left( \frac{25}{6} - 6\ln 2 \right) = \frac{17}{12} - 2\ln 2.$
- $S(x) = x + \frac{x^{2}}{2} - \frac{x^{3}}{3} - \frac{x^{4}}{4} + \frac{x^{5}}{5} + \frac{x^{6}}{6} - \frac{x^{7}}{7} - \frac{x^{8}}{8} + \ldots,\quad - 1 < x < 1,$
- $$
\begin{aligned}
S'(x) & = 1 + x - x^{2} - x^{3} + x^{4} + x^{5} - x^{6} - x^{7} + \ldots \\
 & = (1 + x)(1 - x^{2} + x^{4} - x^{6} + \ldots) = \frac{1 + x}{1 + x^{2}},\quad - 1 < x < 1.
\end{aligned}
$$
- $S(x) = S(0) + \int_{0}^{x}\frac{1 + t}{1 + t^{2}}dt = \arctan x + \frac{1}{2}\ln(1 + x^{2}),$
- $x = u + v,\quad y = u - v \Rightarrow x^{2} + xy + y^{2} = 3u^{2} + v^{2},$
- $$
\left\{ \begin{matrix}
x = \frac{r}{\sqrt{3}}(\cos\theta - \sqrt{3}\sin\theta), & \\
y = \frac{r}{\sqrt{3}}(\cos\theta + \sqrt{3}\sin\theta), & 0 \leq \theta \leq 2\pi,
\end{matrix} \right.\
$$
- $$
\begin{aligned}
f(r,t) & = \int_{0}^{2\pi}\frac{2\frac{\sqrt{3}}{3}r^{2}d\theta}{\left\lbrack \frac{2r^{2}}{3}(\cos^{2}\theta + 3\sin^{2}\theta) \right\rbrack^{t}} = \sqrt{3}\left( \frac{2r^{2}}{3} \right)^{1 - t}\int_{0}^{2\pi}\frac{d\theta}{(\cos^{2}\theta + 3\sin^{2}\theta)^{t}} \\
 & = 4\sqrt{3}\left( \frac{2r^{2}}{3} \right)^{1 - t}\int_{0}^{\frac{\pi}{2}}\frac{d\tan\theta}{(1 + 3\tan^{2}\theta)^{t}} = 4\sqrt{3}\left( \frac{2r^{2}}{3} \right)^{1 - t}\int_{0}^{\infty}\frac{dx}{(1 + 3x^{2})^{t}},
\end{aligned}
$$
- $$
\lim_{r \rightarrow \infty}f(r,t) = \left\{ \begin{matrix}
0, & t > 1, \\
2\pi, & t = 1, \\
\infty, & t < 1.
\end{matrix} \right.\
$$
- $A = \{(x,y):x + y - 3xy \leq 0,0 \leq x,y \leq 1\},$
- $B = \{(x,y):x + y - 3xy \geq 0,2x + 2y - 3xy \geq 1,0 \leq x,y \leq 1\},$
- $C = \{(x,y):2x + 2y - 3xy \leq 1,0 \leq x,y \leq 1\},$
- $x + y - 3xy \leq 0,$
- $\frac{2}{\sqrt{xy}} \leq \frac{1}{x} + \frac{1}{y} \leq 3,$
- $\max\{ xy,x + y - 2xy,1 - x - y + xy\} = xy \geq \frac{4}{9}.$
- $\max\{ xy,x + y - 2xy,1 - x - y + xy\} = 1 - x - y + xy \geq \frac{4}{9}.$

## 二级结论与解题套路
(待提炼: 本切片未检测到显式二级结论/解题套路)

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11690 | 切片: zhidao_vol2_ch008_p1*
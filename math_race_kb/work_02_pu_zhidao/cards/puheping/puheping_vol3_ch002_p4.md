# 卡片: puheping_vol3_ch002_p4
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 D 全国大学生数学竞赛试题（非数学类）
卷/分册: vol3 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\oint_{C}^{}\frac{2xydx + \varphi(x)dy}{x^{4} + y^{2}} = \oint_{C_{a}}^{}\frac{2xydx - x^{2}dy}{x^{4} + y^{2}} = \oint_{C_{a}}^{}2xydx - x^{2}dy$
- $\lim_{n \rightarrow \infty}\left( \frac{1}{n + 1} + \frac{1}{n + 2} + \ldots + \frac{1}{n + n} \right) = \int_{0}^{1}\frac{1}{1 + x}dx = \ln 2$
- $\frac{dx}{dt} = \frac{2e^{2t}}{1 + e^{2t}},\quad\frac{dy}{dt} = 1 - \frac{e^{t}}{1 + e^{2t}} = \frac{e^{2t} - e^{t} + 1}{1 + e^{2t}},$
- $\frac{dy}{dx} = \frac{e^{2t} - e^{t} + 1}{2e^{2t}},\quad\frac{d}{dt}\left( \frac{dy}{dx} \right) = \frac{e^{t} - 2}{2e^{2t}},$
- $\frac{d^{2}y}{dx^{2}} = \frac{d}{dt}\left( \frac{dy}{dx} \right)/\frac{dx}{dt} = \frac{e^{t} - 2}{2e^{2t}}/\frac{e^{2t} + 1}{2e^{2t}} = (e^{t} - 2)(e^{2t} + 1)$
- $(2t + u)dt + (t + u)du = 0,\text{即有}\frac{du}{dt} = - \frac{2 + \frac{u}{t}}{1 + \frac{u}{t}}.$
- $\frac{v + 1}{v^{2} + 2v + 2}dv = - \frac{dt}{t}$
- $\lim_{h \rightarrow 0}(k_{1}f(h) + k_{2}f(2h) + k_{3}f(3h) - f(0)) = (k_{1} + k_{2} + k_{3} - 1)f(0) = 0$
- $k_{1} + k_{2} + k_{3} - 1 = 0$
- $$
\begin{matrix}
0 = \lim_{h \rightarrow 0}\frac{k_{1}f(h) + k_{2}f(2h) + k_{3}f(3h) - f(0)}{h^{2}} \\
 = \lim_{h \rightarrow 0}\frac{k_{1}f'(h) + 2k_{2}f'(2h) + 3k_{3}f'(3h)}{2h}
\end{matrix}
$$
- $0 = \lim_{h \rightarrow 0}\left( k_{1}f'(h) + 2k_{2}f'(2h) + 3k_{3}f'(3h) \right) = \left( k_{1} + 2k_{2} + 3k_{3} \right)f'(0)$
- $0 = \lim_{h \rightarrow 0}\frac{k_{1}f^{''}(h) + 4k_{2}f^{''}(2h) + 9k_{3}f^{''}(3h)}{2} = \left( k_{1} + 4k_{2} + 9k_{3} \right)f^{''}(0)$
- $$
\left\{ \begin{matrix}
k_{1} + k_{2} + k_{3} = 1 \\
k_{1} + 2k_{2} + 3k_{3} = 0 \\
k_{1} + 4k_{2} + 9k_{3} = 0
\end{matrix} \right.\
$$
- $\Pi:\frac{x}{a^{2}}(\xi - x) + \frac{y}{b^{2}}(\eta - y) + \frac{z}{c^{2}}(\zeta - z) = \frac{x}{a^{2}}\xi + \frac{y}{b^{2}}\eta + \frac{z}{c^{2}}\zeta - 1 = 0$
- $L = \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} + \lambda\left( z^{2} - x^{2} - y^{2} \right) - \mu\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} - 1 \right)$
- $L_{x} = \frac{2x}{a^{4}} - 2\lambda x - \frac{2\mu x}{a^{2}} = 2x\left( \frac{1}{a^{4}} - \lambda - \frac{\mu}{a^{2}} \right) = 0$
- $L_{y} = \frac{2y}{b^{4}} - 2\lambda y - \frac{2\mu y}{b^{2}} = 2y\left( \frac{1}{b^{4}} - \lambda - \frac{\mu}{b^{2}} \right) = 0$
- $L_{z} = \frac{2z}{c^{4}} + 2\lambda z - \frac{2\mu z}{c^{2}} = 2z\left( \frac{1}{c^{4}} + \lambda - \frac{\mu}{c^{2}} \right) = 0$
- $L_{\lambda} = z^{2} - x^{2} - y^{2} = 0,L_{\mu} = 1 - \left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} \right) = 0$
- $\frac{1}{a^{4}} - \lambda - \frac{\mu}{a^{2}} = 0,\frac{1}{b^{4}} - \lambda - \frac{\mu}{b^{2}} = 0,\frac{1}{c^{4}} + \lambda - \frac{\mu}{c^{2}} = 0$

## 二级结论与解题套路
- ## 三、证明 如果结论成立，则
- 六、证明 由微分中值定理，有
- 在其中右端第一项，利用微分中值定理，并注意到条件 $f(0) = 1$ 及 $\left| f'(x) \right| \leq 1$ ，所以，存在 $0 < \varepsilon < x$ ，使

## 典型例题一句话思路索引 (书名 | 章节)
- 例9 ） — 答（2011） [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]

---
*字符数: 11749 | 切片: puheping_vol3_ch002_p4*
# 卡片: puheping_vol3_ch001_p8
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p8
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $F(x) = F(\alpha) + F'(\xi)(x - \alpha) > F(\alpha) + F'(\alpha)(x - \alpha)$
- $K = \frac{\mid y^{''} \mid}{\left\lbrack 1 + (y')^{2} \right\rbrack^{\frac{3}{2}}} = - \frac{y^{''}}{\left\lbrack 1 + (y')^{2} \right\rbrack^{\frac{3}{2}}}(\text{这里利用曲线段}y = y(x)\text{是上凸的})$
- $- \frac{y^{''}}{\left\lbrack 1 + (y')^{2} \right\rbrack^{\frac{3}{2}}} = \frac{1}{\sqrt{1 + (y')^{2}}}\text{, 即}y^{''} = - \lbrack 1 + (y')^{2}\rbrack$
- $\arctan p = - x + C_{1}$
- $y = \ln\left| \cos\left( \frac{\pi}{4} - x \right) \right| + C_{2}$
- $y = \ln\left| \cos\left( \frac{\pi}{4} - x \right) \right| + 1 + \frac{1}{2}\ln 2$
- $L = (Ax + By + Cz + D)^{2} + \lambda F(x,y,z)$
- $$
\left\{ \begin{matrix}
2A(Ax_{0} + By_{0} + Cz_{0} + D) + \lambda F_{x}(x_{0},y_{0},z_{0}) = 0 \\
2B(Ax_{0} + By_{0} + Cz_{0} + D) + \lambda F_{y}(x_{0},y_{0},z_{0}) = 0 \\
2C(Ax_{0} + By_{0} + Cz_{0} + D) + \lambda F_{z}(x_{0},y_{0},z_{0}) = 0 \\
F(x_{0},y_{0},z_{0}) = 0
\end{matrix} \right.\
$$
- $\frac{A}{C} = \frac{F_{x}(x_{0},y_{0},z_{0})}{F_{z}(x_{0},y_{0},z_{0})},\quad\frac{B}{C} = \frac{F_{y}(x_{0},y_{0},z_{0})}{F_{z}(x_{0},y_{0},z_{0})}$
- $\frac{A}{F_{x}\left( x_{0},y_{0},z_{0} \right)} = \frac{B}{F_{y}\left( x_{0},y_{0},z_{0} \right)} = \frac{C}{F_{z}\left( x_{0},y_{0},z_{0} \right)}$
- $\mathbf{n} = \left( \frac{x}{a^{2}},\frac{y}{b^{2}},\frac{z}{c^{2}} \right)$
- $\frac{x}{a^{2}}(X - x) + \frac{y}{b^{2}}(Y - y) + \frac{z}{c^{2}}(Z - z) = 0$
- $\frac{xX}{a^{2}} + \frac{yY}{b^{2}} + \frac{zZ}{c^{2}} = 1$
- $\varphi(x,y,z) = \frac{1}{\sqrt{\frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}}}}$
- $$
\begin{aligned}
\iint_{\Sigma}^{}\frac{dS}{\varphi(x,y,z)} & = \iint_{\Sigma}^{}\frac{\mathbf{r}}{\varphi^{2}(x,y,z)} \cdot \mathbf{e}_{n}dS = \iiint_{\Omega}^{}{div}\left( \frac{\mathbf{r}}{\varphi^{2}(x,y,z)} \right)dV(\Omega\text{是}\Sigma\text{所围成的区域}) \\
 & = \iiint_{\Omega}^{}\frac{5}{\varphi^{2}(x,y,z)}dV = 5\iiint_{\Omega}^{}\left( \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} \right)dV
\end{aligned}
$$
- $$
\begin{matrix}
5\iiint_{\Omega}^{}\left( \frac{x^{2}}{a^{4}} + \frac{y^{2}}{b^{4}} + \frac{z^{2}}{c^{4}} \right)dV = 5abc\iiint_{\Omega'}^{}\left( \frac{u^{2}}{a^{2}} + \frac{v^{2}}{b^{2}} + \frac{w^{2}}{c^{2}} \right)dudvdw \\
 = 5abc\left( \frac{1}{a^{2}}\iiint_{\Omega'}^{}u^{2}dudvdw + \frac{1}{b^{2}}\iiint_{\Omega'}^{}v^{2}dudvdw + \frac{1}{c^{2}}\iiint_{\Omega'}^{}w^{2}dudvdw \right) \\
 = 5abc\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\iiint_{\Omega'}^{}u^{2}dudvdw \\
 = \frac{5}{3}abc\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\iiint_{\Omega'}^{}(u^{2} + v^{2} + w^{2})dudvdw \\
 = \frac{5}{3}abc\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)\int_{0}^{2\pi}d\varphi\int_{0}^{\pi}d\theta\int_{0}^{1}r^{2} \cdot r^{2}\sin\theta dr \\
 = \frac{4}{3}abc\pi\left( \frac{1}{a^{2}} + \frac{1}{b^{2}} + \frac{1}{c^{2}} \right)
\end{matrix}
$$
- $$
\begin{matrix}
\mathbf{R}^{T}(\mathbf{P}^{T}\mathbf{B}\mathbf{P})\mathbf{R} = diag(b_{1},b_{2},\ldots,b_{n}) \triangleq \Lambda(b_{i} > 0,i = 1,2,\ldots,n) \\
\mathbf{R}^{T}(\mathbf{P}^{T}\mathbf{A}\mathbf{P})\mathbf{R} = \mathbf{R}^{T}\mathbf{I}\mathbf{R} = \mathbf{I}
\end{matrix}
$$
- $\mathbf{Q}^{T}\mathbf{BQ} = \mathbf{\Lambda},\quad\mathbf{Q}^{T}\mathbf{AQ} = \mathbf{I}$
- $\mathbf{Q}^{T}(\mathbf{A} + \mathbf{B})\mathbf{Q} = \mathbf{Q}^{T}\mathbf{AQ} + \mathbf{Q}^{T}\mathbf{BQ} = \mathbf{\Lambda} + \mathbf{I}$
- $\left| \mathbf{Q}^{T}(\mathbf{A} + \mathbf{B})\mathbf{Q} \right| = \left| \mathbf{Q} \right|^{2}|\mathbf{A} + \mathbf{B}| = |\mathbf{\Lambda} + \mathbf{I}| = \prod_{i = 1}^{n}\left( 1 + b_{i} \right) \geq 1 + \prod_{i = 1}^{n}b_{i} = |\mathbf{I}| + |\mathbf{\Lambda}|$

## 二级结论与解题套路
- 这表明向量 $(A,B,C)//(F_{x}(x_{0},y_{0},z_{0}),F_{y}(x_{0},y_{0},z_{0}),F_{x}(x_{0},y_{0},z_{0}))$ ，即结论成立.

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11783 | 切片: puheping_vol3_ch001_p8*
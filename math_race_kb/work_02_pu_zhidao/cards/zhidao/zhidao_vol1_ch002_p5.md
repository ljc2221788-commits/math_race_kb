# 卡片: zhidao_vol1_ch002_p5
来源书名: 《大学数学竞赛指导》
章节: 高等数学
卷/分册: vol1 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\Delta = \left| \begin{matrix}
2 & - \frac{2x}{\sqrt{2 - x^{2}}} \\
 - 2 & \frac{18}{y^{2}}
\end{matrix} \right| = 4\left( \frac{9}{y^{2}} - \frac{x}{\sqrt{2 - x^{2}}} \right) = 0.
$$
- $$
\left\{ \begin{matrix}
x - y = 0, \\
\sqrt{2 - x^{2}} - \frac{9}{y} = 0.
\end{matrix} \right.\
$$
- $$
\begin{aligned}
M & = \left\{ P(x) \in \mathbb{R}^{2} \mid 0 < x < \sqrt{2} \right\} \\
 & = \{(u,v) \in \mathbb{R}^{2} \mid u^{2} + v^{2} = 2,u > 0,v > 0\}
\end{aligned}
$$
- $N = \{ Q(y) \in \mathbb{R}^{2} \mid y > 0\} = \{(u,v) \in \mathbb{R}^{2} \mid uv = 9,u > 0,v > 0\}$
- $f(x,y) = (x - y)^{2} + \left( \sqrt{2 - x^{2}} - \frac{9}{y} \right)^{2} = \lbrack\rho(P(x),Q(y))\rbrack^{2}.$
- $(u + v)^{2} = u^{2} + 2uv + v^{2} < 2(u^{2} + v^{2}) = 4,$
- $u + v > 2\sqrt{uv} = 6,$
- $\rho(P(x),Q(y)) \geq \rho(C,H).$
- $f(x,y) \geq \lbrack\rho(C,H)\rbrack^{2} = (3 - 1)^{2} + (3 - 1)^{2} = 8.$
- $M = \iiint_{\Omega}^{}dv = \int_{0}^{2\pi}d\varphi\int_{0}^{1}\rho d\rho\int_{\rho^{2}}^{1}dz = \frac{\pi}{2},$
- $M_{xy} = \iiint_{\Omega}^{}zdv = \int_{0}^{2\pi}d\varphi\int_{0}^{1}\rho d\rho\int_{\rho^{2}}^{1}zdz = \frac{\pi}{3},$
- $F(x,y,z,\lambda) = x^{2} + y^{2} + \left( z - \frac{2}{3} \right)^{2} + \lambda(x^{2} + y^{2} - z),$
- $\left\{ \frac{\partial F}{\partial x} = 2x + 2\lambda x = 0, \right.\$
- $\left\{ \frac{\partial F}{\partial y} = 2y + 2\lambda y = 0, \right.\$
- $\left\lfloor \frac{\partial F}{\partial z} = 2\left( z - \frac{2}{3} \right) - \lambda = 0 \right.\$
- $\overrightarrow{QP} = \left\lbrack - \frac{1}{\sqrt{12}}, - \frac{1}{\sqrt{12}},\frac{1}{2} \right\rbrack = \sqrt{\frac{5}{12}}\left\lbrack - \sqrt{\frac{1}{5}}, - \sqrt{\frac{1}{5}},\sqrt{\frac{3}{5}} \right\rbrack.$
- $$
\begin{aligned}
|f(1,2)|^{2} & = |f_{x}^{'2}(\xi,\eta) + 4f_{y}^{'2}(\xi,\eta) + 4f_{x}'(\xi,\eta)f_{x}'(\xi,\eta)| \\
 & \leq f_{x}^{'2}(\xi,\eta) + 4f_{y}^{'2}(\xi,\eta) + 2|2f_{x}'(\xi,\eta)||f_{y}'(\xi,\eta)| \\
 & \leq f_{x}^{'2}(\xi,\eta) + 4f_{y}^{'2}(\xi,\eta) + 4f_{x}^{'2}(\xi,\eta) + f_{y}^{'2}(\xi,\eta) \\
 & = 5|f_{x}'(\xi,\eta) + f_{y}'(\xi,\eta)| \leq 5,
\end{aligned}
$$
- $f(x_{1},x_{2},\ldots,x_{n}) = \sum_{i,j = 1}^{n}a_{ij}x_{i}x_{j}$
- $L(x_{1},x_{2},\ldots,x_{n},\lambda) = \sum_{i,j = 1}^{n}a_{ij}x_{i}x_{j} - \lambda\left( \sum_{i = 1}^{n}x_{i}^{2} - 1 \right),$
- $$
\left\{ \begin{matrix}
\frac{\partial L}{\partial x_{1}} = \frac{\partial f}{\partial x_{1}} - \lambda\frac{\partial g}{\partial x_{1}} = 2\lbrack(a_{11} - \lambda)x_{1} + a_{12}x_{2} + \ldots + a_{1n}x_{n}\rbrack = 0, \\
\frac{\partial L}{\partial x_{2}} = \frac{\partial f}{\partial x_{2}} - \lambda\frac{\partial g}{\partial x_{2}} = 2\lbrack a_{11}x_{1} + (a_{12} - \lambda)x_{2} + \ldots + a_{1n}x_{n}\rbrack = 0, \\
 \vdots \\
\frac{\partial L}{\partial x_{n}} = \frac{\partial f}{\partial x_{n}} - \lambda\frac{\partial g}{\partial x_{n}} = 2\lbrack a_{11}x_{1} + a_{12}x_{2} + \ldots + (a_{1n} - \lambda)x_{n}\rbrack = 0,
\end{matrix} \right.\
$$

## 二级结论与解题套路
- 因此 $x = y,\sqrt{2 - x^{2}} = \frac{9}{y}$ , 即 $x^{4} - 2x^{2} + 81 = 0$ , 此方程无实数解. 故在驻点处 $\Delta = 0$ , 即 $\frac{x}{\sqrt{2 - x^{2}}} = \frac{9}{y^{2}}$ . 这样, 整理驻点条件得 $\frac{x}{\sqrt{2 - x^{2}}} = \frac{y^{2}}{9}$ . 注意到 
- 方法2 根据 $f(x,y)$ 的形式, 可知它是 $\mathbb{R}^{2}$ 中某类点 $P(x)$ 与另一类点 $Q(y)$ 之间的欧氏距离的平方.

## 典型例题一句话思路索引 (书名 | 章节)
- 例1.28 将均匀的抛物形体 $\Omega:x^{2} + y^{2} \leq z \leq 1$ 放在水平桌面上， — 明：当形体处于稳定平衡时，它的轴线与桌面的夹角为 $\theta = \arctan\sqrt{\frac{3}{2}}$ . [《大学数学竞赛指导》 | 高等数学]
- 例1.29 设 $f(x,y)$ 在 $\mathbb{R}^{2}$ 中连续， $f(0,0) = 0$ ，存在偏导数且当 $x^{2} + y^{2} \leq 5$ 时， $|gradf| \leq 1$ ，求证： $|f(1,2)| \leq \sqrt{5}$ — $|f(1,2)| \leq \sqrt{5}$ . [《大学数学竞赛指导》 | 高等数学]
- 例1.30 设 $\mathbf{A} = \lbrack a_{ij}\rbrack$ 为 $n$ 阶对称矩阵，求二次型函数 — 构造拉格朗日辅助函数 [《大学数学竞赛指导》 | 高等数学]

---
*字符数: 5553 | 切片: zhidao_vol1_ch002_p5*
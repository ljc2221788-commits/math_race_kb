# 卡片: zhidao_vol1_ch007_p4
来源书名: 《大学数学竞赛指导》
章节: 数学分析
卷/分册: vol1 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 & w = \lbrack(\lambda x)',(\lambda y)', - \lambda'\rbrack|_{t = t_{0}} = \lambda'\lbrack x,y, - 1\rbrack|_{t = t_{0}} + \lambda\lbrack x',y',0\rbrack|_{t = t_{0}} \\
 & \quad = \lambda'(t_{0})u + \lambda(t_{0})v = - \frac{4(xx' + yy')}{(x^{2} + y^{2} + 1)^{2}}|_{t = t_{0}}u + \lambda(t_{0})v \\
 & \quad = - \lambda^{2}(t_{0})(u \cdot v)u + \lambda(t_{0})v,
\end{aligned}
$$
- $\lambda = \frac{2}{x^{2} + y^{2} + 1}.$
- $\mathbf{u} \cdot \mathbf{u} = \frac{2}{\lambda(t_{0})}$
- $$
\begin{aligned}
\frac{1}{\lambda(t_{0})}w & = - \lambda(t_{0})(\mathbf{u} \cdot \mathbf{v})\mathbf{u} + \mathbf{v} = - \lambda(t_{0})(\mathbf{u} \cdot \mathbf{u})(\mathbf{u}_{0} \cdot \mathbf{v})\mathbf{u}_{0} + \mathbf{v} \\
 & = - 2(\mathbf{u}_{0} \cdot \mathbf{v})\mathbf{u}_{0} + \mathbf{v}.
\end{aligned}
$$
- $$
\begin{aligned}
 & \frac{w_{1}}{\lambda(t_{0})} \cdot \frac{w_{2}}{\lambda(t_{0})} = \lbrack - 2(u_{0} \cdot v_{1})u_{0} + v_{1}\rbrack\lbrack - 2(u_{0} \cdot v_{2})u_{0} + v_{2}\rbrack \\
 & \quad\quad = 4(u_{0} \cdot v_{1})(u_{0} \cdot v_{2}) + v_{1} \cdot v_{2} - 2(u_{0} \cdot v_{1})(u_{0} \cdot v_{2}) \\
 & \quad\quad - 2(u_{0} \cdot v_{1})(u_{0} \cdot v_{2}) = v_{1} \cdot v_{2}.
\end{aligned}
$$
- $$
\mathbf{M} = \begin{bmatrix}
\frac{\partial f_{1}}{\partial x_{1}} & \frac{\partial f_{1}}{\partial x_{2}} & \ldots & \frac{\partial f_{1}}{\partial x_{n + 1}} \\
\frac{\partial f_{2}}{\partial x_{1}} & \frac{\partial f_{2}}{\partial x_{2}} & \ldots & \frac{\partial f_{2}}{\partial x_{n + 1}} \\
 \vdots & \vdots & & \vdots \\
\frac{\partial f_{n}}{\partial x_{1}} & \frac{\partial f_{n}}{\partial x_{2}} & \ldots & \frac{\partial f_{n}}{\partial x_{n + 1}}
\end{bmatrix},
$$
- $\sum_{j = 1}^{n + 1}( - 1)^{j}\frac{\partial}{\partial x_{j}}det\mathbf{M}_{j} = 0.$
- $$
\begin{matrix}
\sum_{j = 1}^{n + 1}( - 1)^{j}\frac{\partial}{\partial x_{j}}\det\mathbf{M}_{j} \\
 = \sum_{j = 1}^{n + 1}( - 1)^{j}\sum_{k \in \{ 1,2,\ldots,n + 1\} \smallsetminus \{ j\}}^{}\det\mathbf{M}_{j,k} \\
 = \sum_{j = 1}^{n + 1}( - 1)^{j}\sum_{l = 1}^{n}\left\lbrack \sum_{k < j}^{}( - 1)^{k + l}\frac{\partial^{2}f_{l}}{\partial x_{k}\partial x_{j}}\det\mathbf{M}_{jk}^{l} + \sum_{k > j}^{}( - 1)^{k + l - 1}\frac{\partial^{2}f_{l}}{\partial x_{k}\partial x_{j}}\det\mathbf{M}_{jk}^{l} \right\rbrack \\
 = \sum_{k = 1}^{n + 1}( - 1)^{k}\sum_{l = 1}^{n}\left\lbrack \sum_{j < k}^{}( - 1)^{j + l}\frac{\partial^{2}f_{l}}{\partial x_{j}\partial x_{k}}\det\mathbf{M}_{kj}^{l} + \sum_{j > k}^{}( - 1)^{j + l - 1}\frac{\partial^{2}f_{l}}{\partial x_{j}\partial x_{k}}\det\mathbf{M}_{kj}^{l} \right\rbrack \\
 = - \sum_{j = 1}^{n + 1}( - 1)^{j}\sum_{l = 1}^{n}\left\lbrack \sum_{k < j}^{}( - 1)^{k + l}\frac{\partial^{2}f_{l}}{\partial x_{k}\partial x_{j}}\det\mathbf{M}_{jk} + \sum_{k > j}^{}( - 1)^{k + l - 1}\frac{\partial^{2}f_{l}}{\partial x_{k}\partial x_{j}}\det\mathbf{M}_{jk}^{l} \right\rbrack,
\end{matrix}
$$
- $$
\begin{aligned}
\frac{\frac{1}{x^{2}} - \frac{4}{\pi^{2}}}{\frac{1}{\sin^{2}x} - 1} & = \frac{- 2\frac{1}{y^{3}}}{- 2\frac{\cos y}{\sin^{3}y}} = \frac{\tan y\sin^{2}y}{y^{3}} = \frac{\tan^{2}z + 2\sin^{2}z}{3z^{2}} \\
 & = \frac{\tan w\sec^{2}w + \sin 2w}{3w} = \frac{\tan w + \tan^{3}w + \sin 2w}{3w} \\
 & = \frac{\sec^{2}u + 3\tan^{2}u\sec^{2}u + 2\cos 2u}{3}
\end{aligned}
$$
- $= \frac{1}{3}\tan^{2}u(1 + 3\sec^{2}u - 4\cos^{2}u) + 1 > 1,$
- $\frac{(P' \times P^{''}) \cdot P^{'''}}{|P' \times P^{''}|^{2}}$
- $\dot{P} = \dot{s}P',\quad\ddot{P} = \ddot{s}P' + {\dot{s}}^{2}P^{''},\quad\dot{P} \times \ddot{P} = {\dot{s}}^{3}P' \times P^{''}.$
- $$
\begin{aligned}
(\dot{P} \times \ddot{P}) \cdot \dddot{P} & = - (\dot{P} \times \dddot{P}) \cdot \ddot{P} \\
 & = - (3{\dot{s}}^{2}\ddot{s}P' \times P^{''} + {\dot{s}}^{4}P' \times P^{'''}) \cdot (\ddot{s}P' + {\dot{s}}^{2}P^{''}) \\
 & = - {\dot{s}}^{6}(P' \times P^{'''}) \cdot P^{''} = {\dot{s}}^{6}(P' \times P^{''}) \cdot P^{'''}.
\end{aligned}
$$
- $f(x) \geq e^{x_{0} - x}\delta + 1 \geq \delta + 1 \Rightarrow f'(x) \leq - \delta,$
- $f(x) \leq 1,\quad\forall x \in ( - \infty, + \infty).$
- $$
\begin{aligned}
f(x) & = f(x_{0}) + f'(x_{0})(x - x_{0}) + \frac{1}{2}f^{''}(\xi(x))(x - x_{0})^{2} \\
 & > f(x_{0}) + f'(x_{0})(x - x_{0}),
\end{aligned}
$$
- $f(x_{1}) > f\left( \frac{x_{2} + x_{1}}{2} \right) + f'\left( \frac{x_{2} + x_{1}}{2} \right)\left( x_{1} - \frac{x_{2} + x_{1}}{2} \right),$
- $f(x_{2}) > f\left( \frac{x_{2} + x_{1}}{2} \right) + f'\left( \frac{x_{2} + x_{1}}{2} \right)\left( x_{2} - \frac{x_{2} + x_{1}}{2} \right),$
- $$
\begin{aligned}
f\left( \frac{x_{1} + x_{2} + x_{3} + x_{4}}{2^{2}} \right) & \leq \frac{1}{2}f\left( \frac{x_{1} + x_{2}}{2} \right) + \frac{1}{2}f\left( \frac{x_{3} + x_{4}}{2} \right) \\
 & \leq \frac{1}{2^{2}}(f(x_{1}) + f(x_{2}) + f(x_{3}) + f(x_{4})),
\end{aligned}
$$
- $x_{i} = \frac{x_{1} + x_{2} + \cdots + x_{n}}{n} = x_{0},\quad i = n + 1,n + 2,\ldots,m,$

## 二级结论与解题套路
- 证 记 $M_{j,k}$ 是从 $\mathbf{M}$ 中去掉第 $j$ 列后并对其第 $k$ 列上的元素求偏导 $\frac{\partial}{\partial x_{j}}$ 得到的方阵， $M_{jk}^{l}$ 是从 $\mathbf{M}$ 中去掉第 $j,k$ 列及第 $l$ 行后得到的方阵。由行列式的性质可知
- 证 由柯西中值定理知
- 注意到 $\dot{P} \times \ddot{P} = (\dot{P} \times \ddot{P})^{\cdot} = 3{\dot{s}}^{2}\ddot{s}P' \times P^{''} + {\dot{s}}^{4}P' \times P^{'''}$ , 因而
- 又 $x \in ( - \infty,x_{0})$ 时， $f(x)$ 单调下降，且 $f(x) \geq 1 + \delta$ ，故有 $\lim_{x \rightarrow - \infty}f(x) = a \geq 1 + \delta$ ，由微分中值定理，存在点列 $x_{n} \in ( - n - 1, - n)$ ，使得 $f'(x_{n}) = f( - n) - f( - n - 1) \rightarrow
- 其次，同上述方法我们考虑 $- f(x)$ ，可得到 $- f(x) \leq 1,\forall x \in ( - \infty, + \infty)$ ，于是有 $|f(x)| \leq 1,\forall x \in ( - \infty, + \infty)$ ，证毕。
- 例8.8 设 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的函数且满足 $f\left( \frac{x_{1} + x_{2}}{2} \right) < \frac{f(x_{1}) + f(x_{2})}{2},\forall x_{1},x_{2} \in \lbrack a,b\rbrack$ , 则称 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的凸函数, 有如下结论:
- (2) 若 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的有界凸函数，则下列结论成立：
- 对于①和③的证明，由②和④的结论是很容易的，这里略去.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 8.4 设 U 是 $R^{n + 1}$ 中的开集, $f_{i}(i = 1,2,\cdots,n)$ 是 U 中的无限次可微函数 — 明： [《大学数学竞赛指导》 | 数学分析]
- 例8.5  — 明： $\frac{1}{\sin^{2}x} - \frac{1}{x^{2}} < 1 - \frac{4}{\pi^{2}}\left( 0 < x < \frac{\pi}{2} \right).$ [《大学数学竞赛指导》 | 数学分析]
- 例8.6 设 $P(t) = (x(t),y(t),z(t))(t \in \mathbb{R})$ 是一光滑的空间曲线 — 明： [《大学数学竞赛指导》 | 数学分析]
- 例8.7 设 $f(x)$ 在实轴上有界且可微，满足 $\left| f(x) + f'(x) \right| \leq 1,x \in ( - \infty,\infty)$ — $|f(x)| \leq 1,\forall x \in ( - \infty, + \infty)$ . [《大学数学竞赛指导》 | 数学分析]
- 例8.8 设 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的函数且满足 $f\left( \frac{x_{1} + x_{2}}{2} \right) < \frac{f(x_{1}) + f(x_{2})}{2},\forall x_{1},x_{2} \in \lbrack a,b\rbrack$ , 则称 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的凸函数, 有如下结论 — (1) 由于 $\forall x,x_{0} \ [《大学数学竞赛指导》 | 数学分析]
- 例8.9 设函数 $u(x,y,z)$ 在闭区域 $x^{2} + y^{2} + z^{2} \leq 1$ 上连续，在开区域 $x^{2} + y^{2} + z^{2} < 1$ 中可微，且满足拉普拉斯方程 — 记 $f(r) = \iint_{\Gamma_{r}}^{}u(x,y,z)dS.$ 由第一型曲面积分与第二型曲面积分的关系及第二型曲面积分关于球坐标 [《大学数学竞赛指导》 | 数学分析]

---
*字符数: 11310 | 切片: zhidao_vol1_ch007_p4*
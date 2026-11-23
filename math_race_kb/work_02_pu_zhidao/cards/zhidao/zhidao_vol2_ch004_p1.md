# 卡片: zhidao_vol2_ch004_p1
来源书名: 《大学数学竞赛指导》
章节: 线性空间与线性变换
卷/分册: vol2 | 片段: _p1
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $\mathbf{A}U_{i} = \mathbf{A}f_{i}(\mathbf{A})V = f_{i}(\mathbf{A})(\mathbf{A}V) \subset f_{i}(\mathbf{A})V = U_{i},$
- $g_{i}(\mathbf{A})U_{i} = g_{i}(\mathbf{A})f_{i}(\mathbf{A})V = g(\mathbf{A})V = \mathbf{0}.$
- $f_{1}(\lambda)u_{1}(\lambda) + f_{2}(\lambda)u_{2}(\lambda) + \ldots + f_{s}(\lambda)u_{s}(\lambda) = 1,$
- $\alpha = f_{1}(\mathbf{A})u_{1}(\mathbf{A})\alpha + f_{2}(\mathbf{A})u_{2}(\mathbf{A})\alpha + \ldots + f_{s}(\mathbf{A})u_{s}(\mathbf{A})\alpha,$
- $u(\lambda)f_{i}(\lambda) + v(\lambda)g_{i}(\lambda) = 1,$
- $u(\mathbf{A})f_{i}(\mathbf{A})\mathbf{\beta}_{i} + v(\mathbf{A})\mathbf{g}_{i}(\mathbf{A})\mathbf{\beta}_{i} = \mathbf{\beta}_{i} = \mathbf{0}.$
- $\mathbf{\alpha} = u(\mathbf{A})f_{i}(\mathbf{A})\mathbf{\alpha} + v(\mathbf{A})g_{i}(\mathbf{A})\mathbf{\alpha} = f_{i}(\mathbf{A})(u(\mathbf{A})\mathbf{\alpha}) \in U_{i}.$
- $$
\begin{matrix}
g(T)\mathbf{\alpha}_{1} = g(T)\mathbf{\alpha}_{2} = \ldots = g(T)\mathbf{\alpha}_{m - 1} = \mathbf{0}, \\
g(T)(\mathbf{\alpha}_{1} + \mathbf{\alpha}_{2} + \ldots + \mathbf{\alpha}_{m}) = g(T)\mathbf{\alpha}_{m} = g(T)\mathbf{\alpha}.
\end{matrix}
$$
- $$
\begin{matrix}
V\overset{\phi_{\alpha}}{\rightarrow}V, \\
\beta \mapsto \beta - 2\frac{\langle\beta,\alpha\rangle}{\langle\alpha,\alpha\rangle}\alpha;
\end{matrix}
$$
- $k_{1}\phi_{\alpha_{1}} + k_{2}\phi_{\alpha_{2}} + \ldots + k_{n}\phi_{\alpha_{n}}$
- $$
\left\{ \begin{matrix}
(k_{1}\phi_{\alpha_{1}} + k_{2}\phi_{\alpha_{2}} + \ldots + k_{n}\phi_{\alpha_{n}})(\mathbf{\alpha}_{1}) = \mathbf{\alpha}_{1}, \\
(k_{1}\phi_{\alpha_{1}} + k_{2}\phi_{\alpha_{2}} + \ldots + k_{n}\phi_{\alpha_{n}})(\mathbf{\alpha}_{2}) = \mathbf{\alpha}_{2}, \\
 \vdots \\
(k_{1}\phi_{\alpha_{1}} + k_{2}\phi_{\alpha_{2}} + \ldots + k_{n}\phi_{\alpha_{n}})(\mathbf{\alpha}_{n}) = \mathbf{\alpha}_{n}.
\end{matrix} \right.\
$$
- $$
\left\{ \begin{matrix}
 - k_{1} + k_{2} + \ldots + k_{n} = 1, \\
k_{1} - k_{2} + \ldots + k_{n} = 1, \\
 \vdots \\
k_{1} + k_{2} + \ldots - k_{n} = 1.
\end{matrix} \right.\
$$
- $$
\mathbf{A} = \begin{bmatrix}
 - a_{1} & 1 & 0 & \ldots & 0 & 0 \\
 - a_{2} & 0 & 1 & \ldots & 0 & 0 \\
\ldots & \ldots & \ldots & & \ldots & \ldots \\
 - a_{n - 1} & 0 & 0 & \ldots & 0 & 1 \\
 - a_{n} & 0 & 0 & \ldots & 0 & 0
\end{bmatrix}.
$$
- $$
\lambda\mathbf{E} - \mathbf{A} = \begin{bmatrix}
\lambda + a_{1} & - 1 & 0 & \ldots & 0 & 0 \\
a_{2} & \lambda & - 1 & \ldots & 0 & 0 \\
\ldots & \ldots & \ldots & & \ldots & \ldots \\
a_{n - 1} & 0 & 0 & \ldots & \lambda & - 1 \\
a_{n} & 0 & 0 & \ldots & 0 & \lambda
\end{bmatrix} \rightarrow \begin{bmatrix}
1 & & & \\
 & 1 & & \\
 & & \ddots & \\
 & & & d_{n}(\lambda)
\end{bmatrix},
$$
- $\lambda_{i} = 0,\quad 1 < i < k,\quad\lambda_{k + 1} = 1,\quad s = t.$
- $$
\begin{bmatrix}
0 & 0 & \ldots & 0 & 0 \\
1 & 0 & \ldots & 0 & 0 \\
0 & 1 & \ldots & 0 & 0 \\
 \vdots & \vdots & & \vdots & \vdots \\
0 & 0 & \ldots & 1 & 0
\end{bmatrix}.
$$
- $k_{0}\eta + k_{1}\sigma\eta + \ldots + k_{n - 1}\sigma^{n - 1}\eta = 0,$
- $\sigma^{n - 1}\left( k_{0}\eta + k_{1}\sigma\eta + \ldots + k_{n - 1}\sigma^{n - 1}\eta \right) = k_{0}\sigma^{n - 1}\eta = 0,$
- $$
\begin{bmatrix}
0 & 0 & \ldots & 0 & 0 \\
1 & 0 & \ldots & 0 & 0 \\
0 & 1 & \ldots & 0 & 0 \\
 \vdots & \vdots & & \vdots & \vdots \\
0 & 0 & \ldots & 1 & 0
\end{bmatrix}.
$$
- $$
\begin{matrix}
\mathbf{\beta}_{1} = \mathbf{\alpha}_{1}, \\
\mathbf{\beta}_{2} = \mathbf{\alpha}_{2} - \frac{\langle\mathbf{\alpha}_{2}\mathbf{\beta}_{1}\rangle}{\langle\mathbf{\beta}_{1}\mathbf{\beta}_{1}\rangle}\mathbf{\beta}_{1}, \\
 \vdots 
\end{matrix}
$$

## 二级结论与解题套路
- 证 当 $m = 1$ 时结论显然成立.
- 假设结论对 m-1 正确.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 16.1 设 A 是有限维线性空间 V 上的线性变换， $g(\lambda)$ 是线性变换 A 的一个零化多项式 $(g(A) = 0)$ — 为两两互素多项式乘积，即 $g(\lambda) = g_{1}(\lambda)g_{2}(\lambda)\cdots g_{s}(\lambda)$ ，则 V 可以分解成不变子空间的直和 $V = V_{1}\dot{+}V_{2}\dot{+}\cdots\dot{+}V_{s}$ ，其中 [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例 16.2 设 V 是数域 F 的线性空间, T 是 V 的一个线性变换, $\lambda_{0} \in F$ , 满足 $(T - \lambda_{0}E)^{h}\alpha = 0$ 的向量 $\alpha$ 称为 T 的关于 $\lambda_{0}$ 的高为 h 的根向量 — 明: 如果 $\alpha_{1} + \alpha_{2} + \cdots + \alpha_{m} = \alpha \in W$ , 则 $\alpha_{i} \in W(i = 1,2,\cdots,m)$ . [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例 16.3 设 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 是 n 阶实方阵 A 的全部特征根， $- \lambda_{i}(i = 1,2,\cdots,n)$ 不是 A 的特征根 — 明：变换 $\Phi:\Phi X = A^{T}X + XA(X \in \mathbb{R}^{n \times n})$ 是可逆线性变换 [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例16.4 设 $V$ 是 $n$ 维欧氏空间, $n \geq 3$ , 给定非零向量 $\alpha \in V$ , 令 — （1）按照定义可验证 $\langle\phi_{\alpha}(\mathbf{\beta}_{1}),\phi_{\alpha}(\mathbf{\beta}_{2})\rangle = \langle\mathbf{\beta}_{1},\mathbf{\beta}_{2}\rangle.$ [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例 16.5 设域F上的 n 维线性空间 V 上的一个线性变换 A 在基底 $\alpha_{1}$ ， $\alpha_{2},\cdots,\alpha_{n}$ 下的矩阵为 — $$\lambda\mathbf{E} - \mathbf{A} = \begin{bmatrix} [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例 16.6 设 V 是 R 上 $n(n > 2)$ 维线性空间, W 是 V 上 $k(1 \leq k \leq n - 2)$ 维子空间, 则 V 有无数个 $k + 1$ 维子空间包含 W — 取 W 的基 $\alpha_{1},\alpha_{2},\cdots,\alpha_{k}$ ，扩充为 V 的基 $\alpha_{1},\alpha_{2},\cdots,\alpha_{k},\alpha_{k + 1},\cdots,\alpha_{n}$ [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例16.7 设 $\sigma$ 是数域 $\mathbb{F}$ 上 $n$ 维线性空间 $V$ 的线性变换 — 明: [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例 16.8 设 $A \in R^{n \times n},r(A) = n$ ， — 明：存在正交矩阵 Q 和正线（主对角线上的元素为正）上三角矩阵 R，使得 A = QR，并且这种分解是唯一的 [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例 16.9  — 明： $R^{n}$ 的任何真子空间是某个齐次线性方程组的解空间. [《大学数学竞赛指导》 | 线性空间与线性变换]

---
*字符数: 11751 | 切片: zhidao_vol2_ch004_p1*
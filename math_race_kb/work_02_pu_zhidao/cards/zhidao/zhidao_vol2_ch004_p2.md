# 卡片: zhidao_vol2_ch004_p2
来源书名: 《大学数学竞赛指导》
章节: 线性空间与线性变换
卷/分册: vol2 | 片段: _p2
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId21.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId24.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $x_{1}^{2} + x_{2}^{2} + \ldots + x_{n - 1}^{2} = x_{n}^{2},$
- $y_{1}^{2} + y_{2}^{2} + \ldots + y_{n - 1}^{2} = y_{n}^{2},$
- $x_{1}y_{1} + x_{2}y_{2} + \ldots + x_{n - 1}y_{n - 1} = x_{n}y_{n},$
- $$
\begin{aligned}
 & \mid x_{1}y_{1} + x_{1}y_{2} + \ldots + x_{n - 1}y_{n - 1} \mid^{2} \\
 & \leq (x_{1}^{2} + x_{2}^{2} + \ldots + x_{n - 1}^{2})(y_{1}^{2} + y_{2}^{2} + \ldots + y_{n - 1}^{2}),
\end{aligned}
$$
- $$
\begin{aligned}
 & \text{这是由于}\sqrt{(1 + a)\sin^{2}x + \cos^{2}x}\sqrt{\sin^{2}x + \cos^{2}x} \\
 & \quad\quad = \left\lbrack (\sqrt{1 + a}\sin x)^{2} + (\cos x)^{2} \right\rbrack^{\frac{1}{2}}\left\lbrack (\sin x)^{2} + (\cos x)^{2} \right\rbrack^{\frac{1}{2}} \\
 & \quad\quad \geq \left| \sqrt{1 + a}\sin x \cdot \sin x + \cos x \cdot \cos x \right|.
\end{aligned}
$$
- $\sum_{i = 1}^{\infty}\sqrt{\frac{n_{i}}{2^{i}}} \leq \sqrt{\log_{2}n} + \sqrt{2}.$
- $\sum_{i = 1}^{\infty}\frac{n_{i}}{2^{i}} \leq \sum_{j = 1}^{n}a_{j} = 1,\quad\sum_{i = 1}^{\infty}n_{i} = n.$
- $$
\begin{matrix}
\sum_{i = 1}^{\infty}\sqrt{\frac{n_{i}}{2^{i}}} = \sum_{i = 1}^{\lbrack\log_{2}n\rbrack}\sqrt{\frac{n_{i}}{2^{i}}} + \sum_{i = \lbrack\log_{2}n\rbrack + 1}^{\infty}\sqrt{\frac{n_{i}}{2^{i}}} \\
 \leq \left( \sum_{i = 1}^{\lbrack\log_{2}n\rbrack}1 \right)^{\frac{1}{2}}\left( \sum_{i = 1}^{\lbrack\log_{2}n\rbrack}\frac{n_{i}}{2^{i}} \right)^{\frac{1}{2}} + \left( \sum_{i = \lbrack\log_{2}n\rbrack + 1}^{\infty}n_{i} \right)^{\frac{1}{2}}\left( \sum_{i = \lbrack\log_{2}n\rbrack + 1}^{\infty}\frac{1}{2^{i}} \right)^{\frac{1}{2}} \\
 \leq \sqrt{\log_{2}n} + \sqrt{n}2^{- \frac{\lbrack\log_{2}n\rbrack + 1}{2}}\left( \sum_{i = 0}^{\infty}\frac{1}{2^{i}} \right)^{\frac{1}{2}} \\
 \leq \sqrt{\log_{2}n} + \sqrt{n}2^{- \frac{\lbrack\log_{2}n\rbrack + 1}{2}}\sqrt{2} \\
 = \sqrt{\log_{2}n} + \sqrt{2}.
\end{matrix}
$$
- $$
\begin{aligned}
\mathbf{Q}^{T}\mathbf{A}\mathbf{Q} & = \begin{bmatrix}
\lambda_{1} & & & \\
 & \lambda_{2} & & \\
 & & \ddots & \\
 & & & \lambda_{n}
\end{bmatrix} \\
 & = \lambda_{1}\begin{bmatrix}
1 & & & \\
 & 0 & & \\
 & & \ddots & \\
 & & & 0
\end{bmatrix} + \lambda_{2}\begin{bmatrix}
0 & & & \\
 & 1 & & \\
 & & \ddots & \\
 & & & 0
\end{bmatrix} + \ldots + \lambda_{n}\begin{bmatrix}
0 & & & \\
 & 0 & & \\
 & & \ddots & \\
 & & & 1
\end{bmatrix} \\
 & = \lambda_{1}\mathbf{e}_{1}\mathbf{e}_{1}^{T} + \lambda_{2}\mathbf{e}_{2}\mathbf{e}_{2}^{T} + \ldots + \lambda_{n}\mathbf{e}_{n}\mathbf{e}_{n}^{T},
\end{aligned}
$$
- $\mathbf{A} = \lambda_{1}\mathbf{Q}\mathbf{e}_{1}\mathbf{e}_{1}^{T}\mathbf{Q}^{T} + \lambda_{2}\mathbf{Q}\mathbf{e}_{2}\mathbf{e}_{2}^{T}\mathbf{Q}^{T} + \ldots + \lambda_{n}\mathbf{Q}\mathbf{e}_{n}\mathbf{e}_{n}^{T}\mathbf{Q}^{T},$
- $$
\langle\mathbf{\alpha}_{i},\mathbf{\alpha}_{j}\rangle = \langle{\mathbf{Q}\mathbf{e}}_{i},{\mathbf{Q}\mathbf{e}}_{j}\rangle = \mathbf{e}_{i}^{T}\mathbf{Q}^{T}{\mathbf{Q}\mathbf{e}}_{j} = \left\{ \begin{matrix}
0, & i \neq j, \\
1, & i = j.
\end{matrix} \right.\
$$
- $\mathbf{A}\mathbf{\alpha}_{i} = (\lambda_{1}\mathbf{\alpha}_{1}\mathbf{\alpha}_{1}^{T} + \ldots + \lambda_{i}\mathbf{\alpha}_{i}\mathbf{\alpha}_{i}^{T} + \ldots + \lambda_{n}\mathbf{\alpha}_{n}\mathbf{\alpha}_{n}^{T})\mathbf{\alpha}_{i} = \lambda_{i}\mathbf{\alpha}_{i},$
- $$
\begin{aligned}
2\dim(U + W) & = \dim(U + W) + \dim(U \cap W) + 1 \\
 & = \dim U + \dim W + 1 \leq 2\dim W + 1,
\end{aligned}
$$
- $\langle T_{\alpha},\beta\rangle = \langle_{\alpha},T\beta\rangle$
- $\langle T_{\mathbf{\alpha}},T\mathbf{\beta}\rangle = \langle_{\mathbf{\alpha}},T^{2}\mathbf{\beta}\rangle = \langle T^{2}\mathbf{\alpha},\mathbf{\beta}\rangle,$
- $$
\begin{aligned}
 & \langle T\gamma,T(\alpha + \beta)\rangle = \langle T^{2}\gamma,\alpha + \beta\rangle = \langle T^{2}\gamma,\alpha\rangle + \langle T^{2}\gamma,\beta\rangle \\
 & \quad\quad = \langle T\gamma,T_{\alpha}\rangle + \langle T\gamma,T_{\beta}\rangle = \langle T\gamma,T_{\alpha} + T_{\beta}\rangle. \\
 & \langle T(\alpha + \beta),T(\alpha + \beta)\rangle = \langle T(\alpha + \beta),T_{\alpha} + T_{\beta}\rangle \\
 & \quad\quad = \langle T_{\alpha},T(\alpha + \beta)\rangle + \langle T_{\beta},T(\alpha + \beta)\rangle \\
 & \quad\quad = \langle T_{\alpha},T_{\alpha} + T_{\beta}\rangle + \langle T_{\beta},T_{\alpha} + T_{\beta}\rangle \\
 & \quad\quad = \langle T_{\alpha} + T_{\beta},T_{\alpha} + T_{\beta}\rangle.
\end{aligned}
$$
- $$
\begin{aligned}
 & \langle T(\alpha + \beta) - (T_{\alpha} + T\beta),T(\alpha + \beta) - (T_{\alpha} + T\beta)\rangle \\
 & = \langle T(\alpha + \beta),T(\alpha + \beta)\rangle - 2\langle T(\alpha + \beta),T_{\alpha} + T\beta\rangle + \langle T_{\alpha} + T\beta,T_{\alpha} + T\beta\rangle \\
 & = \langle T_{\alpha} + T\beta,T_{\alpha} + T\beta\rangle - 2\langle T_{\alpha} + T\beta,T_{\alpha} + T\beta\rangle + \langle T_{\alpha} + T\beta,T_{\alpha} + T\beta\rangle \\
 & = 0,
\end{aligned}
$$
- $T(\alpha + \beta) - (T\alpha + T\beta) = 0,\quad T(\alpha + \beta) = T\alpha + T\beta.$
- $$
\begin{aligned}
 & \langle T(k\alpha) - kT\alpha,T(k\alpha) - kT\alpha\rangle \\
 & = \langle T(k\alpha),T(k\alpha)\rangle - 2k\langle T(k\alpha),T\alpha\rangle + k^{2}\langle T\alpha,T\alpha\rangle \\
 & = \langle k\alpha,T^{2}(k\alpha)\rangle - 2k\langle k\alpha,T^{2}\alpha\rangle + k^{2}\langle\alpha,T^{2}\alpha\rangle \\
 & = k\langle\alpha,T^{2}(k\alpha)\rangle - 2k^{2}\langle\alpha,T^{2}\alpha\rangle + k^{2}\langle\alpha,T^{2}\alpha\rangle \\
 & = k\langle T^{2}\alpha,k\alpha\rangle - k^{2}\langle\alpha,T^{2}\alpha\rangle
\end{aligned}
$$
- $= k^{2}\langle\alpha,T^{2}\alpha\rangle - k^{2}\langle\alpha,T^{2}\alpha\rangle = 0.$

## 二级结论与解题套路
- . 注 柯西不等式有积分形式和离散形式等形式,用柯西不等式可以巧妙地解决一些问题.下面再给出两个例题.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 16.10 设 $X = \lbrack x_{1},x_{2},\cdots,x_{n}\rbrack^{T},Y = \lbrack y_{1},y_{2},\cdots,y_{n}\rbrack^{T}$ 是 $R^{n}$ 中两个向量 — 由柯西(Cauchy)不等式有 [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例 16.11 设 A 是 n 阶方阵 — 明: $r(A^{n}) = r(A^{n + 1}) = r(A^{n + 2}) = \cdots$ . [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例 16.12 设 A 是实对称矩阵, $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 是 A 的 n 个特征值 — 明:存在两两正交的单位特征向量 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ ,使得 $A = \lambda_{1}\alpha_{1}\alpha_{1}^{T} + \lambda_{2}\alpha_{2}\alpha_{2}^{T} + \cdots [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例 16.13 设 U, W 是 V 的子空间, 若 $\dim(U + W) = \dim(U \cap W) + 1$ , 则 $U \subset W$ 或 $W \subset U$ — 不妨设 $\dim U \leq \dim W$ ，有 [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例16.14 设 $T$ 为欧氏空间 $V$ 的一个变换，且对 $V$ 中任意向量 $\alpha,\beta$ 都有 — 明： $T$ 为对称变换. [《大学数学竞赛指导》 | 线性空间与线性变换]
- 例16.15 设 $T$ 是有限维线性空间 $V$ 的一个线性变换 — 任取 V 的一组基 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ ，并令 T 在这组基下的矩阵为 A，即 [《大学数学竞赛指导》 | 线性空间与线性变换]

---
*字符数: 9293 | 切片: zhidao_vol2_ch004_p2*
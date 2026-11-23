# 卡片: zhidao_vol1_ch005_p2
来源书名: 《大学数学竞赛指导》
章节: 常微分方程
卷/分册: vol1 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
\varphi(h) & = \iint_{\Sigma}^{}x(1 + z)dydz - yzdzdx + dxdy \\
 & = \iint_{\Sigma + S}^{}x(1 + z)dydz - yzdzdx + dxdy - \iint_{S}^{}x(1 + z)dydz - yzdzdx + dxdy \\
 & = - \iiint_{\Omega}^{}dxdydz - \iint_{S}^{}dxdy \\
 & = - \int_{0}^{h}dz\iint_{D(z)}^{}dxdy + \iint_{D_{xy}}^{}dxdy = - \int_{0}^{h}\pi f^{2}(z)dz + \pi f^{2}(h),
\end{aligned}
$$
- $$
\left\{ \begin{matrix}
\frac{d\varphi(h)}{dh} = - \pi f^{2}(h) + 2\pi f(h)\frac{df(h)}{dh} = \pi, \\
f(0) = 0,
\end{matrix} \right.\
$$
- $x(t) = e^{- t}\left( C_{1}\cos\sqrt{\frac{1}{5}}t + C_{2}\sin\sqrt{\frac{1}{5}}t \right).$

## 二级结论与解题套路
- 不妨设 $C_{1} > 0$ ，取 $t_{k} = - 2\sqrt{5}k\pi(k \in \mathbb{N})$ ，则 $x(t_{k}) = e^{2\sqrt{5}k\pi}C_{1} \rightarrow + \infty(k \rightarrow + \infty)$ ，此时， $t_{k} \rightarrow - \infty$ 。因此，由介值定理知，必存在 $t_{0}$ ，使 $x(t_{0}) = 1

## 典型例题一句话思路索引 (书名 | 章节)
- 例5.13 已知 $\Sigma$ 为 $yOz$ 面上经过原点的单调上升光滑曲线 $y = f(z)(0 \leq z \leq — 曲面 $\Sigma$ 的方程为 $x^{2} + y^{2} = f^{2}(z)$ , 作有向曲面 $S:z = h,x^{2} + y^{2} \leq f^{2}(z)$ , 法向量取 $z$ 轴负向, 设曲面 $\Sigma$ 和 $S$ 所围成的区域为 $\Omega$ , 则 [《大学数学竞赛指导》 | 常微分方程]
- 例5.14 设 $x(t)$ 是微分方程 $5x'' + 10x' + 6x = 0$ 的 — ，证明函数 $f(t) = \frac{x^{2}(t)}{1 + x^{4}(t)}(t \in \mathbb{R})$ 有最大值，并求它的最大值. [《大学数学竞赛指导》 | 常微分方程]

---
*字符数: 1998 | 切片: zhidao_vol1_ch005_p2*
chars=1934 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 常微分方程 | part=2/2
例5.13 已知 $\Sigma$ 为 $yOz$ 面上经过原点的单调上升光滑曲线 $y = f(z)(0 \leq z \leq h)$ 绕 $z$ 轴旋转一周所成的曲面，其法向量与 $z$ 轴正向夹角小于 $\frac{\pi}{2}$ ，现有稳定流动的密度为 1 的不可压缩的流体，其速度场为 $\mathbf{v} = x(1 + z)\mathbf{i} - yz\mathbf{j} + k$ ，设单位时间内流过曲面 $\Sigma$ 的液体的质量为 $\varphi(h)$ ，为使当 $h$ 增加时， $\varphi(h)$ 增加的速度恒为 $\pi$ ，问 $y = f(z)$ 应为什么曲线？

解 曲面 $\Sigma$ 的方程为 $x^{2} + y^{2} = f^{2}(z)$ , 作有向曲面 $S:z = h,x^{2} + y^{2} \leq f^{2}(z)$ , 法向量取 $z$ 轴负向, 设曲面 $\Sigma$ 和 $S$ 所围成的区域为 $\Omega$ , 则

$$\begin{aligned}
\varphi(h) & = \iint_{\Sigma}^{}x(1 + z)dydz - yzdzdx + dxdy \\
 & = \iint_{\Sigma + S}^{}x(1 + z)dydz - yzdzdx + dxdy - \iint_{S}^{}x(1 + z)dydz - yzdzdx + dxdy \\
 & = - \iiint_{\Omega}^{}dxdydz - \iint_{S}^{}dxdy \\
 & = - \int_{0}^{h}dz\iint_{D(z)}^{}dxdy + \iint_{D_{xy}}^{}dxdy = - \int_{0}^{h}\pi f^{2}(z)dz + \pi f^{2}(h),
\end{aligned}$$

其中区域 $D(z)$ 为 $z = z,x^{2} + y^{2} \leq f^{2}(z),D_{xy}:z = 0,x^{2} + y^{2} \leq f^{2}(h)$ ，则

$$\left\{ \begin{matrix}
\frac{d\varphi(h)}{dh} = - \pi f^{2}(h) + 2\pi f(h)\frac{df(h)}{dh} = \pi, \\
f(0) = 0,
\end{matrix} \right.\ $$

解得 $f(h) = \sqrt{e^{h} - 1}$ .

例5.14 设 $x(t)$ 是微分方程 $5x'' + 10x' + 6x = 0$ 的解，证明函数 $f(t) = \frac{x^{2}(t)}{1 + x^{4}(t)}(t \in \mathbb{R})$ 有最大值，并求它的最大值.

解 微分方程的通解为

$$x(t) = e^{- t}\left( C_{1}\cos\sqrt{\frac{1}{5}}t + C_{2}\sin\sqrt{\frac{1}{5}}t \right).$$

又，对任意的 $t \in \mathbb{R}$ ，恒有 $f(t) \leq \frac{1}{2}$ .

(1) 若 $x(t) \equiv 0$ ; 则 $f(t) \equiv 0$ , 于是 $\max f(t) \equiv 0$ .

(2) 若 $x(t) \neq 0$ , 则 $\max f(t) \leq \frac{1}{2}$ . 往证必存在 $t_{0}$ , 使 $x(t_{0}) = 1$ .

事实上，因为 $\lim_{t \rightarrow + \infty}x(t) = 0 < 1$ ，又 $x(t) \neq 0$ ，则 $C_{1},C_{2}$ 不全为0.

不妨设 $C_{1} > 0$ ，取 $t_{k} = - 2\sqrt{5}k\pi(k \in \mathbb{N})$ ，则 $x(t_{k}) = e^{2\sqrt{5}k\pi}C_{1} \rightarrow + \infty(k \rightarrow + \infty)$ ，此时， $t_{k} \rightarrow - \infty$ 。因此，由介值定理知，必存在 $t_{0}$ ，使 $x(t_{0}) = 1$ 。这样， $f(t_{0}) = \frac{1}{2}$ 。

所以，当 $x(t) \neq 0$ 时， $\max f(t) = \frac{1}{2}$
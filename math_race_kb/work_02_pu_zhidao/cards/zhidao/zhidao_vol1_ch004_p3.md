# 卡片: zhidao_vol1_ch004_p3
来源书名: 《大学数学竞赛指导》
章节: 曲线积分与曲面积分 第3讲
卷/分册: vol1 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId48.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
I = \frac{1}{2}\iint_{D}^{}(f_{xx}^{''} + f_{yy}^{''})dxdy - \frac{1}{2}\iint_{D}^{}(x^{2} + y^{2})(f_{xx}^{''} + f_{yy}^{''})dxdy \\
 = \frac{1}{2}\iint_{D}^{}(1 - x^{2} - y^{2})e^{- (x^{2} + y^{2})}dxdy = \frac{1}{2}\int_{0}^{2\pi}d\theta\int_{0}^{1}(1 - \rho^{2})e^{- \rho^{2}}\rho d\rho = \frac{\pi}{2e}.
\end{matrix}
$$
- $\frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} = 0,(x,y) \in D.$
- $\oint_{\partial D}^{}u\frac{\partial u}{\partial n}ds = \oint_{\partial D}^{}\left\lbrack u\frac{\partial u}{\partial x},u\frac{\partial u}{\partial y} \right\rbrack \cdot n^{0}ds = \iint_{D}^{}\left\lbrack u\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} \right) + \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma.$
- $\oint_{\partial D}^{}u\frac{\partial u}{\partial n}ds = \iint_{D}^{}\left\lbrack \left( \frac{\partial u}{\partial x} \right)^{2} + \left( \frac{\partial u}{\partial y} \right)^{2} \right\rbrack d\sigma.$
- $\oint_{\partial D}^{}u\frac{\partial u}{\partial n}ds = A\oint_{\partial D}^{}\frac{\partial u}{\partial n}ds = A\oint_{\partial D}^{}\left\lbrack \frac{\partial u}{\partial x},\frac{\partial u}{\partial y} \right\rbrack \cdot n^{0}ds = A\iint_{D}^{}\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} \right)d\sigma = 0.$
- $\frac{3\sqrt{2}}{8}\pi^{2} \leq \int_{c}^{}xds \leq \frac{\sqrt{2}}{2}\pi^{2}.$
- $I = \frac{\pi}{2}\int_{0}^{\pi}\sqrt{1 + \cos^{2}x}dx = \frac{\pi}{2}\int_{0}^{\pi}\sqrt{(\sqrt{2} - \sin x)(\sqrt{2} + \sin x)}dx.$
- $\frac{2}{\frac{1}{a} + \frac{1}{b}} \leq \sqrt{ab} \leq \frac{a + b}{2}$
- $\frac{\sqrt{2}}{2}(1 + \cos^{2}x) \leq \sqrt{(\sqrt{2} - \sin x)(\sqrt{2} + \sin x)} \leq \sqrt{2}.$
- $\frac{3\sqrt{2}}{4}\pi = \int_{0}^{\pi}\frac{\sqrt{2}}{2}(1 + \cos^{2}x)dx \leq \int_{0}^{\pi}\sqrt{1 + \cos^{2}x}dx \leq \int_{0}^{\pi}\sqrt{2}dx = \sqrt{2}\pi.$
- $\int_{0}^{\frac{\pi}{2}}f(\sin x)dx = \int_{0}^{\frac{\pi}{2}}f(\cos x)dx;$
- $\int_{0}^{\pi}xf(\sin x)dx = \frac{\pi}{2}\int_{0}^{\pi}f(\sin x)dx.$
- $I = \iint_{\Sigma}^{}\lbrack xf(xy) - 2x\rbrack dydz + \lbrack y^{2} - yf(xy)\rbrack dzdx + (z + 1)^{2}dxdy.$
- $$
\begin{matrix}
\frac{\partial P}{\partial x} = f(xy) + xyf'(xy) - 2,\quad\frac{\partial Q}{\partial y} = 2y - f(xy) - xyf'(xy), \\
\frac{\partial R}{\partial z} = 2(z + 1),
\end{matrix}
$$
- $$
\begin{aligned}
I_{0} & = \iint_{\Sigma + \Sigma_{1} + \Sigma_{2}}^{}Pdydz + Qdzdx + Rdxdy = \iiint_{\Omega}^{}\left( \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z} \right)dV \\
 & = \iiint_{\Omega}^{}(2y + 2z)dV,
\end{aligned}
$$
- $\iiint_{\Omega}^{}zdV = \int_{0}^{1}zdz\iint_{D_{z}:x^{2} + y^{2} \leq 1 + z^{2}}^{}d\sigma = \pi\int_{0}^{1}(z + z^{3})dz = \frac{3}{4}\pi,$
- $I_{1} = \iint_{\Sigma_{1}}^{}Pdydz + Qdzdx + Rdxdy = \iint_{\Sigma_{1}}^{}dxdy = - \iint_{D}^{}dxdy = - \pi,$
- $I_{2} = \iint_{\Sigma_{2}}^{}Pdydz + Qdzdx + Rdxdy = \iint_{\Sigma_{2}}^{}4dxdy = \iint_{D}^{}4dxdy = 8\pi,$
- $dS = a^{2}\sin\varphi d\varphi d\theta,\quad 0 \leq \theta \leq 2\pi,\quad 0 \leq \varphi \leq \pi.$
- $$
\begin{matrix}
I = \iint_{\Sigma}^{}\frac{dS}{\rho} = \iint_{D}^{}\frac{a^{2}\sin\varphi d\varphi d\theta}{\sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}} = a^{2}\int_{0}^{2\pi}d\theta\int_{0}^{\pi}\frac{\sin\varphi}{\sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}}d\varphi \\
 = 2\pi a^{2}\int_{0}^{\pi}\frac{\sin\varphi}{\sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}}d\varphi = \frac{2\pi a^{2}}{r_{0}}\left. \ \sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}} \right|_{0}^{\pi}. \\
 = 2\pi a^{2}\int_{0}^{\pi}\frac{\sin\varphi}{\sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}}d\varphi = \frac{2\pi a}{r_{0}}\left. \ \sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}} \right|_{0}^{\pi}. \\
 = \frac{2\pi a}{r_{0}}(a + r_{0} - |a - r_{0}|) = \left\{ \begin{matrix}
4\pi a, & r_{0} \leq a, \\
\frac{4\pi a^{2}}{r_{0}}, & r_{0} > a.
\end{matrix} \right.\ 
\end{matrix}
$$

## 二级结论与解题套路
- 证 先将对弧长的曲线积分化为定积分： $I = \int_{C}^{}xds = \int_{0}^{\pi}x\sqrt{1 + \cos^{2}x}dx$ ，则由定积分的性质，得
- 注 定积分的性质：设 $f(x)$ 在闭区间 $\lbrack 0,1\rbrack$ 上连续，则
- 当 $M_{0} \neq (0,0,0)$ 时，令 $r_{0} = \sqrt{x_{0}^{2} + y_{0}^{2} + z_{0}^{2}}$ ， $\varphi$ 为 $OP$ 与 $OM_{0}$ 的夹角，其中 $P(x,y,z)$ 为球面上的一点，则由余弦定理知 $\rho = \sqrt{a^{2} - 2ar_{0}\cos\varphi + r_{0}^{2}}$ . 由对称性，不妨设 $M_{0}$ 在 $O
- ## 解 方法1
- 注（1）将区间 $\lbrack 0,2\rbrack$ 分成 $n$ 等份，得 $n$ 个小区间 $\left\lbrack 0,\frac{2}{n} \right\rbrack$ ， $\left\lbrack \frac{2}{n},\frac{4}{n} \right\rbrack,\ldots,\left\lbrack \frac{2n - 2}{n},\frac{2n}{n} \right\rbrack$ ，依次取每个小区
- (3) 用定积分求特殊和式的极限要注意积分区间与被积函数的选取，例如
- 方法2 记 $I_{n} = \frac{1}{n + 1} + \frac{1}{n + 3} + \ldots + \frac{1}{n + (2n + 1)}$ ，则
- 由夹逼定理知， $\lim_{n \rightarrow \infty}I_{n} = \frac{1}{2}\ln 3.$
- ## 方法3 因为
- 上式右端 $= \frac{1}{2}\int_{- 1}^{2n + 1}\frac{1}{n + x}dx = \frac{1}{2}\ln\frac{3n + 1}{n - 1} \rightarrow \frac{1}{2}\ln 3,\quad n \rightarrow \infty,$ 由夹逼定理知， $\lim_{n \rightarrow \infty}I_{n} = \frac{1}{2}\ln 3.$
- 方法 4 因为 $1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} - \ln n = C + o(1)$ ，其中 C 为欧拉常数，所以，
- 由夹逼定理知， $\lim_{n \rightarrow \infty}I_{n} = \frac{1}{2}\ln 3.$
- 注 除了用定积分解决这种和式极限外,其他常见办法包括构造有限的不等式并使用夹逼定理或者使用欧拉常数公式:
- 证 方法 1 （1）依题意，不妨设 $\lim y_{n} = 3a$ ，则

## 典型例题一句话思路索引 (书名 | 章节)
- 例3.13 设函数 $u(x,y)$ 在有界闭区域 $D$ 上有二阶连续偏导数，且满足 — 明： $u(x,y) = A,(x,y) \in D.$ [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.14 设曲线 $C:y = \sin x,0 \leq x \leq \pi$ ， — 明： [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.15 已知点 $A(1,0,0)$ 与点 $B(1,1,1),\Sigma$ 是由直线 $AB$ 绕 $Oz$ 轴旋转一周而成的旋转曲面介于平面 $z = 0$ 与 $z = 1$ 之间部分的外侧，函数 $f(u)$ 在$( - \infty, + \infty)$ 内具有连续导数,计算曲面积分 — 直线 $AB$ 的方程为 $\frac{x - 1}{0} = \frac{y}{1} = \frac{z}{1}$ , 直线 $AB:\left\{ \begin{matrix} [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例3.16 设曲面 $\Sigma$ 为球面 $x^{2} + y^{2} + z^{2} = a^{2}$ , $M_{0}(x_{0},y_{0},z_{0})$ 是空间中任意一点, 计算曲面积分 $\iint_{\Sigma}^{}\frac{dS}{\rho}$ , 其中, $\rho = \sqrt{(x - x_{0})^{2} + (y - y_{0})^{2} + (z - z_{0})^{2}}$ — 当 $M_{0} = (0,0,0)$ 时， $\rho = a,I = \frac{1}{a}\iint_{\Sigma}^{}dS = 4\pi a.$ [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例4.1 计算 $\lim_{n \rightarrow \infty}\left( \frac{1}{n + 1} + \frac{1}{n + 3} + \ldots + \frac{1}{n + (2n + 1)} \right) — 方法1 [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]
- 例 4.2 (1) 设 $y_{n} = x_{n - 1} + 2x_{n}(n = 2,3,\cdots)$ ，试证：当数列 $\{ y_{n}\}$ 收敛时， $\{ x_{n}\}$ 也收敛 — 当数列 $\{ y_{n}\}$ 收敛时， $\{ x_{n}\}$ 也收敛. [《大学数学竞赛指导》 | 曲线积分与曲面积分 第3讲]

---
*字符数: 11714 | 切片: zhidao_vol1_ch004_p3*
# 卡片: zhidao_vol1_ch007_p5
来源书名: 《大学数学竞赛指导》
章节: 数学分析
卷/分册: vol1 | 片段: _p5
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId90.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
\int_{0}^{\pi}d\varphi\int_{0}^{2\pi}r^{2}\sin\varphi\left( \frac{\partial u}{\partial x}\cos\theta\sin\varphi + \frac{\partial u}{\partial y}\sin\theta\sin\varphi + \frac{\partial u}{\partial z}\cos\varphi \right)d\theta \\
 = \int_{0}^{\pi}d\varphi\int_{0}^{2\pi}\left( \frac{\partial u}{\partial x}\frac{\partial(y,z)}{\partial(\varphi,\theta)} + \frac{\partial u}{\partial y}\frac{\partial(z,x)}{\partial(\varphi,\theta)} + \frac{\partial u}{\partial z}\frac{\partial(x,y)}{\partial(\varphi,\theta)} \right)d\theta \\
 = \iint_{\Gamma_{r}}^{}\frac{\partial u}{\partial x}dydz + \frac{\partial u}{\partial y}dzdx + \frac{\partial u}{\partial z}dxdy \\
 = \iiint_{x^{2} + y^{2} + z^{2} \leq r^{2}}^{}\left( \frac{\partial^{2}u}{\partial x^{2}} + \frac{\partial^{2}u}{\partial y^{2}} + \frac{\partial^{2}u}{\partial z^{2}} \right)dxdydz = 0,
\end{matrix}
$$
- $c = \frac{f(r)}{r^{2}} = \frac{1}{r^{2}}\iint_{\Gamma_{r}}^{}u(x,y,z)dS = \frac{1}{r^{2}}\int_{0}^{2\pi}d\theta\int_{0}^{\pi}ur^{2}\sin\varphi d\varphi = \int_{0}^{2\pi}d\theta\int_{0}^{\pi}u\sin\varphi d\varphi,$
- $u(x_{0},y_{0},z_{0}) = \frac{1}{4\pi}\iint_{S}^{}\left( u\frac{\mathbf{r} \cdot \mathbf{n}}{r^{3}} + \frac{1}{r}\frac{\partial u}{\partial n} \right)du,$
- $$
I(t) = \int_{0}^{\infty}e^{- tx}\frac{\sin x}{x}dx,t > 0,f(x,t) = \left\{ \begin{matrix}
e^{- tx}\frac{\sin x}{x}, & x \neq 0 \\
e^{- t}, & x = 0
\end{matrix}, \right.\
$$
- $I(0) = \lim_{t \rightarrow 0}\int_{0}^{\infty}f(x,t)dx,$
- $I'(t) = - \int_{0}^{\infty}e^{- tx}\sin xdx = a(t),$
- $$
\begin{aligned}
a(t) & = e^{- tx}\cos x\left|_{0}^{\infty} - \int_{0}^{\infty}\cos x( - t)e^{- tx}dx \right.\  = - 1 + t\int_{0}^{\infty}\cos xe^{- tx}dx \\
 & = - 1 + t\sin xe^{- tx}\left|_{0}^{\infty} + t^{2}\int_{0}^{\infty}\sin xe^{- tx}dx \right.\  = - 1 - t^{2}a(t),
\end{aligned}
$$
- $a(t) = I'(t) = - \frac{1}{1 + t^{2}},\quad I(t) = - \arctan t + c,$
- $I(t) = - \arctan t + c.$
- $\mid I(t) \mid \leq \int_{0}^{\infty}e^{- tx}dx = \frac{1}{t} \rightarrow 0,\quad t \rightarrow \infty,$
- $I(0) = \frac{\pi}{2} = \int_{0}^{\infty}\frac{\sin x}{x}dx.$
- $\sin^{2n + 1}x = \sum_{k = 1}^{n + 1}d_{k}\sin(2k - 1)x,$
- $\int_{0}^{\infty}\frac{\sin\alpha x}{x}dx = \frac{\pi}{2},$
- $\int_{0}^{\infty}\frac{\sin^{2n + 1}x}{x}dx = \frac{\pi}{2}\sum_{k = 1}^{n + 1}d_{k}.$
- $\sin^{2n - 1}x = \sum_{k = 1}^{n}c_{k}\sin(2k - 1)x,$
- $$
\begin{aligned}
\sin^{2n + 1}x & = \sum_{k = 1}^{n}c_{k}\sin(2k - 1)x \cdot \frac{1 - \cos 2x}{2} \\
 & = \frac{1}{2}\sum_{k = 1}^{n}c_{k}\sin(2k - 1)x - \frac{1}{2}\sum_{k = 1}^{n}c_{k}\sin(2k - 1)x \cdot \cos x \\
 & = \frac{1}{2}\sum_{k = 1}^{n}c_{k}\sin(2k - 1)x - \frac{1}{4}\sum_{k = 1}^{n}c_{k}\sin(2k + 1)x - \frac{1}{4}\sum_{k = 1}^{n}c_{k}\sin(2k - 3)x \\
 & = \frac{1}{2}\sum_{k = 1}^{n}c_{k}\sin(2k - 1)x - \frac{1}{4}\sum_{k = 2}^{n + 1}c_{k - 1}\sin(2k - 1)x \\
 & - \frac{1}{4}\sum_{k = 0}^{n - 1}c_{k + 1}\sin(2k - 1)x \\
 & = \left( \frac{3}{4}c_{1} - \frac{1}{4}c_{2} \right)\sin x + \sum_{k = 2}^{n - 1}\left( \frac{1}{2}c_{k} - \frac{1}{4}c_{k - 1} - \frac{1}{4}c_{k + 1} \right)\sin(2k - 1)x \\
 & + \left( \frac{1}{2}c_{n} - \frac{1}{4}c_{n - 1} \right)\sin(2n - 1)x - \frac{1}{4}c_{n}\sin(2n + 1)x,
\end{aligned}
$$
- $d_{1} = \frac{1}{2}c_{1} - \frac{1}{4}c_{1} - \frac{1}{4}c_{2} + \frac{1}{2}c_{1},$
- $d_{k} = \frac{1}{2}c_{k} - \frac{1}{4}c_{k - 1} - \frac{1}{4}c_{k + 1},\quad k = 2,3,\ldots,n - 1,$
- $d_{n} = \frac{1}{2}c_{n} - \frac{1}{4}c_{n - 1},$
- $d_{n + 1} = - \frac{1}{4}c_{n}.$

## 二级结论与解题套路
- 注 许多文献中将满足拉普拉斯方程的函数称为调和函数, 将此题的结论称为平均值定理. 利用平均值定理可以证明: 闭区域上非常值的调和函数不可能在区域的内部达到最大值. 此题的结论是下面结果的特例. 若函数 $u(x,y,z)$ 是在由光滑曲面 $S$ 所包围着的有界闭区域 $V$ 内的调和函数, $(x_{0},y_{0},z_{0})$ 是区域的内点, 则
- 又由一致收敛的性质有
- 解 方法1 令 $P(x,y) = e^{\frac{- x^{2} + y^{2}}{2}}\cos(xy),Q(x,y) = - e^{\frac{- x^{2} + y^{2}}{2}}\sin(xy)$ ，
- 方法2 $\int_{0}^{\infty}\sin x^{2}dx = \frac{1}{2}\int_{0}^{\infty}\frac{\sin u}{\sqrt{u}}du$ ，由狄利克雷判别法知此广义积分存在.由
- 注 关于某些特殊积分值的求法,利用含参变量广义积分或结合复变函数的有关知识和格林公式常常是比较有效的方法.

## 典型例题一句话思路索引 (书名 | 章节)
- 例8.10 求积分 $\int_{0}^{\infty}\frac{\sin x}{x}dx$ 的值 — 记 [《大学数学竞赛指导》 | 数学分析]
- 例8.11 求积分 $\int_{0}^{\infty}\frac{\sin^{2n + 1}x}{x}dx$ ，其中 $n$ 为自然数（已知 $\int_{0}^{\infty}\frac{\sin x}{x}dx = \frac{\pi}{2}$ — 不难用归纳法证明,对于任意的自然数 n,有如下表达式 [《大学数学竞赛指导》 | 数学分析]
- 例8.12 求积分 $\int_{0}^{\infty}\sin x^{2}dx$ 的值 — 方法1 令 $P(x,y) = e^{\frac{- x^{2} + y^{2}}{2}}\cos(xy),Q(x,y) = - e^{\frac{- x^{2} + y^{2}}{2}}\sin(xy)$ ， [《大学数学竞赛指导》 | 数学分析]
- 例8.13 讨论积分 $\int_{0}^{\infty}x^{\alpha}\sin x^{\beta}dx$ 的收敛性 — 设 $I = \int_{0}^{\infty}x^{\alpha}\sin x^{\beta}dx,\beta = 0$ 时， $I = \int_{0}^{\infty}x^{\alpha}\sin 1\ dx = \int_{0}^{1}x^{\alpha}\sin 1\ dx + \int_ [《大学数学竞赛指导》 | 数学分析]
- 例 8.14 计算积分 $\iiint_{V}^{}|x + y + 2z| \cdot |4x + 4y - z|dxdydz$ ，其中 $V:x^{2} + y^{2} + \frac{z^{2}}{4^{2}} \leq 1 — 作变换： [《大学数学竞赛指导》 | 数学分析]
- 例8.15 研究如下广义积分 — 明：(1) $\Gamma(\alpha + 1) = \Gamma(\alpha),\Gamma(n) = n!$ ; [《大学数学竞赛指导》 | 数学分析]

---
*字符数: 11764 | 切片: zhidao_vol1_ch007_p5*
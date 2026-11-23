# 卡片: puheping_vol3_ch001_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId33.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\int_{\frac{1}{e}}^{1}|f(x)|dx = \int_{\frac{1}{e}}^{1}x^{2}(1 + \ln x)dx = \frac{1}{3}x^{3}\left( \frac{2}{3} + \ln x \right)|_{\frac{1}{e}}^{1} = \frac{2}{9} + \frac{1}{9e^{3}}$
- $$
\begin{matrix}
f(1) = f(0) + f'(0) + \frac{f^{''}(0)}{2!} + \frac{f^{'''}(\xi_{1})}{3!} \\
f( - 1) = f(0) - f'(0) + \frac{f^{''}(0)}{2!} - \frac{f^{'''}(\xi_{2})}{3!}
\end{matrix}
$$
- $f(1) - f( - 1) = 2f'(0) + \frac{1}{6}\left\lbrack f^{'''}\left( \xi_{1} \right) + f^{'''}\left( \xi_{2} \right) \right\rbrack$
- $\frac{f^{'''}(\xi)}{6} = \frac{f(1) - f( - 1)}{2} - f'(0)$
- $y = \frac{h}{2}\left\lbrack \left( \frac{x}{h} \right)^{1 - \frac{a}{b}} - \left( \frac{x}{h} \right)^{1 + \frac{a}{b}} \right\rbrack,\quad 0 \leq x \leq h.$
- $I_{1} = \iint_{S}^{}\frac{x}{x - x_{0}}dydz = \iint_{S}^{}\left( 1 + \frac{x_{0}}{x - x_{0}} \right)dydz = \iint_{S}^{}\frac{x_{0}dydz}{x - x_{0}}$
- $I_{1} = x_{0}\iint_{\Sigma}^{}\frac{dydz}{x} = 8x_{0}\iint_{\Sigma_{1}}^{}\frac{dydz}{x} = \frac{8x_{0}}{a}\iint_{D}^{}\frac{dydz}{\sqrt{1 - \frac{y^{2}}{b^{2}} - \frac{z^{2}}{c^{2}}}}$
- $I_{2} = \iint_{\Sigma}^{}\frac{y_{0}dzdx}{y} = \frac{4y_{0}ca\pi}{b},\quad I_{3} = \iint_{\Sigma}^{}\frac{z_{0}dxdy}{z} = \frac{4z_{0}ab\pi}{c}$
- $I = I_{1} + I_{2} + I_{3} = \frac{4\pi}{abc}(x_{0}a^{2}b^{2} + y_{0}b^{2}c^{2} + z_{0}c^{2}a^{2})$
- $\int_{0}^{1}\varphi(u)du = \int_{1}^{2}\varphi(u)du = \ldots = \int_{n - 1}^{n}\varphi(u)du = 0$
- $$
\begin{aligned}
a_{n} & = \int_{0}^{1}f(x)F'(nx)dx = \frac{1}{n}\int_{0}^{1}f(x)dF(nx) = \frac{1}{n}f(x)F(nx)|_{0}^{1} - \frac{1}{n}\int_{0}^{1}f'(x)F(nx)dx \\
 & = \frac{1}{n}f(1)F(n) - \frac{1}{n}f(0)F(0) - \frac{1}{n}\int_{0}^{1}f'(x)F(nx)dx = - \frac{1}{n}\int_{0}^{1}f'(x)F(nx)dx
\end{aligned}
$$
- $\mid a_{n} \mid \leq \frac{1}{n}\int_{0}^{1} \mid f'(x)F(nx) \mid dx \leq \frac{1}{n}M_{1}M_{2},a_{n}^{2} \leq \frac{1}{n^{2}}M_{1}^{2}M_{2}^{2}$
- $k_{0}\mathbf{\alpha} + k_{1}\mathbf{A\alpha} + \ldots k_{n}\mathbf{A}^{n}\mathbf{\alpha} = 0$
- $f'(x)\left\lbrack f^{2}(x) + 1 \right\rbrack = \left\lbrack f^{2}(x) + 1 \right\rbrack^{2} \Rightarrow \frac{f'(x)}{1 + f^{2}(x)} = 1$
- $2\sqrt[n]{\frac{\pi}{2(n + 1)}} \leq x_{n} \leq 2\sqrt[n]{\frac{\pi}{2}}$
- $S = \int_{0}^{2\pi}2\pi(R + r\cos t)rdt = 4\pi^{2}Rr$
- $S\left( \frac{3}{2} \right) = S\left( 2 - \frac{1}{2} \right) = S\left( - \frac{1}{2} \right) = f\left( - \frac{1}{2} \right) = - f\left( \frac{1}{2} \right)$
- $$
\mathbf{AP} = (\mathbf{Ax},\mathbf{A}^{2}\mathbf{x},\mathbf{A}^{3}\mathbf{x}) = (\mathbf{Ax},\mathbf{A}^{2}\mathbf{x},3\mathbf{Ax} - 2\mathbf{A}^{2}\mathbf{x}) = (\mathbf{x},\mathbf{Ax},\mathbf{A}^{2}\mathbf{x})\begin{pmatrix}
0 & 0 & 0 \\
1 & 0 & 3 \\
0 & 1 & - 2
\end{pmatrix} = \mathbf{PB}
$$
- $$
|\lambda I - B| = \left| \begin{matrix}
\lambda & 0 & 0 \\
 - 1 & \lambda & - 3 \\
0 & - 1 & \lambda + 2
\end{matrix} \right| = \lambda(\lambda - 1)(\lambda + 3)
$$
- $\int_{1}^{n}\ln^{p}xdx = \sum_{k = 2}^{n}{\int_{k - 1}^{k}\ln^{p}}xdx \leq \sum_{k = 1}^{n}\ln^{p}k \leq \sum_{k = 1}^{n}{\int_{k}^{k + 1}\ln^{p}}xdx = \int_{1}^{n + 1}\ln^{p}xdx$

## 二级结论与解题套路
- 由导数的达布定理知道存在 $\xi \in (\xi_{1},\xi_{2})$ 使得 $f'''(\xi) = \frac{1}{2}(f'''(\xi_{1}) + f'''(\xi_{2}))$ ，因此
- 4.  由 $S(x)$ 的形式可知, 这里对 $f(x)$ 作的是奇延拓, 先将 $f(x)$ 延拓为 $\lbrack - 1,1)$ 上的奇函数, 再将 $f(x)$ 延拓为以 2 为周期的函数. 由狄利克雷收敛定理, 知

## 典型例题一句话思路索引 (书名 | 章节)
- 例 6 完全相同，得渡船的轨迹曲线方程为 — $S$ 关于平面 $x = x_{0}$ 对称，由对称性得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 C 模拟试题（十套）]

---
*字符数: 11748 | 切片: puheping_vol3_ch001_p3*
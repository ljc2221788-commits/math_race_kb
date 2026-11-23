# 卡片: puheping_vol3_ch001_p9
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 C 模拟试题（十套）
卷/分册: vol3 | 片段: _p9
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId63.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\varphi\left( \frac{1}{2} \right) = \left( \frac{1}{2} \right)^{\frac{1}{2}}\left( 1 - \frac{1}{2} \right)^{1 - \frac{1}{2}} = \frac{1}{2}$
- $\frac{\partial^{2}f}{\partial u^{2}} + \frac{\partial^{2}f}{\partial v^{2}} = \frac{\partial^{2}g}{\partial u\partial v} - \frac{\partial^{2}g}{\partial u\partial v} = 0$
- $\frac{\partial^{2}g}{\partial u^{2}} + \frac{\partial^{2}g}{\partial v^{2}} = 0,\frac{\partial w}{\partial u} = \frac{\partial w}{\partial x} \cdot \frac{\partial x}{\partial u} + \frac{\partial w}{\partial y} \cdot \frac{\partial y}{\partial u}$
- $$
\begin{matrix}
\frac{\partial^{2}w}{\partial u^{2}} = \left( \frac{\partial^{2}w}{\partial x^{2}} \cdot \frac{\partial x}{\partial u} + \frac{\partial^{2}w}{\partial x\partial y} \cdot \frac{\partial y}{\partial u} \right)\frac{\partial x}{\partial u} + \frac{\partial w}{\partial x} \cdot \frac{\partial^{2}x}{\partial u^{2}} + \left( \frac{\partial^{2}w}{\partial x\partial y} \cdot \frac{\partial x}{\partial u} + \frac{\partial^{2}w}{\partial y^{2}} \cdot \frac{\partial y}{\partial u} \right)\frac{\partial y}{\partial u} + \frac{\partial w}{\partial y} \cdot \frac{\partial^{2}y}{\partial u^{2}} \\
 = \frac{\partial^{2}w}{\partial x^{2}}\left( \frac{\partial x}{\partial u} \right)^{2} + 2\frac{\partial^{2}w}{\partial x\partial y} \cdot \frac{\partial x}{\partial u} \cdot \frac{\partial y}{\partial u} + \frac{\partial^{2}w}{\partial y^{2}}\left( \frac{\partial y}{\partial u} \right)^{2} + \frac{\partial w}{\partial x} \cdot \frac{\partial^{2}x}{\partial u^{2}} + \frac{\partial w}{\partial y} \cdot \frac{\partial^{2}y}{\partial u^{2}}
\end{matrix}
$$
- $\frac{\partial^{2}w}{\partial v^{2}} = \frac{\partial^{2}w}{\partial x^{2}}\left( \frac{\partial x}{\partial v} \right)^{2} + 2\frac{\partial^{2}w}{\partial x\partial y} \cdot \frac{\partial x}{\partial v} \cdot \frac{\partial y}{\partial v} + \frac{\partial^{2}w}{\partial y^{2}}\left( \frac{\partial y}{\partial v} \right)^{2} + \frac{\partial w}{\partial x} \cdot \frac{\partial^{2}x}{\partial v^{2}} + \frac{\partial w}{\partial y} \cdot \frac{\partial^{2}y}{\partial v^{2}}$
- $$
\begin{aligned}
S' & = \iint_{S'}^{}dudv = \iint_{S}^{}\left| \frac{\partial(u,v)}{\partial(x,y)} \right|dxdy = \iint_{S}^{}\frac{3}{2}\left( \frac{y}{x} \right)^{\frac{3}{2}}dxdy \\
 & = \frac{3}{2}\int_{a}^{a + h}x^{- \frac{3}{2}}dx\int_{b}^{b + h}y^{\frac{3}{2}}dy = \frac{6}{5}\left( \frac{1}{\sqrt{a}} - \frac{1}{\sqrt{a + h}} \right)\left( \sqrt{(b + h)^{5}} - \sqrt{b^{5}} \right) \\
 & \quad\frac{S'}{S} = \frac{6}{5h^{2}}\left( \frac{1}{\sqrt{a}} - \frac{1}{\sqrt{a + h}} \right)\left( \sqrt{(b + h)^{5}} - \sqrt{b^{5}} \right) \\
 & \quad\lim_{h \rightarrow 0}\frac{1}{h}\left( \frac{1}{\sqrt{a}} - \frac{1}{\sqrt{a + h}} \right) = \lim_{h \rightarrow 0}\frac{1}{2}(a + h)^{- \frac{3}{2}} = \frac{1}{2}a^{- \frac{3}{2}} \\
 & \quad\lim_{h \rightarrow 0}\frac{1}{h}\left( \sqrt{(b + h)^{5}} - \sqrt{b^{5}} \right) = \lim_{h \rightarrow 0}\frac{5}{2}\sqrt{(b + h)^{3}} = \frac{5}{2}b^{\frac{3}{2}} \\
 & \quad\lim_{h \rightarrow 0}\frac{S'}{S} = \frac{6}{5} \cdot \frac{1}{2}a^{- \frac{3}{2}} \cdot \frac{5}{2}b^{\frac{3}{2}} = \frac{3}{2}\left( \frac{b}{a} \right)^{\frac{3}{2}}
\end{aligned}
$$
- $I = \int_{0}^{1}\rho d\rho\int_{0}^{2\pi}\left( \rho\cos\varphi \cdot \frac{\partial f}{\partial x} + \rho\sin\varphi \cdot \frac{\partial f}{\partial y} \right)d\varphi = \int_{0}^{1}\rho d\rho\int_{x^{2} + y^{2} = \rho^{2}}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right)$
- $\rho\cos\varphi d\varphi = dy,\rho\sin\varphi d\varphi = - dx$
- $I = \int_{0}^{1}\rho d\rho\int_{L_{\rho}}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right)$
- $$
\begin{aligned}
 & \int_{L_{\rho}}^{}\left( \frac{\partial f}{\partial x}dy - \frac{\partial f}{\partial y}dx \right) = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}\left( \frac{\partial^{2}f}{\partial x^{2}} + \frac{\partial^{2}f}{\partial y^{2}} \right)dxdy = \iint_{x^{2} + y^{2} \leq \rho^{2}}^{}|y + \sqrt{3}x|dxdy \\
 & = = = \int_{- \frac{\pi}{3}}^{\frac{2\pi}{3}}d\theta\int_{0}^{\rho}(r\sin\theta + \sqrt{3}r\cos\theta)rdr - \int_{\frac{2\pi}{3}}^{\frac{5\pi}{3}}d\theta\int_{0}^{\rho}(r\sin\theta + \sqrt{3}r\cos\theta)rdr \\
 & = \frac{8}{3}\rho^{3}
\end{aligned}
$$
- $I = \int_{0}^{1}\frac{8}{3}\rho^{4}d\rho = \frac{8}{15}$
- $$
\left\{ \begin{matrix}
A\mathbf{\alpha} = (\mathbf{\alpha}\mathbf{\beta}^{T} + \mathbf{\beta}\mathbf{\alpha}^{T})\mathbf{\alpha} = \mathbf{\beta} \\
A\mathbf{\beta} = (\mathbf{\alpha}\mathbf{\beta}^{T} + \mathbf{\beta}\mathbf{\alpha}^{T})\mathbf{\beta} = \mathbf{\alpha}
\end{matrix} \Rightarrow \left\{ \begin{matrix}
A(\mathbf{\alpha} + \mathbf{\beta}) = 1 \cdot (\mathbf{\alpha} + \mathbf{\beta}) \\
A(\mathbf{\alpha} - \mathbf{\beta}) = - 1 \cdot (\mathbf{\alpha} - \mathbf{\beta})
\end{matrix} \right.\  \right.\
$$
- $$
f(x) = \left\{ \begin{matrix}
(n - 1)\sin\pi x, & x \in (n - \delta,n) \\
n\sin\pi x, & x \in \lbrack n,n + \delta)
\end{matrix} \right.\
$$
- $$
f'(x) = \left\{ \begin{matrix}
(n - 1)\pi\cos\pi x, & x \in (n - \delta,n) \\
n\pi\cos\pi x, & x \in (n,n + \delta)
\end{matrix} \right.\
$$
- $$
\begin{matrix}
f_{-}'(n) = \lim_{x \rightarrow n^{-}}(n - 1)\pi\cos\pi x = ( - 1)^{n}(n - 1)\pi \\
f_{+}'(n) = \lim_{x \rightarrow n^{+}}n\pi\cos\pi x = ( - 1)^{n}n\pi
\end{matrix}
$$
- $$
\begin{aligned}
\lim_{t \rightarrow 0}\frac{1}{t}\ln I(t) & = \lim_{t \rightarrow 0}\frac{1}{t}\ln\left( \frac{b^{t + 1} - a^{t + 1}}{(1 + t)(b - a)} \right) = \lim_{t \rightarrow 0}\frac{1}{t}\ln\left( \frac{b^{t + 1} - a^{t + 1}}{(1 + t)(b - a)} - 1 + 1 \right) \\
 & = \lim_{t \rightarrow 0}\frac{1}{t}\left( \frac{b^{t + 1} - a^{t + 1}}{(1 + t)(b - a)} - 1 \right) = \lim_{t \rightarrow 0}\frac{b^{t + 1} - a^{t + 1} - (1 + t)(b - a)}{t(b - a)} \\
 & = \lim_{t \rightarrow 0}\frac{b^{t + 1}\ln b - a^{t + 1}\ln a - (b - a)}{b - a} = \frac{b\ln b - a\ln a}{b - a} - 1
\end{aligned}
$$
- $$
3.y = f(x) = \lim_{a \rightarrow + \infty}\frac{x}{1 + x^{2} - e^{ax}} = \left\{ \begin{matrix}
\frac{x}{1 + x^{2}}, & x < 0 \\
0, & x \geq 0
\end{matrix}. \right.\
$$
- $S = \int_{- 1}^{0}\left( \frac{1}{2}x - \frac{x}{1 + x^{2}} \right)dx + \frac{1}{4} = \left. \ \left( \frac{1}{4}x^{2} - \frac{1}{2}\ln|1 + x^{2}| \right) \right|_{- 1}^{0} + \frac{1}{4} = \frac{1}{2}\ln 2$
- $g'(x) = - \frac{1}{x^{2}}\int_{0}^{x}\tan^{6}udu + \frac{1}{x}\tan^{6}x,\quad f'(x) = \sin(1 - \cos x)^{2} \cdot \sin x,$
- $$
\begin{aligned}
\lim_{x \rightarrow 0}\frac{f(x)}{g(x)} & = \lim_{x \rightarrow 0}\frac{\sin(1 - \cos x)^{2} \cdot \sin x}{- \frac{1}{x^{2}}\int_{0}^{x}\tan^{6}udu + \frac{1}{x}\tan^{6}x} = \lim_{x \rightarrow 0}\frac{x^{2}\sin(1 - \cos x)^{2} \cdot \sin x}{- \int_{0}^{x}\tan^{6}udu + x\tan^{6}x} \\
 & = \lim_{x \rightarrow 0}\frac{\frac{1}{4}x^{7}}{- \int_{0}^{x}\tan^{6}udu + x\tan^{6}x} = \lim_{x \rightarrow 0}\frac{7x^{6}}{24x\tan^{5}x\sec^{2}x} = \frac{7}{24}
\end{aligned}
$$

## 二级结论与解题套路
- 根据连续函数的介值定理，对 $\frac{1}{2} \leq r < 1$ ，方程 $\varphi(x) = r$ 在区间 $\left( 0,\frac{1}{2} \right)$ 与 $\left\lbrack \frac{1}{2},1 \right)$ 上各有一个根，所以在 $(0,1)$ 内有且仅有两个根.
- 由条件 $\frac{\partial x}{\partial u} = \frac{\partial y}{\partial v},\frac{\partial x}{\partial v} = - \frac{\partial y}{\partial u},\frac{\partial^{2}w}{\partial x^{2}} + \frac{\partial^{2}w}{\partial y^{2}} = 0$ 及已证结论： $

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11703 | 切片: puheping_vol3_ch001_p9*
# 卡片: puheping_vol1_ch005_p3
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第4章 多元函数微分学
卷/分册: vol1 | 片段: _p3
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId113.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $z <_{v}^{u}\bigotimes_{y}^{x}\bigotimes_{\theta}^{r}$
- $$
\begin{aligned}
\frac{\partial z}{\partial r} & = \frac{\partial z}{\partial x} \cdot \frac{\partial x}{\partial r} + \frac{\partial z}{\partial y} \cdot \frac{\partial y}{\partial r} = \left( \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial x} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial x} \right)\frac{\partial x}{\partial r} + \left( \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial y} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial y} \right)\frac{\partial y}{\partial r} \\
 & = 2(x\cos\theta - y\sin\theta)\frac{\partial z}{\partial u} - \sin xy \cdot (y\cos\theta + x\sin\theta)\frac{\partial z}{\partial v} \\
\frac{\partial z}{\partial\theta} & = \frac{\partial z}{\partial x} \cdot \frac{\partial x}{\partial\theta} + \frac{\partial z}{\partial y} \cdot \frac{\partial y}{\partial\theta} = \left( \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial x} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial x} \right)\frac{\partial x}{\partial\theta} + \left( \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial y} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial y} \right)\frac{\partial y}{\partial\theta} \\
 & = - 2r(x\sin\theta + y\cos\theta)\frac{\partial z}{\partial u} + r\sin xy \cdot (y\sin\theta - x\cos\theta)\frac{\partial z}{\partial v}
\end{aligned}
$$
- $\frac{\partial z}{\partial r} = \frac{\partial z}{\partial u} \cdot \frac{\partial u}{\partial r} + \frac{\partial z}{\partial v} \cdot \frac{\partial v}{\partial r} = \frac{\partial z}{\partial u} \cdot \left( \frac{\partial u}{\partial x} \cdot \frac{\partial x}{\partial r} + \frac{\partial u}{\partial y} \cdot \frac{\partial y}{\partial r} \right) + \frac{\partial z}{\partial v} \cdot \left( \frac{\partial v}{\partial x} \cdot \frac{\partial x}{\partial r} + \frac{\partial v}{\partial y} \cdot \frac{\partial y}{\partial r} \right).$
- $f_{x} = tx,f_{y} = ty,f_{z} = tz$
- $$
\begin{aligned}
\frac{\partial u}{\partial\theta} & = f_{x} \cdot r( - \sin\theta)\sin\varphi + f_{y} \cdot r\cos\theta\sin\varphi \\
 & = txr( - \sin\theta)\sin\varphi + tyr\cos\theta\sin\varphi = t( - xy + xy) = 0 \\
\frac{\partial u}{\partial\varphi} & = f_{x} \cdot r\cos\theta\cos\varphi + f_{y} \cdot r\sin\theta\cos\varphi - f_{z} \cdot r\sin\varphi \\
 & = tr^{2}(\cos^{2}\theta\sin\varphi\cos\varphi + \sin^{2}\theta\sin\varphi\cos\varphi - \sin\varphi\cos\varphi) \\
 & = tr^{2}(\sin\varphi\cos\varphi - \sin\varphi\cos\varphi) = 0
\end{aligned}
$$
- $\frac{\partial z}{\partial x} = \frac{\partial z}{\partial u} + \frac{\partial z}{\partial v},$
- $\frac{\partial z}{\partial y} = \frac{\partial z}{\partial u} \cdot \frac{a}{2\sqrt{y}} + \frac{\partial z}{\partial v} \cdot \frac{1}{\sqrt{y}} = \frac{1}{\sqrt{y}}\left( \frac{a}{2} \cdot \frac{\partial z}{\partial u} + \frac{\partial z}{\partial v} \right),$
- $\frac{\partial^{2}z}{\partial x^{2}} = \frac{\partial^{2}z}{\partial u^{2}} + 2\frac{\partial^{2}z}{\partial u\partial v} + \frac{\partial^{2}z}{\partial v^{2}},$
- $\frac{\partial^{2}z}{\partial y^{2}} = - \frac{1}{2}y^{- \frac{3}{2}}\left( \frac{a}{2} \cdot \frac{\partial z}{\partial u} + \frac{\partial z}{\partial v} \right) + \frac{1}{\sqrt{y}}\left( \frac{\partial^{2}z}{\partial u^{2}} \cdot \frac{a^{2}}{4\sqrt{y}} + \frac{\partial^{2}z}{\partial u\partial v} \cdot \frac{a}{\sqrt{y}} + \frac{\partial^{2}z}{\partial v^{2}} \cdot \frac{1}{\sqrt{y}} \right),$
- $\frac{\partial^{2}z}{\partial x^{2}} - y\frac{\partial^{2}z}{\partial y^{2}} - \frac{1}{2} \cdot \frac{\partial z}{\partial y} = \left( 1 - \frac{a^{2}}{4} \right)\frac{\partial^{2}z}{\partial u^{2}} + (2 - a)\frac{\partial^{2}z}{\partial u\partial u} = 0,$
- $z_{xx} = \varphi_{uu}u_{x}^{2} + 2\varphi_{uv}u_{x}v_{x} + \varphi_{vv}v_{x}^{2} + + \varphi_{u}u_{xx} + \varphi_{v}v_{xx}$
- $\Delta z = \varphi_{uu}(u_{x}^{2} + u_{y}^{2}) + 2\varphi_{uv}(u_{x}v_{x} + u_{y}v_{y}) + \varphi_{vv}(v_{x}^{2} + v_{y}^{2}) + \varphi_{u}\Delta u + \varphi_{v}\Delta v$
- $u_{x} = e^{x}\cos y = v_{y},u_{y} = - e^{x}\sin y = - v_{x},$
- $u_{x}^{2} + u_{y}^{2} = v_{x}^{2} + v_{y}^{2} = e^{2x},\quad u_{x}v_{x} + u_{y}v_{y} = 0,\quad\Delta u = \Delta v = 0.$
- $\Delta z = e^{2x}\left( \varphi_{uu} + \varphi_{vv} \right).$
- $2xdx + 2ydy - dz = \varphi'(x + y + z)(dx + dy + dz),$
- $$
\begin{matrix}
dz = \frac{1}{(1 + \varphi')}\lbrack(2x - \varphi')dx - (2y - \varphi')dy\rbrack \\
u(x,y) = \frac{1}{x - y}\left( \frac{2x - \varphi'}{1 + \varphi'} - \frac{2y - \varphi'}{1 + \varphi'} \right) = \frac{2}{1 + \varphi'} \\
\frac{\partial u}{\partial x} = - \frac{2}{(1 + \varphi')^{2}} \cdot \varphi^{''} \cdot \left( 1 + \frac{\partial z}{\partial x} \right) = - \frac{2\varphi^{''}}{(1 + \varphi')^{2}} \cdot \left( 1 + \frac{2x - \varphi'}{1 + \varphi'} \right) = - \frac{2(1 + 2x)\varphi^{''}}{(1 + \varphi')^{3}}
\end{matrix}
$$
- $\frac{\partial\psi}{\partial u} = - \frac{1}{z^{2}}\left( \frac{\partial z}{\partial x}\frac{\partial x}{\partial u} + \frac{\partial z}{\partial y}\frac{\partial y}{\partial u} \right) + \frac{1}{u^{2}} = - \frac{1}{z^{2}}\left( \frac{\partial z}{\partial x} + \frac{\partial z}{\partial y}\frac{1}{(1 + uv)^{2}} \right) + \frac{1}{u^{2}},$
- $\frac{\partial\psi}{\partial u} = - \frac{1}{z^{2}x^{2}}\left( x^{2}\frac{\partial z}{\partial x} + y^{2}\frac{\partial z}{\partial y} \right) + \frac{1}{u^{2}} = - \frac{1}{x^{2}} + \frac{1}{u^{2}} = 0.$
- $\frac{\partial z}{\partial x} = \frac{\partial f}{\partial x} + \frac{\partial f}{\partial w}\frac{\partial w}{\partial x} = e^{w + x + y} + e^{w + x + y}\left( \frac{\partial w}{\partial u} \cdot \frac{\partial u}{\partial x} + \frac{\partial w}{\partial v} \cdot \frac{\partial v}{\partial x} \right) = z\left( 1 + 2x \cdot \frac{\partial w}{\partial u} - \frac{1}{x^{2}} \cdot \frac{\partial w}{\partial v} \right),$

## 二级结论与解题套路
- 评注 该例的函数有两层中间变量，其偏导数的计算按链式法则可从内到外，也可从外到内，即
- 评注 （1）化简中用到了 $\frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}u\widehat{\sigma}\nu} = \frac{{\widehat{\sigma}}^{2}z}{\widehat{\sigma}\nu\widehat{\sigma}u}$ ，二阶混合偏导数在其连续点处是相等的.
- （2）求复合函数 $f(u(x,y),\nu(x,y))$ 的高阶偏导数时应注意： $f_{u},f_{\nu}$ 与f 具有相同的函数结构，对$f_{u},f_{\nu}$ 求偏导数时仍按与f 相同的链式法则进行.
- 评注 （1）引入中间变量 $u,\nu$ 可使函数结构清晰，书写简洁. 在演算过程中出现的 $u_{x},u_{y},\nu_{x},\nu_{y}$ 等不宜过早写出其具体表达式（延迟代入），以免多余的计算（对有消去项或约分化简的情况更为如此）.
- 评注 读者不难发现该例中的方程 $x^{2} + y^{2} - z = \varphi(x + y + z)$ 与函数 $u(x,y) = \frac{1}{x - y}\left( \frac{\partial z}{\partial x} - \frac{\partial z}{\partial y} \right)$ 均关于x,y对称，所以将x, y互换就可由 $\frac{\partial z}{\partial x}$ 得到
- 解 方法 1 将 $z = f(x,y)$ 看成由 $z = e^{w + x + y},\ w = w(u,\nu)\ u = u(x,y),\nu = \nu(x,y)$ 复合而成，由链式法则有

## 典型例题一句话思路索引 (书名 | 章节)
- 例 11 设 $u = f(x,y,z)\ ,f$ 是可微函数，若 $\frac{f_{x}}{x} = \frac{f_{y}}{y} = \frac{f_{z}}{z}$ ， — 明u仅为r的函数. 其中 $r = \sqrt{x^{2} + y^{2} + z^{2}}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 12 设函数 $z = z(x,y)$ 具有二阶连续偏导数，变换 $\left\{ \begin{matrix} — $$\frac{\partial z}{\partial x} = \frac{\partial z}{\partial u} + \frac{\partial z}{\partial v},$$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 13 设 $\varphi \in C^{(2)},z = \varphi(\mathtt{e}^{x}\cos y,\mathtt{e}^{x}\sin y)$ , 求 $\Delta z = z_{xx} + z_{yy}$ — 令 $u = e^{x}\cos y\ ,\quad\nu = e^{x}\sin y$ ，则 $z_{x} = \varphi_{u}u_{x} + \varphi_{\nu}\nu_{x}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 14 设 $z = z(x,y)$ 是由方程 $x^{2} + y^{2} - z = \varphi(x + y + z)$ 所确定的函数，其中 $\varphi$ 具有二阶导数，且 $\varphi' \neq - 1$ — 出dz. 对（2），只需将（1）中所求的 $\frac{\partial z}{\partial x},\frac{\partial z}{\partial y}$ 代入 $u(x,y)$ ，整理后再求 $\frac{\widehat{\sigma}u}{\widehat{\sigma}x}$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例15 已知函数 $z = z(x,y)$ 满足 $x^{2}\frac{\partial z}{\partial x} = y^{2}\frac{\partial z}{\partial y} = z^{2}$ — $\frac{\partial\psi}{\partial u} = 0$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]
- 例 16 设 $z = f(x,y)$ 在 $\mathbf{R}^{2}$ 上有连续的一阶偏导数， $w = w(u,\nu) — 方法 1 将 $z = f(x,y)$ 看成由 $z = e^{w + x + y},\ w = w(u,\nu)\ u = u(x,y),\nu = \nu(x,y)$ 复合而成，由链式法则有 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第4章 多元函数微分学]

---
*字符数: 11777 | 切片: puheping_vol1_ch005_p3*
# 卡片: puheping_vol2_ch001_p6
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第6章 多元向量值函数积分学
卷/分册: vol2 | 片段: _p6
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId76.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId83.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
3. D:\math_race_kb\work_02_pu_zhidao\media/media/rId86.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
I_{t} = \iiint_{V}^{}(x^{2} + y^{2})f'((x^{2} + y^{2})z)dxdydz = \int_{0}^{1}\left\lbrack \int_{0}^{2\pi}d\varphi\int_{0}^{t}f'(\rho^{2}z)\rho^{3}d\rho \right\rbrack dz \\
 = 2\pi\int_{0}^{1}\left\lbrack \int_{0}^{t}f'(\rho^{2}z)\rho^{3}d\rho \right\rbrack dz
\end{matrix}
$$
- $$
\begin{aligned}
\lim_{t \rightarrow 0^{+}}\frac{I_{t}}{t^{4}} & = \lim_{t \rightarrow 0^{+}}\frac{2\pi\int_{0}^{1}\left\lbrack \int_{0}^{t}f'(\rho^{2}z)\rho^{3}d\rho \right\rbrack dz}{t^{4}} = \lim_{t \rightarrow 0^{+}}\frac{2\pi\int_{0}^{1}f'(t^{2}z)t^{3}dz}{4t^{3}} \\
 & = \lim_{t \rightarrow 0^{+}}\frac{\pi}{2}\int_{0}^{1}f'(t^{2}z)dz = \frac{\pi}{2}f'(0)
\end{aligned}
$$
- $\iint_{\Sigma_{t}^{b}}^{}Pdydz = \iint_{\Sigma_{t}^{u}}^{}Pdydz = 0$
- $$
\begin{aligned}
 & I_{t} = \left( \iint_{\Sigma_{t}^{b}}^{} + \iint_{\Sigma_{t}^{u}}^{} \right)f((x^{2} + y^{2})z)dxdy = - \iint_{(\Sigma_{t}^{b})_{xy}}^{}f(0)d\sigma + \iint_{(\Sigma_{t}^{u})_{xy}}^{}f(x^{2} + y^{2})d\sigma \\
 & \quad\quad = - \pi f(0)t^{2} + 2\pi\int_{0}^{t}f(\rho^{2})\rho d\rho\quad((\Sigma_{t}^{b})_{xy}\text{与}(\Sigma_{t}^{u})_{xy}\text{是对应曲面在}xOy\text{面的投影区域}).
\end{aligned}
$$
- $$
\begin{aligned}
\lim_{t \rightarrow 0^{+}}\frac{I_{t}}{t^{4}} & = \lim_{t \rightarrow 0^{+}}\frac{- \pi f(0)t^{2} + 2\pi\int_{0}^{t}f(\rho^{2})\rho d\rho}{t^{4}} \\
 & = \lim_{t \rightarrow 0^{+}}\frac{- 2\pi f(0)t + 2\pi f(t^{2})t}{4t^{3}} = \frac{\pi}{2}\lim_{t \rightarrow 0^{+}}\frac{f(t^{2}) - f(0)}{t^{2}} = \frac{\pi}{2}f'(0)
\end{aligned}
$$
- $$
\begin{matrix}
\Phi(h) = \iint_{\Sigma}^{}\mathbf{v} \cdot \mathbf{d}\mathbf{S} = \iint_{\Sigma}^{}x(1 + z)dydz - yzdzdx + dxdy \\
 = \left( \iint_{\Sigma + S}^{} - \iint_{S}^{} \right)x(1 + z)dydz - yzdzdx + dxdy \\
 = - \iiint_{\Omega}^{}dxdydz - \iint_{S}^{}dxdy = - \int_{0}^{h}dz\iint_{D(z)}^{}dxdy + \iint_{D_{xy}}^{}dxdy \\
 = - \int_{0}^{h}\pi f^{2}(z)dz + \pi f^{2}(h)
\end{matrix}
$$
- $\frac{d\Phi(h)}{dh} = - \pi f^{2}(h) + 2\pi f(h)f'(h) = \pi,f(0) = 0$
- $d\mathbf{F} = - \mathbf{e}_{n}dF = - \rho gz\mathbf{e}_{n}dS = - \rho gz\mathbf{dS}$
- $$
\begin{matrix}
F_{x} = \iint_{\Sigma}^{}\mathbf{i} \cdot d\mathbf{F} = - \iint_{\Sigma}^{}\rho gz(1,0,0) \cdot (dydz,dzdx,dxdy) = - \iint_{\Sigma}^{}\rho gzdydz \\
 = - \iiint_{\Omega}^{}\frac{\partial(\rho gz)}{\partial x}dxdydz = 0
\end{matrix}
$$
- $$
\begin{aligned}
F_{z} & = ∯_{\Sigma}^{}\mathbf{k} \cdot d\mathbf{F} = - ∯_{\Sigma}^{}\rho gz(0,0,1) \cdot (dydz,dzdx,dxdy) \\
 & = - ∯_{\Sigma}^{}\rho gzdxdy = - \iiint_{\Omega}^{}\frac{\partial(\rho gz)}{\partial z}dxdydz = - \rho gV
\end{aligned}
$$
- $\iiint_{\Omega}^{}u\Delta vdxdydz = ∯_{S}^{}u\frac{\partial v}{\partial n}dS - \iiint_{\Omega}^{}\left( \frac{\partial u}{\partial x}\frac{\partial v}{\partial x} + \frac{\partial u}{\partial y}\frac{\partial v}{\partial y} + \frac{\partial u}{\partial z}\frac{\partial v}{\partial z} \right)dxdydz$
- $I = \iint_{\Sigma}^{}\lbrack xf(xy) - 2x\rbrack dydz + \left\lbrack y^{2} - yf(xy) \right\rbrack dzdx + (z + 1)^{2}dxdy$
- $$
\begin{aligned}
e^{\frac{1}{x}} & = \lim_{h \rightarrow 0}\left\lbrack \frac{f(x + xh)}{f(x)} \right\rbrack^{\frac{1}{h}} = \lim_{h \rightarrow 0}\left\lbrack 1 + \frac{f(x + xh) - f(x)}{f(x)} \right\rbrack^{\frac{1}{h}} \\
 & = \exp\left( \lim_{h \rightarrow 0}\frac{f(x + xh) - f(x)}{f(x)} \cdot \frac{1}{h} \right) = \exp\left( f'(x) \cdot \frac{x}{f(x)} \right)
\end{aligned}
$$
- $$
\begin{matrix}
f'(x) = \frac{1 + y^{2}}{(1 - xy)^{2}}f'\left( \frac{x + y}{1 - xy} \right),\quad f'(y) = \frac{1 + y^{2}}{(1 - xy)^{2}}f'\left( \frac{x + y}{1 - xy} \right) \\
(1 + x^{2})f'(x) = (1 + y^{2})f'(y)
\end{matrix}
$$
- $$
\begin{matrix}
f'(x) = \frac{K}{1 + x^{2}} \\
f(x) = K\arctan x + C.
\end{matrix}
$$
- $\lim_{\Delta x \rightarrow 0}\frac{g(x + \Delta x) - g(x)}{\Delta x} = \lim_{\Delta x \rightarrow 0}\frac{g(\Delta x)}{\Delta x},\text{即}g'(x) = g'(0).$
- $g(x) = g'(0)x,\text{即}f(\tan x) = f'(0)x,f(x) = f'(0)\arctan x.$
- $u + xu' = u + \sqrt{1 + u^{2}},\text{即}\frac{du}{\sqrt{1 + u^{2}}} = \frac{dx}{x}$
- $y + \sqrt{x^{2} + y^{2}} = Cx^{2}.$

## 二级结论与解题套路
- 其中 V 是 $\Omega$ 的体积. 这就证明了阿基米德浮力定理.
- (2) 根据方程的类型, 确定解题方法.
- 各类方程的求解方法可概括如下:
- 评注 要求未知函数首先要建立关于未知函数的方程（代数方程或微分方程），该题的关键是用导数的定义来计算极限.
- 解 方法1 在所给等式两边分别对 $x$ 和 $y$ 求偏导数，得
- 方法2 令 $x = \tan\theta,y = \tan\varphi$ ，所给等式化为 $f(\tan\theta) + f(\tan\varphi) = f(\tan(\theta + \varphi))$ 记 $g(x) = f(\tan x)$ ，则有 $g(x) + g(y) = g(x + y)$ ， $g(0) = 0$ 。由此可得
- 评注（1）当直接利用代数方程求未知函数有困难时，要考虑利用函数的可导性来建立微分方程.求解中要尽可能利用初等运算使方程形式得到简化.
- (2) 求可分离变量微分方程初值问题的解有两种方法: 一是先求通解, 再由初始条件确定其中的常数;
- (3) 由方法2可知, 该题中的条件 " $f$ 处处可微" 可减弱为 " $f'(0)$ 存在".

## 典型例题一句话思路索引 (书名 | 章节)
- 例 7 已知 $\Sigma$ 是 yOz 面上经过原点的单调上升光滑曲线 $y = f(z)(0 \leq z \leq h)$ 绕 z 轴旋转一周所成的曲面，其法向量与 z 轴正向夹角小于 $\frac{\pi}{2}$ — 曲面 $\Sigma$ 的方程为 $x^{2} + y^{2} = f^{2}(z)$ , 添加有向平面 $S:z = h,(x^{2} + y^{2} \leq f^{2}(h))$ , 法向量为 $z$ 轴负向. 设曲面 $\Sigma$ 和 $S$ 所围成的区域为 $\Omega$ , 则 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 8  — 明：物体在水中所受的浮力等于物体排开水的重力. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例1 设 $f(x)$ 在 $(0, + \infty)$ 内可导， $f(x) > 0$ ，且 $\lim_{x \rightarrow + \infty}f(x) = 1$ ，又 $\lim_{h \rightarrow 0}\left\lbrack \frac{f(x + xh)}{f(x)} \right\rbrack^{\frac{1}{h}} = e^{\frac{1}{x}}$ ，求 $f(x)$ — $$\begin{aligned} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 2 确定所有满足如下条件的函数 f, f 处处可微且对所有 $xy \neq 1$ 的实数 x, y，都有 $f(x) + f(y) = f\left( \frac{x + y}{1 - xy} \right)$ — 方法1 在所给等式两边分别对 $x$ 和 $y$ 求偏导数，得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例3 求方程 $xdy - ydx = \sqrt{x^{2} + y^{2}}dx$ 的通 — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例4 求微分方程 $2yy' = e^{\frac{x^{2} + y^{2}}{x}} + \frac{x^{2} + y^{2}}{x} - 2x$ 的通 — . [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]

---
*字符数: 11788 | 切片: puheping_vol2_ch001_p6*
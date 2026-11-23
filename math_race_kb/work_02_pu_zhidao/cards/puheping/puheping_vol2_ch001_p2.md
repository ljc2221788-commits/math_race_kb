# 卡片: puheping_vol2_ch001_p2
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第6章 多元向量值函数积分学
卷/分册: vol2 | 片段: _p2
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId44.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId47.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $\iint_{D}^{}dxdy = \pi\frac{\sqrt{a}}{\sqrt{2}} \cdot \frac{\sqrt{a}}{2} = \frac{\sqrt{2}}{4}a\pi$
- $I = - \frac{2}{a} \cdot \frac{\sqrt{2}}{4}a\pi = - \frac{\sqrt{2}}{2}\pi$
- $\text{原式} = (ad - bc)\oint_{L}^{}\frac{xdy - ydx}{(ax + by)^{2} + (cx + dy)^{2}}$
- $\frac{\partial Q}{\partial x} = \frac{(b^{2} + d^{2})y^{2} - (a^{2} + c^{2})x^{2}}{\lbrack(ax + by)^{2} + (cx + dy)^{2}\rbrack^{2}} = \frac{\partial P}{\partial y}$
- $$
\begin{aligned}
\text{原式} & = (ad - bc)\oint_{\Gamma}^{}\frac{xdy - ydx}{(ax + by)^{2} + (cx + dy)^{2}} \\
 & = (ad - bc)\frac{1}{\rho^{2}}\oint_{\Gamma}^{}xdy - ydx = (ad - bc)\frac{1}{\rho^{2}}\iint_{D}^{}2dxdy
\end{aligned}
$$
- $J = \frac{\partial(x,y)}{\partial(u,v)} = \frac{1}{\frac{\partial(u,v)}{\partial(x,y)}} = \frac{1}{ad - bc}$
- $$
\begin{aligned}
\text{原式} & = \frac{ad - bc}{\rho^{2}} \cdot \iint_{D_{1}}^{}2|J|dudv\quad(D_{1}\text{为圆域}u^{2} + v^{2} \leq \rho^{2}) \\
 & = \frac{ad - bc}{\rho^{2}}\frac{2}{|ad - bc|} \cdot \pi\rho^{2} = \pm 2\pi
\end{aligned}
$$
- $\frac{\partial P}{\partial y} = \frac{e^{x}(x\cos y - \cos y + y\sin y)\left( x^{2} + y^{2} \right) - 2ye^{x}(x\sin y - y\cos y)}{\left( x^{2} + y^{2} \right)^{2}} = \frac{\partial Q}{\partial x},$
- $F(r) = \oint_{L}^{}Pdx + Qdy = - \oint_{C_{r}}^{}Pdx + Qdy,$
- $$
\begin{matrix}
F(r) = \int_{0}^{2\pi}e^{r\cos\theta}\{ - \lbrack\cos\theta \cdot \sin(r\sin\theta) - \sin\theta \cdot \cos(r\sin\theta)\rbrack\sin\theta \\
 + \lbrack\cos\theta \cdot \cos(r\sin\theta) + \sin\theta \cdot \sin(r\sin\theta)\rbrack\cos\theta\} d\theta
\end{matrix}
$$
- $\lim_{r \rightarrow 0}F(r) = F(0) = \int_{0}^{2\pi}(\sin^{2}\theta + \cos^{2}\theta)d\theta = 2\pi$
- $I = \oint_{L}^{}\left\lbrack \frac{y}{(2 - x)^{2} + y^{2}} + \frac{y}{(2 + x)^{2} + y^{2}} \right\rbrack dx + \left\lbrack \frac{2 - x}{(2 - x)^{2} + y^{2}} - \frac{2 + x}{(2 + x)^{2} + y^{2}} \right\rbrack dy$
- $I = \oint_{L}^{}\frac{ydx}{(2 - x)^{2} + y^{2}} + \frac{2 - x}{(2 - x)^{2} + y^{2}}dy + \oint_{L}^{}\frac{ydx}{(2 + x)^{2} + y^{2}} - \frac{(2 + x)dy}{(2 + x)^{2} + y^{2}} = I_{1} + I_{2}$
- $\frac{\partial}{\partial y}\left\lbrack \frac{y}{(2 - x)^{2} + y^{2}} \right\rbrack = \frac{\partial}{\partial x}\left\lbrack \frac{2 - x}{(2 - x)^{2} + y^{2}} \right\rbrack = \frac{(2 - x)^{2} - y^{2}}{\left\lbrack (2 - x)^{2} + y^{2} \right\rbrack^{2}}$
- $\frac{\partial}{\partial y}\left\lbrack \frac{y}{(2 + x)^{2} + y^{2}} \right\rbrack = \frac{\partial}{\partial x}\left\lbrack \frac{- (2 + x)}{(2 + x)^{2} + y^{2}} \right\rbrack = \frac{(2 + x)^{2} - y^{2}}{\lbrack(2 + x)^{2} + y^{2}\rbrack^{2}}$
- $I_{1} = \oint_{L}^{}\frac{ydx + (2 - x)dy}{(x - 2)^{2} + y^{2}} = - \oint_{C_{1}}^{}\frac{ydx + (2 - x)dy}{\varepsilon_{1}^{2}} = - \frac{2}{\varepsilon_{1}^{2}}\iint_{D_{1}}^{}dxdy = - 2\pi$
- $$
\begin{matrix}
\int_{(0,0)}^{(t,1)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy \\
 = \int_{(0,0)}^{(t,0)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy + \int_{(t,0)}^{(t,1)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy \\
 = 0 + \int_{0}^{1}\lbrack t^{2} + \varphi(y)\rbrack dy = t^{2} + \int_{0}^{1}\varphi(y)dy
\end{matrix}
$$
- $$
\begin{aligned}
 & \int_{(0,0)}^{(1,t)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy = \int_{(0,0)}^{(1,0)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy + \int_{(1,0)}^{(1,t)}2xydx + \lbrack x^{2} + \varphi(y)\rbrack dy \\
 & \quad\quad = 0 + \int_{0}^{t}\lbrack 1 + \varphi(y)\rbrack dy = t + \int_{0}^{t}\varphi(y)dy \\
 & \text{条件有} \\
 & \quad\quad t^{2} + \int_{0}^{1}\varphi(y)dy = t + \int_{0}^{t}\varphi(y)dy
\end{aligned}
$$
- $2t = 1 + \varphi(t),\quad\varphi(t) = 2t - 1$
- $Q(x,y) = x^{2} + \varphi(y) = x^{2} + 2y - 1$

## 二级结论与解题套路
- 方法2 在曲线 $L$ 内作闭曲线 $C:3x^{2} - 2xy + 3y^{2} = a(a > 0)$ ，方向为顺时针方向。则
- 评注 辅助曲线 $C$ （挖掉奇点）的选取与曲线积分值无关，但对积分的难易程度却有很大的影响，计算中要根据被积函数的特点选取适当的曲线，使积分容易计算.
- 评注 这里利用含参变量积分的连续性得到 $\lim_{r \rightarrow 0}F(r) = F(0)$ ，否则直接计算 $F(r)$ 对应的积分是很困难的。关于含参变量积分的连续性，有以下结论：
- 定理 设区域 $D:\lbrack a,b\rbrack \times \lbrack c,d\rbrack$ ，若函数 $f(x,y)$ 在区域 $D$ 上连续，则含参变量积分 $F(y) = \int_{a}^{b}f(x,y)\, dx$ 在 $\lbrack c,d\rbrack$ 上连续。即对 $\forall y_{0} \in \lbrack c,d\rbrack$ ，有 $\lim_{y \rightarrow y_{0
- 评注 将积分表达式重新组合，使每个积分式只有一个奇点，其目的是便于对积分路径 $L$ 的情况作出讨论，如果 $L$ 是一条确定的曲线，就没必要对积分表达式作这样的处理.
- 解 由曲线积分与路径无关的条件得 $\frac{\partial Q}{\partial x} = \frac{\partial}{\partial y}(2xy) = 2x,$ 对 $x$ 积分得 $Q(x,y) = x^{2} + \varphi(y)$ ，下面用两种方法求 $\varphi(y)$ .
- 方法 1 选择平行于坐标轴的折线段（如图 6.3 所示），分别计算曲线积分
- 评注 本题在求 $u(x,y)$ 时，利用了积分上限函数求原函数；并且利用了由于定积分是常数，故 $\left( \int_{0}^{1}\varphi(u)du \right)' = 0.$
- 向简单闭曲线的差（如图6.4所示），从而结论（1）是显然的；再由结论（1）可知在右半平面内曲线积分与路径无关，由此可求得函数 $\varphi(y)$ 的表达式.
- 评注 本题证明的关键在于通过添加辅助线找到右半平面内的有向简单闭曲线与包围原点的有向简单闭曲线的关系，从而将右半平面内闭曲线上的积分转化为围绕原点的两闭曲线上积分的差，使问题得到解决.
- 分析 利用格林公式将曲线积分化为二重积分，第（1）小题只需证明等式两边对应的二重积分相等；第（2）小题只需利用二重积分的不等式性质，关键是要对被积函数作适当的缩小。对第（1）小题也可以直接计算等式两边的曲线积分，得到相同的定积分；对定积分作估值得到（2）的证明。
- 证明 （1）方法 1 根据格林公式，得

## 典型例题一句话思路索引 (书名 | 章节)
- 例5 计算曲线积分 $\oint_{L}^{}\frac{u\, dv - v\, du}{u^{2} + v^{2}}$ ，其中 $u = ax + by,v = cx + dy(ad - bc \neq 0)$ ， $L$ 为 $xy$ 平面上环绕坐标原点的简单闭曲线，取逆时针方向 — 将 $u = ax + by,v = cx + dy$ 代入积分得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例6 设 $L$ 是围绕原点的正向光滑闭曲线，计算下列曲线积分， $\oint_{L}^{}P\, dx + Q\, dy$ ，其中 $P = \frac{e^{x}}{x^{2} + y^{2}}(x\sin y - y\cos y),Q = \frac{e^{x}}{x^{2} + y^{2}}(x\cos y + y\sin y)$ — 当 $(x,y) \neq (0,0)$ 时有 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ ，根据函数 $P,Q$ 的特点在 $L$ 内作圆挖掉原点再利用格林公式计算较好. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 7 设 L 是不经过点 $(2,0)$ , $( - 2,0)$ 的分段光滑的简单闭曲线，试就 L 的不同情形计算曲线积分 — $$I = \oint_{L}^{}\frac{ydx}{(2 - x)^{2} + y^{2}} + \frac{2 - x}{(2 - x)^{2} + y^{2}}dy + \oint_{L}^{}\frac{ydx}{(2 + x)^{2} + y^{2}} - \frac{(2 + x)d [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例8 设 $Q(x,y)$ 在 $xOy$ 平面具有一阶连续偏导数，曲线积分 $\int_{L}^{}2xydx + Q(x,y)dy$ 与路径无关，并且对任意的 $t$ ，恒有 $\int_{(0,0)}^{(t,1)}2xydx + Q(x,y)dy = \int_{(0,0)}^{(1,t)}2xydx + Q(x,y)dy$ — 由曲线积分与路径无关的条件得 $\frac{\partial Q}{\partial x} = \frac{\partial}{\partial y}(2xy) = 2x,$ 对 $x$ 积分得 $Q(x,y) = x^{2} + \varphi(y)$ ，下面用两种方法求 $\varphi(y)$ [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 9 设函数 $\varphi(y)$ 具有连续导数，在围绕原点的任意分段光滑简单闭曲线 L 上，曲线积分 — 明：对右半平面 x \> 0 内的任意分段光滑简单闭曲线 C，有 $\oint_{C}^{}\frac{\varphi(y)\, dx + 2xy\, dy}{2x^{2} + y^{4}} = 0$ ; [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 10 已知平面区域 $D = \{(x,y) \mid 0 \leq x \leq \pi,0 \leq y \leq \pi\}$ ，L 为 D 的正向边界，试证 — (1) $\oint_{L}^{}xe^{\sin y}dy - ye^{- \sin x}dx = \oint_{L}^{}xe^{- \sin y}dy - ye^{\sin x}dx$ ; [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]

---
*字符数: 11696 | 切片: puheping_vol2_ch001_p2*
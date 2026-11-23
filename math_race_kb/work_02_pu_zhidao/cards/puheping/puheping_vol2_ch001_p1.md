# 卡片: puheping_vol2_ch001_p1
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 第6章 多元向量值函数积分学
卷/分册: vol2 | 片段: _p1
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId27.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId31.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
3. D:\math_race_kb\work_02_pu_zhidao\media/media/rId35.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
4. D:\math_race_kb\work_02_pu_zhidao\media/media/rId38.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
5. D:\math_race_kb\work_02_pu_zhidao\media/media/rId41.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
\int_{L}^{}p(x,y,z)dx + Q(x,y,z)dy + R(x,y,z)dz \\
 = \int_{\alpha}^{\beta}\lbrack P(x(t),y(t),z(t))\dot{x}(t) + Q(x(t),y(t),z(t))\dot{y}(t) + R(x(t),y(t),z(t))\dot{z}(t)\rbrack dt
\end{matrix}
$$
- $\oint_{L}^{}P(x,y)dx + Q(x,y)dy = 0$
- $d\lbrack u(x,y)\rbrack = P(x,y)dx + Q(x,y)dy$
- $u(x,y) = \int_{\left( x_{0},y_{0} \right)}^{(x,y)}P(x,y)dx + Q(x,y)dy = \int_{x_{0}}^{x}P\left( x,y_{0} \right)dx + \int_{y_{0}}^{y}Q(x,y)dy,\text{其中}\left( x_{0},y_{0} \right) \in D;$
- $\oint_{L}^{}Pdx + Qdy = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy$
- $$
\begin{matrix}
\int_{L}^{}Pdx + Qdy + Rdz = \iint_{S}^{}\left( \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z} \right)dydz + \left( \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x} \right)dzdx + \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy, \\
 = \iint_{S}^{}\left| \begin{matrix}
dydz & dzdx & dxdy \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
P & Q & R
\end{matrix} \right| = \iint_{S}^{}\left| \begin{matrix}
\cos\alpha & \cos\beta & \cos\gamma \\
\frac{\partial}{\partial x} & \frac{\partial}{\partial y} & \frac{\partial}{\partial z} \\
P & Q & R
\end{matrix} \right|dS
\end{matrix}
$$
- $\frac{\partial P}{\partial y} = \frac{y^{2} - 4x^{2}}{\left( 4x^{2} + y^{2} \right)^{2}} = \frac{\partial Q}{\partial x},(x,y) \neq (0,0)$
- $I = \oint_{L}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy = 0$
- $\oint_{L + L_{1}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)dxdy = 0$
- $\oint_{L}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \oint_{L_{1}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = = \frac{1}{\varepsilon^{2}}\oint_{L_{1}^{-}}^{}xdy - ydx = \frac{1}{\varepsilon^{2}}\iint_{D}^{}2d\sigma = \frac{2}{\varepsilon^{2}}\pi \cdot \frac{\varepsilon}{2} \cdot \varepsilon = \pi$
- $\oint_{L + \overline{CA} + L_{\varepsilon}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \iint_{D}^{}\left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right)d\sigma = 0$
- $\int_{\overline{CA}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = - \int_{2}^{0}\frac{1}{4 + y^{2}}dy = \int_{0}^{2}\frac{1}{4 + y^{2}}dy = \frac{\pi}{8}$
- $\oint_{L_{\varepsilon}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \frac{1}{\varepsilon^{2}}\oint_{L_{\varepsilon}}^{}xdy - ydx = - \frac{2}{\varepsilon^{2}}\iint_{D_{\varepsilon}}^{}d\sigma = - \frac{2}{\varepsilon^{2}} \cdot \pi \cdot \frac{\varepsilon}{2} \cdot \varepsilon = - \pi$
- $I = \int_{L}^{} = \oint_{L + \overline{CA} + L_{\varepsilon}}^{} - \int_{\overline{CA}}^{} - \oint_{L_{\varepsilon}}^{} = = 0 - \frac{\pi}{8} - ( - \pi) = \frac{7\pi}{8}$
- $\int_{\overline{AD}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = - \int_{0}^{- 1}\frac{1}{4 + y^{2}}dy = \frac{1}{2}\arctan\frac{1}{2};$
- $\int_{\overline{DE}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \int_{- 1}^{1}\frac{1}{4x^{2} + 1}dx = \arctan 2;$
- $\int_{\overline{EF}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \int_{- 1}^{2}\frac{1}{4 + y^{2}}dy = \frac{\pi}{8} + \frac{1}{2}\arctan\frac{1}{2};$
- $\int_{\overline{FC}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \int_{1}^{- 1}\frac{- 2}{4x^{2} + 4}dx = \frac{\pi}{4}$
- $$
\begin{aligned}
I & = \int_{L}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \left( \int_{\overline{AD}}^{} + \int_{\overline{DE}}^{} + \int_{\overline{EF}}^{} + \int_{\overline{FC}}^{} \right)\frac{xdy - ydx}{4x^{2} + y^{2}} \\
 & = \arctan 2 + \arctan\frac{1}{2} + \frac{\pi}{8} + \frac{\pi}{4} = \frac{\pi}{2} + \frac{3\pi}{8} = \frac{7\pi}{8}
\end{aligned}
$$
- $\int_{L}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = \int_{\overline{AC}}^{}\frac{xdy - ydx}{4x^{2} + y^{2}} = - \int_{0}^{2}\frac{1}{4 + y^{2}}dy = - \frac{\pi}{8}.$

## 二级结论与解题套路
- 平面曲线积分的常用方法:
- 计算中要注意：（1）曲线的方向、起点与终点及分段点；（2）曲线是否封闭，所围区域是否包含被积函数的奇点；（3）是否满足格林公式的条件；（4）曲线积分是否与路径无关；（5）第二型曲线积分不具有"积分不等式性质"与"积分中值定理"，要完成相关任务需转换为第一型或利用格林公式.
- 分析 这里 $P = \frac{- y}{4x^{2} + y^{2}}$ , $Q = \frac{x}{4x^{2} + y^{2}}$ , 易验证 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x},(x,y) \neq (0,0)$ , 在不包含原点在内的单连通区域内, 积分与路径无关. 因而在第 (1) 小题中, 需讨论圆周 $(x - 1)^{2} 
- （2）方法 1 添加有向线段 $\overline{CA}$ : $x = - 1$ , $(y:2 \rightarrow 0)$ ，并在闭路 $L + \overline{CA}$ 内作一小椭圆 $L_{\varepsilon}$ : $4x^{2} + y^{2} = \varepsilon^{2}$ ( $\varepsilon > 0$ ，充分小)，其方向为顺时针方向（如图 6.1(a) 所示），由 $L$ 、 $\overl
- 方法2 由 $\frac{\partial P}{\partial y} = \frac{y^{2} - 4x^{2}}{(4x^{2} + y^{2})^{2}} = \frac{\partial Q}{\partial x},(x,y) \neq (0,0)$ 知曲线积分与路径无关，选择路径为直线段 $\overline{AD} \rightarrow \overline{DE} \rightarrow \overline{EF} 
- 评注（1）因为积分 $\int_{L}^{}\frac{x\, dy - y\, dx}{4x^{2} + y^{2}}$ 的分母为 $4x^{2} + y^{2}$ ，所以作挖去奇点(0,0)的辅助线为椭圆 $L_{\varepsilon}$ : $4x^{2} + y^{2} = \varepsilon^{2}$ 以便于积分计算。如果分母改变，辅助曲线也要相应地改变。
- 评注 格林公式建立了二重积分与其区域边界上曲线积分的联系，当只有被积函数在区域边界上的信息时，要用曲线积分来计算.
- 方法1 在曲线 $L$ 内作圆 $C:x = r\cos\theta,y = r\sin\theta$ （沿顺时针方向），记 $L$ 与 $C$ 围成的区域为 $D$ ，由格林公式得

## 典型例题一句话思路索引 (书名 | 章节)
- 例1 计算曲线积分 $I = \int_{L}^{}\frac{x\, dy - y\, dx}{4x^{2} + y^{2}}$ ，其中曲线 $L$ 为以下几种情况 — $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x},(x,y) \neq (0,0)$ , 在不包含原点在内的单连通区域内, 积分与路径无关. 因而在第 (1) 小题中, 需讨论圆周 $(x - 1)^{2} + y^{2} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例2 设椭圆 $\frac{x^{2}}{4} + \frac{y^{2}}{9} = 1$ 在 $A\left( 1,\f — 曲线积分与路径有关，所以应先求出直线段 $AB$ 的方程再作曲线积分. 若直接积分有困难，可添加路径构成闭曲线再用格林公式. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例3 设函数 $u(x,y),v(x,y)$ 在闭区域 $D:x^{2} + y^{2} \leq 1$ 上有一阶连续偏导数 — 因为 $f \cdot g = v\left( \frac{\partial u}{\partial x} - \frac{\partial u}{\partial y} \right) + u\left( \frac{\partial v}{\partial x} - \frac{\partial [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]
- 例 4 计算曲线积分 $I = \oint_{L}^{}\frac{ydx - xdy}{3x^{2} - 2xy + 3y^{2}}$ ，其中L为 $|x| + |y| = 1$ 沿正向一周 — 当 $(x,y) \neq (0,0)$ 时有 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ ，所以在挖掉原点的复连通区域内利用格林公式计算会更简便. [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 第6章 多元向量值函数积分学]

---
*字符数: 11489 | 切片: puheping_vol2_ch001_p1*
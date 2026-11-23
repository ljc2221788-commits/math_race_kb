chars=4598 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 概率论与数理统计 | part=5/5
$$f_{\min}(x;\theta) = \frac{n\theta^{n}}{x^{n + 1}},\theta \leq x;\quad E({\widehat{\theta}}_{L}) = E(X_{(1)}) = \int_{\theta}^{\infty}x\frac{n\theta^{n}}{x^{n + 1}}dx = \frac{n}{n - 1}\theta,$$

故 $c_{n} = \frac{n - 1}{n}$

(3) 由置信区间的定义,有

$$1 - \alpha = P\left\{ d_{n}X_{(1)} < \theta < X_{(1)} \right\} = P\left\{ \theta < X_{(1)} < \frac{\theta}{d_{n}} \right\} = \int_{\theta}^{\frac{\theta}{d_{n}}}\frac{n\theta^{n}}{x^{n + 1}}dx = 1 - d_{n}^{n},$$

故 $d_{n} = \sqrt[n]{\alpha}$

(4) 若 $H_{0}:\theta = 2$ 成立，则有

$$\alpha = P\{ X_{(1)} \geq 3\} = \int_{3}^{\infty}\frac{n2^{n}}{x^{n + 1}}dx = \left( \frac{2}{3} \right)^{n}.$$

例 19.11 今要验收一批水泥, 这种水泥制成混凝土后, 若断裂强度不低于 5000(单位), 验收者希望 100 次中至少有 95 次被"接收"; 若断裂强度低于 4600(单位), 验收者希望 100 次中至多通过 10 次. 已知混凝土断裂强度服从均方差 $\sigma = 600$ (单位) 的正态分布, 试为验收者制定验收抽样方案. $(u_{0.90} = 1.282,u_{0.95} = 1.645)$

解 这种验收抽样方案, 在抽样论中称为单式计量验收方案. 设计这种验收方案时, 是以总体的均值 $\mu$ 作为验收质量指标. 在给定两类风险 $\alpha$ 及 $\beta$ 下, 设计验收抽样方案: 确定样本容量 $n$ 以及一批成品"接收"或"拒收"的标准 $L$ .

设混凝土的断裂强度为 $X$ ，则 $X \sim N(\mu,\sigma^{2})$ ， $\sigma = 600$ . $\alpha$ 是成品合格而作出"拒收"错误的概率， $\beta$ 是成品不合格而作出"接收"错误的概率。这里 $\alpha = 0.05$ ， $\beta = 0.10$ 。假设为

$$H_{0}:\mu \geq \mu_{0}\quad vs\quad H_{1}:\mu < \mu_{0},$$

其中 $\mu_{0} = 5000$ 拒绝域为

$$\frac{\overline{X} - \mu_{0}}{\sigma/\sqrt{n}} \leq u_{a}\quad\text{或}\quad\overline{X} \leq \mu_{0} + \frac{\sigma}{\sqrt{n}}u_{a}\overset{def}{=}L.$$

要求在 $\mu \leq 4600\overset{def}{=}\mu_{1}$ 时，Ⅱ类风险不超过 $\beta = 0.10$ ，由此解得

$$n \geq \frac{(u_{\alpha} + u_{\beta})^{2}\sigma^{2}}{(\mu_{0} - \mu_{1})^{2}} = \frac{( - 1.645 - 1.282)^{2} \times 600^{2}}{(5000 - 4600)^{2}} = 19.276,$$

取 $n = 20$ ，此时

$$L = \mu_{0} + \frac{\sigma}{\sqrt{n}}u_{\alpha} = 5000 + \frac{600}{\sqrt{20}} \times ( - 1.645) = 4779.$$

就是说，在每批待验的成品中，从中随机抽20件进行检验，若 $\overline{X} \geq 4779$ ，便"接收"这批成品，否则"拒收"这批成品.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId43.jpg){width="6.0in" height="6.233765310586176in"}

## 模拟试题

第6部分

非数学类模拟试题1

非数学类模拟试题1参考解答

非数学类模拟试题2

非数学类模拟试题2参考解答

非数学类模拟试题3

非数学类模拟试题3参考解答

数学类模拟试题1

数学类模拟试题1参考解答

大学数学竞赛指导

数学类模拟试题2

数学类模拟试题2参考解答

数学类模拟试题3

数学类模拟试题3参考解答

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId47.jpg){width="6.0in" height="6.09523731408574in"}

## 非数学类模拟试题1

## 一、解答下列各题(每小题8分,共24分)

1.  设函数 $f(x)$ 在点 $x$ 处具有三阶导数，求证：

$$\lim_{h \rightarrow 0}\frac{1}{h^{3}}\sum_{i = 0}^{3}( - 1)^{i + 1}C_{3}^{i}f(x + ih) = f^{'''}(x).$$

2.  设 $C$ 是平面 $\pi$ 上的一条分段光滑闭曲线, 其单位法向量为 $\mathbf{n} = \lbrack a,b,c\rbrack$ , 证明: $C$ 所包围的平面面积为

$$\frac{1}{2}\oint_{c}^{}(bz - cy)dx + (cx - az)dy + (ay - bx)dz.$$

3.  设 $f(x)$ 为闭区间 $\lbrack 0,a\rbrack$ 上具有二阶导数的正值函数，且 $f'(x) > 0$ ， $f(0) = 0$ ，点 $(X,Y)$ 为曲线 $y = f(x)$ 与直线 $y = 0$ 及 $x = a$ 所围成的区域的形心，证明： $X > \frac{a}{2}$ .

二、(10分)设曲面 $\Sigma$ 是由一段空间曲线 $C:x = t,y = 2t,z = t^{2}(0 \leq t \leq 1)$ 绕 $z$ 轴旋转一周所成，其法向量指向与 $z$ 轴正向成钝角，已知连续函数 $f(x,y,z)$ 满足

$$f(x,y,z) = (x + y + z)^{2} + \iint_{\Sigma}^{}f(x,y,z)dydz + x^{2}dxdy,$$

求 $f(1,1,1)$ 的值.

三、(10 分) 设 $a_{n} = \frac{1}{\pi}\int_{0}^{n\pi}x \mid \sin x \mid dx(n = 1,2,\cdots)$ ，试分别求级数 $\sum_{n = 1}^{\infty}\frac{1}{4a_{n} - 1}$ 与 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{4a_{n} - 1}$ 的和.

四、(10 分)给定方程 $y'' + 3y' + 2y = f(x)$ ，证明：

(1) 如果 $f(x)$ 在 $\lbrack 0, + \infty)$ 上有界，则上述方程的每一个解也在 $\lbrack 0, + \infty)$ 上有界；

(2) 如果 $\lim_{x \rightarrow + \infty}f(x) = 0$ ，则上述方程的每一个解当 $x \rightarrow + \infty$ 时也趋于 0.

五、(10分)已知椭球面 $\Sigma:\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} + \frac{z^{2}}{c^{2}} = 1(a,b,c > 0)$ 和平面 $\pi:Ax + By + Cz + 1 = 0$ ，试求 $\Sigma$ 和 $\pi$ 相交、相切和相离的条件。

六、(10 分) 设 $n$ 阶矩阵

$$A = \begin{bmatrix}
a_{1} & 1 & 0 & \ldots & 0 \\
a_{2} & 0 & 1 & \ldots & 0 \\
 \vdots & \vdots & \vdots & & \vdots \\
a_{n - 1} & 0 & 0 & \ldots & 1 \\
a_{n} & 0 & 0 & \ldots & 0
\end{bmatrix},$$

（1）说明至少可以找到一个向量 $x \in R^{n}$ ，使得向量组 $x,Ax,A^{2}x,\cdots,A^{n - 1}x$ 线性无关；

(2) 如果 n 阶矩阵 A 与对角线上元素为 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 的对角矩阵相似，证明：所有数 $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 两两不同.

七、(10 分) 设 A 是 $m \times n$ 实矩阵, $\beta \neq 0$ 是 m 维实列向量, 证明: (1) $r(A) = r(A^{T}A)$ ; (2) 非齐次线性方程组 $A^{T}Ax = A^{T}\beta$ 有解.

八、(8 分) 某就业服务中心每天接待的顾客数 X 服从泊松分布

$$P(X = n) = \frac{\lambda^{n}}{n!}e^{- \lambda},\quad n = 0,1,2,\ldots.$$

每个顾客在就业服务中心能找到工作的概率为 $p,0 < p < 1$ ，且各个顾客能否找到工作是彼此独立的，以 $Y$ 表示一天能找到工作的顾客数，求 $Y$ 的分布律。

九、(8 分)设总体 X 服从两参数指数分布,其密度为

$$f(x;\mu,\theta) = \left\{ \begin{matrix}
\frac{1}{\theta}e^{- \frac{x - \mu}{\theta}}, & x > \mu, \\
0, & x \leq \mu.
\end{matrix} \right.\ $$

其中， $- \infty < \mu < + \infty,0 < \theta < + \infty$ 未知， $X_{1},X_{2},\cdots,X_{n}$ 为其样本．求参数 $\mu,\theta$ 的矩估计和极大似然估计.
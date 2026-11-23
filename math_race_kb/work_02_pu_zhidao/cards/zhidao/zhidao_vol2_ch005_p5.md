# 卡片: zhidao_vol2_ch005_p5
来源书名: 《大学数学竞赛指导》
章节: 概率论与数理统计
卷/分册: vol2 | 片段: _p5
映射模块: 概率统计(超出M1-M8)

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId43.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId47.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $f_{\min}(x;\theta) = \frac{n\theta^{n}}{x^{n + 1}},\theta \leq x;\quad E({\widehat{\theta}}_{L}) = E(X_{(1)}) = \int_{\theta}^{\infty}x\frac{n\theta^{n}}{x^{n + 1}}dx = \frac{n}{n - 1}\theta,$
- $1 - \alpha = P\left\{ d_{n}X_{(1)} < \theta < X_{(1)} \right\} = P\left\{ \theta < X_{(1)} < \frac{\theta}{d_{n}} \right\} = \int_{\theta}^{\frac{\theta}{d_{n}}}\frac{n\theta^{n}}{x^{n + 1}}dx = 1 - d_{n}^{n},$
- $\alpha = P\{ X_{(1)} \geq 3\} = \int_{3}^{\infty}\frac{n2^{n}}{x^{n + 1}}dx = \left( \frac{2}{3} \right)^{n}.$
- $H_{0}:\mu \geq \mu_{0}\quad vs\quad H_{1}:\mu < \mu_{0},$
- $\frac{\overline{X} - \mu_{0}}{\sigma/\sqrt{n}} \leq u_{a}\quad\text{或}\quad\overline{X} \leq \mu_{0} + \frac{\sigma}{\sqrt{n}}u_{a}\overset{def}{=}L.$
- $n \geq \frac{(u_{\alpha} + u_{\beta})^{2}\sigma^{2}}{(\mu_{0} - \mu_{1})^{2}} = \frac{( - 1.645 - 1.282)^{2} \times 600^{2}}{(5000 - 4600)^{2}} = 19.276,$
- $L = \mu_{0} + \frac{\sigma}{\sqrt{n}}u_{\alpha} = 5000 + \frac{600}{\sqrt{20}} \times ( - 1.645) = 4779.$
- $\lim_{h \rightarrow 0}\frac{1}{h^{3}}\sum_{i = 0}^{3}( - 1)^{i + 1}C_{3}^{i}f(x + ih) = f^{'''}(x).$
- $\frac{1}{2}\oint_{c}^{}(bz - cy)dx + (cx - az)dy + (ay - bx)dz.$
- $f(x,y,z) = (x + y + z)^{2} + \iint_{\Sigma}^{}f(x,y,z)dydz + x^{2}dxdy,$
- $$
A = \begin{bmatrix}
a_{1} & 1 & 0 & \ldots & 0 \\
a_{2} & 0 & 1 & \ldots & 0 \\
 \vdots & \vdots & \vdots & & \vdots \\
a_{n - 1} & 0 & 0 & \ldots & 1 \\
a_{n} & 0 & 0 & \ldots & 0
\end{bmatrix},
$$
- $P(X = n) = \frac{\lambda^{n}}{n!}e^{- \lambda},\quad n = 0,1,2,\ldots.$
- $$
f(x;\mu,\theta) = \left\{ \begin{matrix}
\frac{1}{\theta}e^{- \frac{x - \mu}{\theta}}, & x > \mu, \\
0, & x \leq \mu.
\end{matrix} \right.\
$$

## 二级结论与解题套路
(待提炼: 本切片未检测到显式二级结论/解题套路)

## 典型例题一句话思路索引 (书名 | 章节)
- 例 19.11 今要验收一批水泥, 这种水泥制成混凝土后, 若断裂强度不低于 5000(单位), 验收者希望 100 次中至少有 95 次被"接收"; 若断裂强度低于 4600(单位), 验收者希望 100 次中至多通过 10 次 — 这种验收抽样方案, 在抽样论中称为单式计量验收方案. 设计这种验收方案时, 是以总体的均值 $\mu$ 作为验收质量指标. 在给定两类风险 $\alpha$ 及 $\beta$ 下, 设计验收抽样方案: 确定样本容量 $n$ 以及一批成品"接收"或"拒收"的标准 $L$ . [《大学数学竞赛指导》 | 概率论与数理统计]

---
*字符数: 4665 | 切片: zhidao_vol2_ch005_p5*
# 卡片: zhidao_vol2_ch005_p4
来源书名: 《大学数学竞赛指导》
章节: 概率论与数理统计
卷/分册: vol2 | 片段: _p4
映射模块: 概率统计(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $2\lambda(X_{1} + X_{2} + \ldots + X_{m}) \sim \chi^{2}(2m),2\lambda(X_{m + 1} + X_{m + 2} + \ldots + X_{m + n}) \sim \chi^{2}(2n),$
- $$
\begin{matrix}
\frac{2\lambda(X_{1} + X_{2} + \cdots + X_{m})/2m}{2\lambda(X_{m + 1} + X_{m + 2} + \cdots + X_{m + n})/2n} \\
 = \frac{n}{m}\frac{X_{1} + X_{2} + \cdots + X_{m}}{X_{m + 1} + X_{m + 2} + \cdots + X_{m + n}} \sim F(2m,2n).
\end{matrix}
$$
- $(1)Y \sim U(0,1), - 2\ln Y \sim \chi^{2}(2);(2) - 2\sum_{i = 1}^{n}\ln F(X_{i}) \sim \chi^{2}(2n).$
- $F_{Y}(Y) = P\{ X \leq F^{- 1}(y)\} = F(F^{- 1}(y)) = y,$
- $$
f_{Y}(y) = \left\{ \begin{matrix}
1, & 0 < y < 1, \\
0, & y \leq 0,y \geq 1.
\end{matrix} \right.\
$$
- $F_{Z}(z) = P\{ - 2lnY \leq z\},$
- $F_{z}(z) = P\{ - 2\ln Y \leq z\} = P\{ Y \geq e^{- \frac{z}{2}}\} = 1 - e^{- \frac{z}{2}},$
- $$
f_{Z}(z) = \left\{ \begin{matrix}
\frac{1}{2}e^{- \frac{z}{2}}, & z > 0, \\
0, & z \leq 0.
\end{matrix} \right.\
$$
- $P\{ X = k\} = \frac{a}{a + 1} \cdot \left( \frac{1}{a + 1} \right)^{k},\quad k = 0,1,2,\ldots.$
- $E(X) = \sum_{k = 0}^{\infty}k\frac{a}{a + 1} \cdot \left( \frac{1}{a + 1} \right)^{k} = \frac{a}{a + 1} \cdot \frac{1}{a + 1}\sum_{k = 1}^{\infty}k\left( \frac{1}{a + 1} \right)^{k - 1} = \frac{1}{a}.$
- $L(a) = \prod_{i = 1}^{n}\left\lbrack \frac{a}{a + 1} \cdot \left( \frac{1}{a + 1} \right)^{X_{i}} \right\rbrack = \left( \frac{a}{a + 1} \right)^{n} \cdot \left( \frac{1}{a + 1} \right)^{\sum_{i = 1}^{n}X_{i}},$
- $\ln L(a) = n\left\lbrack \ln a - \ln(a + 1) \right\rbrack - \left( \sum_{i = 1}^{n}X_{i} \right)\ln(a + 1),$
- $n\left( \frac{1}{a} - \frac{1}{a + 1} \right) - \frac{1}{a + 1} \cdot \sum_{i = 1}^{n}X_{i} = 0,$
- $P\{ X = x\} = \frac{C_{r}^{x}C_{N - r}^{s - x}}{C_{N}^{s}}\overset{\text{ def }}{=}L(x;N),$
- $L(x;\widehat{N}(x)) = \max_{N}L(x;N),$
- $\frac{L(x;N)}{L(x;N - 1)} = \frac{N^{2} - (r + s)N + rs}{N^{2} - (r + s)N + Nx},$
- $\widehat{N}(x) = \left\lbrack \frac{rs}{x} \right\rbrack.$
- $$
L(\theta) = \left\{ \begin{matrix}
\frac{1}{\theta^{n}}, & 0 \leq X_{1},X_{2},\ldots,X_{n} \leq \theta, \\
0, & \text{其他}
\end{matrix} \right.\  = \left\{ \begin{matrix}
\frac{1}{\theta^{n}}, & 0 \leq X_{(n)} \leq \theta, \\
0, & \text{其他},
\end{matrix} \right.\
$$
- $E({\widehat{\theta}}_{M}) = 2E(\overline{X}) = 2 \cdot \frac{\theta}{2} = \theta,$
- $$
f_{X_{(n)}}(x;\theta) = \left\{ \begin{matrix}
n(\frac{x}{\theta})^{n - 1}\frac{1}{\theta}, & 0 \leq x \leq \theta, \\
0, & \text{其他}
\end{matrix} \right.\
$$

## 二级结论与解题套路
- 因 $N$ 是正整数，直接对 $N$ 求导的方法不能用。为此，考虑比值
- 注 考虑到经过适当时间后,做了记号的鱼在湖中"均匀"分布,故应有 $\frac{N}{s} = \frac{r}{x}$ ,从而有 $N = \frac{rs}{x}$ .这里,从另一方面说明,极大似然估计就是看起来最像的那个值.
- 注 现在来讨论 ${\widehat{\theta}}_{M} = 2\overline{X}$ 和 $\widehat{\theta} = \frac{n + 1}{n}X_{(n)}$ 的优劣.
- 解（1）在测量人员和测量仪器正常情况下，由中心极限定理知，测量误差可以认为服从正态 $N(0,\sigma^{2})$ ，故有
- 注 这里我们也可以讨论精度 $\sigma$ 的估计问题和检验问题.
- (3) 设显著性水平为 $\alpha$ ，给出 $H_{0}:\mu_{1} = \mu_{2}$ vs $H_{1}:\mu_{1} \neq \mu_{2}$ 的检验方法.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 19.3 设 $F(x)$ 为连续型随机变量 X 的分布函数, $X_{1},X_{2},\cdots,X_{n}$ 是随机变量 X 的样本 — 明: [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 19.4 一个罐子里装有黑球和白球, 黑、白球数之比为 a:1 — 由题意知,随机变量 X 的分布律为 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 19.5 为了估计湖中的鱼数 N，同时自湖中钓出 r 条鱼做上记号后放回湖中，经适当时间后再从湖中同时钓出 s 条鱼，结果发现这 s 条中有 x 条标有记号 — 设第二次钓出标有记号的鱼数为 $X$ ，则有 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 19.6 设总体 X 在 $\lbrack 0,\theta\rbrack$ 上服从均匀分布， $X_{1},X_{2},\cdots,X_{n}$ 为其样本，求 $\theta$ 的矩估计 ${\widehat{\theta}}_{M}$ 和极大似然估计 ${\widehat{\theta}}_{L}$ ，它们是否为 $\theta$ 的无偏估计？ — 因 $E(X) = \frac{\theta}{2}$ , 故 $\theta$ 的矩估计 ${\widehat{\theta}}_{M} = 2\overline{X}$ . [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 19.7 要测量某个桌子的长度 $\mu$ (未知), 独立测量 n 次, 结果为 $X_{1}$ , $X_{2},\cdots,X_{n}$ — （1）在测量人员和测量仪器正常情况下，由中心极限定理知，测量误差可以认为服从正态 $N(0,\sigma^{2})$ ，故有 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 19.8 设有 A, B 两物体, 其质量 $\mu_{1},\mu_{2}$ 未知 — (1) $\left\{ \begin{matrix} [《大学数学竞赛指导》 | 概率论与数理统计]
- 例 19.9 设总体 X 服从瑞利(Rayleigh)分布, 其密度为 — （1）似然函数 [《大学数学竞赛指导》 | 概率论与数理统计]
- 例19.10 设总体 $X$ 的密度为 — （1）似然函数 [《大学数学竞赛指导》 | 概率论与数理统计]

---
*字符数: 11721 | 切片: zhidao_vol2_ch005_p4*
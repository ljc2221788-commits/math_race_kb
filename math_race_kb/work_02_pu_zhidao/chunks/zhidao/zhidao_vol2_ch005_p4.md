chars=11653 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 概率论与数理统计 | part=4/5
$$2\lambda(X_{1} + X_{2} + \ldots + X_{m}) \sim \chi^{2}(2m),2\lambda(X_{m + 1} + X_{m + 2} + \ldots + X_{m + n}) \sim \chi^{2}(2n),$$

再由 $F$ 分布的定义得

$$\begin{matrix}
\frac{2\lambda(X_{1} + X_{2} + \cdots + X_{m})/2m}{2\lambda(X_{m + 1} + X_{m + 2} + \cdots + X_{m + n})/2n} \\
 = \frac{n}{m}\frac{X_{1} + X_{2} + \cdots + X_{m}}{X_{m + 1} + X_{m + 2} + \cdots + X_{m + n}} \sim F(2m,2n).
\end{matrix}$$

例 19.3 设 $F(x)$ 为连续型随机变量 X 的分布函数, $X_{1},X_{2},\cdots,X_{n}$ 是随机变量 X 的样本. 记 $Y = F(X)$ . 证明:

$$(1)Y \sim U(0,1), - 2\ln Y \sim \chi^{2}(2);(2) - 2\sum_{i = 1}^{n}\ln F(X_{i}) \sim \chi^{2}(2n).$$

证 (1) $F_{Y}(y) = P\{ Y \leq y\} = P\{ F(X) \leq y\}$ ,

当 $y \leq 0$ 时， $F_{Y}(y) = 0$ ；当 $y \geq 1$ 时， $F_{Y}(y) = 1$ ；当 $0 < y < 1$ 时

$$F_{Y}(Y) = P\{ X \leq F^{- 1}(y)\} = F(F^{- 1}(y)) = y,$$

所以

$$f_{Y}(y) = \left\{ \begin{matrix}
1, & 0 < y < 1, \\
0, & y \leq 0,y \geq 1.
\end{matrix} \right.\ $$

即 $Y \sim U(0,1)$ .

记 $Z = - 2\ln Y$

$$F_{Z}(z) = P\{ - 2lnY \leq z\},$$

当 $z \leq 0$ 时， $F_{z}(z) = 0$ ；当 $z > 0$ 时

$$F_{z}(z) = P\{ - 2\ln Y \leq z\} = P\{ Y \geq e^{- \frac{z}{2}}\} = 1 - e^{- \frac{z}{2}},$$

所以

$$f_{Z}(z) = \left\{ \begin{matrix}
\frac{1}{2}e^{- \frac{z}{2}}, & z > 0, \\
0, & z \leq 0.
\end{matrix} \right.\ $$

即 $Z \sim \chi^{2}(2)$ .

(2) 由(1)知, $- 2\ln F(X_{1}), - 2\ln F(X_{2}),\cdots, - 2\ln F(X_{n})$ 相互独立同服从 $\chi^{2}(2)$ , 再由 $\chi^{2}$ 分布的可加性得 $- 2\sum_{i = 1}^{n}\ln F(X_{i}) \sim \chi^{2}(2n)$ .

例 19.4 一个罐子里装有黑球和白球, 黑、白球数之比为 a:1. 现有放回地一个接一个地抽球, 直至抽到黑球为止, 记 X 为所抽的白球个数. 这样做了 n 次以后, 获得一组样本: $X_{1},X_{2},\cdots,X_{n}$ . 基于此, 求未知参数 a 的矩估计 ${\widehat{a}}_{M}$ 和极大似然估计 ${\widehat{a}}_{L}$ .

解 由题意知,随机变量 X 的分布律为

$$P\{ X = k\} = \frac{a}{a + 1} \cdot \left( \frac{1}{a + 1} \right)^{k},\quad k = 0,1,2,\ldots.$$

$$E(X) = \sum_{k = 0}^{\infty}k\frac{a}{a + 1} \cdot \left( \frac{1}{a + 1} \right)^{k} = \frac{a}{a + 1} \cdot \frac{1}{a + 1}\sum_{k = 1}^{\infty}k\left( \frac{1}{a + 1} \right)^{k - 1} = \frac{1}{a}.$$

令 $\overline{X} = \frac{1}{a}$ ，解得 ${\widehat{a}}_{M} = \frac{1}{\overline{X}}$ .

对于给定的样本 $X_{1},X_{2},\cdots,X_{n}$ ，似然函数为

$$L(a) = \prod_{i = 1}^{n}\left\lbrack \frac{a}{a + 1} \cdot \left( \frac{1}{a + 1} \right)^{X_{i}} \right\rbrack = \left( \frac{a}{a + 1} \right)^{n} \cdot \left( \frac{1}{a + 1} \right)^{\sum_{i = 1}^{n}X_{i}},$$

对数似然函数为

$$\ln L(a) = n\left\lbrack \ln a - \ln(a + 1) \right\rbrack - \left( \sum_{i = 1}^{n}X_{i} \right)\ln(a + 1),$$

令 $\frac{\partial}{\partial a}\ln L(a) = 0$ ，得

$$n\left( \frac{1}{a} - \frac{1}{a + 1} \right) - \frac{1}{a + 1} \cdot \sum_{i = 1}^{n}X_{i} = 0,$$

解得 ${\widehat{a}}_{L} = \frac{n}{\sum_{i = 1}^{n}X_{i}} = \frac{1}{\overline{X}}$ .

例 19.5 为了估计湖中的鱼数 N，同时自湖中钓出 r 条鱼做上记号后放回湖中，经适当时间后再从湖中同时钓出 s 条鱼，结果发现这 s 条中有 x 条标有记号。这里 N 未知，r, s 已知，应如何估计 N 的值。

解 设第二次钓出标有记号的鱼数为 $X$ ，则有

$$P\{ X = x\} = \frac{C_{r}^{x}C_{N - r}^{s - x}}{C_{N}^{s}}\overset{\text{ def }}{=}L(x;N),$$

用极大似然法来估计 $N$ ，即选取 $\widehat{N}(x)$ 使得

$$L(x;\widehat{N}(x)) = \max_{N}L(x;N),$$

因 $N$ 是正整数，直接对 $N$ 求导的方法不能用。为此，考虑比值

$$\frac{L(x;N)}{L(x;N - 1)} = \frac{N^{2} - (r + s)N + rs}{N^{2} - (r + s)N + Nx},$$

当 $Nx < rs$ ，即 $N < \frac{rs}{x}$ 时， $L(x;N) > L(x;N - 1)$ ；当 $N > \frac{rs}{x}$ 时， $L(x;N) < L(x;N - 1)$ 。因此， $L(x;N)$ 在 $N = \frac{rs}{x}$ 时取极大值，但是 $\frac{rs}{x}$ 不一定是整数，故取

$$\widehat{N}(x) = \left\lbrack \frac{rs}{x} \right\rbrack.$$

注 考虑到经过适当时间后,做了记号的鱼在湖中"均匀"分布,故应有 $\frac{N}{s} = \frac{r}{x}$ ,从而有 $N = \frac{rs}{x}$ .这里,从另一方面说明,极大似然估计就是看起来最像的那个值.

例 19.6 设总体 X 在 $\lbrack 0,\theta\rbrack$ 上服从均匀分布， $X_{1},X_{2},\cdots,X_{n}$ 为其样本，求 $\theta$ 的矩估计 ${\widehat{\theta}}_{M}$ 和极大似然估计 ${\widehat{\theta}}_{L}$ ，它们是否为 $\theta$ 的无偏估计？

解 因 $E(X) = \frac{\theta}{2}$ , 故 $\theta$ 的矩估计 ${\widehat{\theta}}_{M} = 2\overline{X}$ .

因为似然函数为

$$L(\theta) = \left\{ \begin{matrix}
\frac{1}{\theta^{n}}, & 0 \leq X_{1},X_{2},\ldots,X_{n} \leq \theta, \\
0, & \text{其他}
\end{matrix} \right.\  = \left\{ \begin{matrix}
\frac{1}{\theta^{n}}, & 0 \leq X_{(n)} \leq \theta, \\
0, & \text{其他},
\end{matrix} \right.\ $$

则有 $L(\theta) \leq L(X_{(n)})$ ，故 $\theta$ 的极大似然估计 ${\widehat{\theta}}_{L} = X_{(n)}$ .

因

$$E({\widehat{\theta}}_{M}) = 2E(\overline{X}) = 2 \cdot \frac{\theta}{2} = \theta,$$

故 ${\widehat{\theta}}_{M} = 2\overline{X}$ 是 $\theta$ 的无偏估计.

$X_{(n)}$ 的概率密度为

$$f_{X_{(n)}}(x;\theta) = \left\{ \begin{matrix}
n(\frac{x}{\theta})^{n - 1}\frac{1}{\theta}, & 0 \leq x \leq \theta, \\
0, & \text{其他}
\end{matrix} \right.\ $$

期望为

$$E({\widehat{\theta}}_{L}) = E(X_{(n)}) = \int_{0}^{\theta}xn\left( \frac{x}{\theta} \right)^{n - 1}\frac{1}{\theta}dx = \frac{n}{n + 1}\theta,$$

因此， ${\widehat{\theta}}_{L} = X_{(n)}$ 只是 $\theta$ 的渐近无偏估计。若令 $\widehat{\theta} = \frac{n + 1}{n}X_{(n)}$ ，则 $\widehat{\theta}$ 也是 $\theta$ 的无偏估计。

注 现在来讨论 ${\widehat{\theta}}_{M} = 2\overline{X}$ 和 $\widehat{\theta} = \frac{n + 1}{n}X_{(n)}$ 的优劣.

${\widehat{\theta}}_{M} = 2\overline{X}$ 和 $\widehat{\theta} = \frac{n + 1}{n}X_{(n)}$ 都是无偏估计. 下面计算其方差.

$$D_{\theta}({\widehat{\theta}}_{M}) = D(2\overline{X}) = 4D(\overline{X}) = 4\frac{\theta^{2}}{12n} = \frac{\theta^{2}}{3n},$$

$$D_{\theta}(\widehat{\theta}) = \left( \frac{n + 1}{n} \right)^{2}D_{\theta}(X_{(n)}),$$

$$E(X_{(n)}^{2}) = \int_{0}^{\theta}x^{2}n\left( \frac{x}{\theta} \right)^{n - 1}\frac{1}{\theta}dx = \frac{n}{n + 1}\theta^{2},$$

$$D_{\theta}(\widehat{\theta}) = \frac{(n + 1)^{2}}{n^{2}} \cdot \frac{n}{(n + 2)(n + 1)^{2}}\theta^{2} = \frac{1}{n(n + 2)}\theta^{2},$$

故 $\widehat{\theta}$ 优于 ${\widehat{\theta}}_{M}$ ，或者说 $\widehat{\theta}$ 较 ${\widehat{\theta}}_{M}$ 有效.

例 19.7 要测量某个桌子的长度 $\mu$ (未知), 独立测量 n 次, 结果为 $X_{1}$ , $X_{2},\cdots,X_{n}$ .

(1) 求样本分布；

(2) 给出桌子的长度 $\mu$ 的极大似然估计；

(3) 给出 $H_{0}:\mu = \mu_{0}$ vs $H_{1}:\mu \neq \mu_{0}$ 的检验统计量和拒绝域, 其中 $\mu_{0}$ 已知.

解（1）在测量人员和测量仪器正常情况下，由中心极限定理知，测量误差可以认为服从正态 $N(0,\sigma^{2})$ ，故有

$$\left\{ \begin{matrix}
X_{i} = \mu + \varepsilon_{i}, & i = 1,2,\ldots,n \\
\varepsilon_{i} \sim N(0,\sigma^{2}), & \text{且}\varepsilon_{1},\varepsilon_{2},\ldots,\varepsilon_{n}
\end{matrix} \right.\ $$

其中 $\varepsilon_{i}$ 是不可观察的随机误差. 由此得

$$X_{i} \sim N(\mu,\sigma^{2}),\quad i = 1,2,\ldots,n,$$

故样本密度函数为

$$f^{*}\left( x_{1},x_{2},\ldots,x_{n} \right) = \prod_{i = 1}^{n}\frac{1}{\sqrt{2\pi}\sigma}e^{- \frac{\left( x_{i} - \mu \right)^{2}}{2\sigma^{2}}} = (2\pi)^{- \frac{n}{2}}\sigma^{- n}e^{- \frac{1}{2\sigma^{2}}\sum_{i = 1}^{n}\left( x_{i} - \mu \right)^{2}},$$

$\sigma$ 表示测量仪器的精度,可以是已知,也可以是未知.

(2) 桌子的长度 $\mu$ 的极大似然估计 $\widehat{\mu} = \overline{X}$ .

(3) 当 $\sigma$ 已知时, $H_{0}$ 的检验统计量为 $U = \frac{\overline{X} - \mu_{0}}{\sigma/\sqrt{n}}$ , 拒绝域为 $|U| \geq u_{1 - \alpha/2}$ . 当 $\sigma$ 未知时， $H_{0}$ 的检验统计量为 $T = \frac{\overline{X} - \mu_{0}}{S/\sqrt{n}}$ ，拒绝域为 $|T| \geq t_{1 - \frac{\alpha}{2}}(n - 1)$ .

注 这里我们也可以讨论精度 $\sigma$ 的估计问题和检验问题.

例 19.8 设有 A, B 两物体, 其质量 $\mu_{1},\mu_{2}$ 未知. 用一台天平对物体 A 独立称量 $n_{1}$ 次, 其结果为 $X_{1},X_{2},\cdots,X_{n_{1}}$ , 用同一台天平对物体 B 独立称量 $n_{2}$ 次, 结果为 $Y_{1},Y_{2},\cdots,Y_{n_{2}}$ , 称重时, 天平有随机误差 $\varepsilon$ , 且 $\varepsilon \sim N(0,\sigma^{2})$ .

(1) 求 $\mu_{1},\mu_{2}$ 和 $\sigma^{2}$ 的极大似然估计 ${\widehat{\mu}}_{1},{\widehat{\mu}}_{2}$ 和 ${\widehat{\sigma}}^{2}$ .

(2) 求估计量 ${\widehat{\mu}}_{1},{\widehat{\mu}}_{2}$ 和 ${\widehat{\sigma}}^{2}$ 的均值, 它们是否为无偏估计?

(3) 设显著性水平为 $\alpha$ ，给出 $H_{0}:\mu_{1} = \mu_{2}$ vs $H_{1}:\mu_{1} \neq \mu_{2}$ 的检验方法.

解 (1) $\left\{ \begin{matrix}
X_{i} = \mu_{1} + \varepsilon_{1i}, & i = 1,2,\ldots,n_{1}, \\
\varepsilon_{1i} \sim N(0,\sigma^{2}), & \text{且}\varepsilon_{11},\varepsilon_{12},\ldots,\varepsilon_{1n_{1}}
\end{matrix} \right.\$ 相互独立， $\left\{ \begin{matrix}
Y_{i} = \mu_{2} + \varepsilon_{2i}, & i = 1,2,\ldots,n_{2}, \\
\varepsilon_{2i} \sim N(0,\sigma^{2}), & \text{且}\varepsilon_{21},\varepsilon_{22},\ldots,\varepsilon_{2n_{2}}
\end{matrix} \right.\$ 相互独立，

所以 $X_{1},X_{2},\cdots,X_{n_{1}} \sim N(\mu_{1},\sigma^{2}),Y_{1},Y_{2},\cdots,Y_{n_{2}} \sim N(\mu_{2},\sigma^{2})$ . 似然函数

$$\begin{matrix}
L(\mu_{1},\mu_{2},\sigma^{2}) = \prod_{i = 1}^{n_{1}}\frac{1}{\sqrt{2\pi}\sigma}e^{- \frac{(X_{i} - \mu_{1})^{2}}{2\sigma^{2}}}\prod_{i = 1}^{n_{2}}\frac{1}{\sqrt{2\pi}\sigma}e^{- \frac{(Y_{i} - \mu_{2})^{2}}{2\sigma^{2}}} \\
 = \left( \frac{1}{\sqrt{2\pi}} \right)^{n_{1} + n_{2}}(\sigma^{2})^{- \frac{n_{1} + n_{2}}{2}}e^{- \frac{1}{2\sigma^{2}}\left\lbrack \sum_{i = 1}^{n_{1}}(X_{i} - \mu_{1})^{2} + \sum_{i = 1}^{n_{2}}(Y_{i} - \mu_{2})^{2} \right\rbrack},
\end{matrix}$$

令

$$\frac{\partial\ln L}{\partial\mu_{1}}\overset{\text{ def }}{=}0,\quad\frac{\partial\ln L}{\partial\mu_{2}}\overset{\text{ def }}{=}0,\quad\frac{\partial\ln L}{\partial\sigma^{2}}\overset{\text{ def }}{=}0,$$

解得

$${\widehat{\mu}}_{1} = \overline{X},\quad{\widehat{\mu}}_{2} = \overline{Y},$$

$${\widehat{\sigma}}^{2} = \frac{\sum_{i = 1}^{n_{1}}(X_{i} - \overline{X})^{2} + \sum_{i = 1}^{n_{2}}(Y_{i} - \overline{Y})^{2}}{n_{1} + n_{2}} = \frac{(n_{1} - 1)S_{1}^{2} + (n_{2} - 1)S_{2}^{2}}{n_{1} + n_{2}}.$$

(2) 由于 $E({\widehat{\mu}}_{i}) = \mu_{i},i = 1,2,E({\widehat{\sigma}}^{2}) = \frac{n_{1} + n_{2} - 2}{n_{1} + n_{2}}\sigma^{2}$ ，故 ${\widehat{\mu}}_{i}$ 是 $\mu_{i}$ 的无偏估计 $(i = 1,2)$ ，而 ${\widehat{\sigma}}^{2}$ 是 $\sigma^{2}$ 的有偏估计。

(3) 检验统计量

$$T = \frac{\bar{X} - \bar{Y}}{S_{w}\sqrt{\frac{1}{n_{1}} + \frac{1}{n_{2}}}},\quad S_{w}^{2} = \frac{(n_{1} - 1)S_{1}^{2} + (n_{2} - 1)S_{2}^{2}}{n_{1} + n_{2} - 2},$$

拒绝域为 $|T| \geq t_{1 - \frac{\alpha}{2}}(n_{1} + n_{2} - 2)$ .

例 19.9 设总体 X 服从瑞利(Rayleigh)分布, 其密度为

$$f(x;\sigma^{2}) = \left\{ \begin{matrix}
\frac{x}{\sigma^{2}}e^{- \frac{x^{2}}{2\sigma^{2}}}, & x > 0, \\
0, & x \leq 0,
\end{matrix} \right.\ $$

$\sigma > 0$ 未知， $X_{1},X_{2},\cdots,X_{n}$ 为其样本.

(1) 求 $\sigma^{2}$ 的极大似然估计 ${\widehat{\sigma}}^{2}$ ;

(2) 求 $E({\widehat{\sigma}}^{2})$ ;

(3) 给出 $\sigma^{2}$ 的置信水平为 $1 - \alpha$ 的双侧置信区间；

（4）在显著性水平 $\alpha$ 下，给出 $H_{0}:\sigma^{2} \leq \sigma_{0}^{2}$ vs $H_{1}:\sigma^{2} > \sigma_{0}^{2}$ 的检验统计量和拒绝域.

解（1）似然函数

$$L\left( \sigma^{2} \right) = \prod_{i = 1}^{n}\frac{X_{i}}{\sigma^{2}}e^{- \frac{x_{i}^{2}}{2\sigma^{2}}} = \left( \prod_{i = 1}^{n}X_{i} \right)\left( \sigma^{2} \right)^{- n}e^{- \frac{1}{2\sigma^{2}}\sum_{i = 1}^{n}x_{i}^{2}},$$

似然方程

$$\frac{\partial\ln L(\sigma^{2})}{\partial\sigma^{2}} = - \frac{n}{\sigma^{2}} + \frac{1}{2\sigma^{4}}\sum_{i = 1}^{n}X_{i}^{2}\overset{def}{=}0,$$

解得 ${\widehat{\sigma}}^{2} = \frac{1}{2n}\sum_{i = 1}^{n}X_{i}^{2}$ .

(2) 因 $\frac{2n{\widehat{\sigma}}^{2}}{\sigma^{2}} = \frac{\sum_{i = 1}^{n}X_{i}^{2}}{\sigma^{2}} \sim \chi^{2}(2n)$ , 所以 $E({\widehat{\sigma}}^{2}) = \sigma^{2}$ .

(3) 取 $\frac{\sum_{i = 1}^{n}X_{i}^{2}}{\sigma^{2}}$ 为枢轴变量, 置信区间为 $\left\lbrack \frac{\sum_{i = 1}^{n}X_{i}^{2}}{\chi_{1 - \frac{\alpha}{2}}^{2}(2n)},\frac{\sum_{i = 1}^{n}X_{i}^{2}}{\chi_{\frac{\alpha}{2}}^{2}(2n)} \right\rbrack$

(4) 检验统计量 $\chi^{2} = \frac{\sum_{i = 1}^{n}X_{i}^{2}}{\sigma_{0}^{2}}$ ，拒绝域 $\chi^{2} = \frac{\sum_{i = 1}^{n}X_{i}^{2}}{\sigma_{0}^{2}} \geq \chi_{1 - \alpha}^{2}(2n)$ .

例19.10 设总体 $X$ 的密度为

$$f(x;\theta) = \left\{ \begin{matrix}
\frac{\theta}{x^{2}}, & x \geq \theta, \\
0, & x < \theta,
\end{matrix} \right.\ $$

其中 $\theta > 0$ 未知， $X_{1},X_{2},\cdots,X_{n}$ 为样本.

(1) 求 $\theta$ 的极大似然估计 ${\widehat{\theta}}_{L}$ ;

(2) 求 $c_{n}$ 使得 $\widehat{\theta} = c_{n}{\widehat{\theta}}_{L}$ 是 $\theta$ 的无偏估计；

(3) 求 $d_{n}$ 使得 $(d_{n}X_{(1)},X_{(1)})$ 是 $\theta$ 的置信水平为 $1 - \alpha$ 的置信区间；

(4) 对于检验问题 $H_{0}:\theta = 2$ vs $H_{1}:\theta > 2$ ，取 $H_{0}$ 的拒绝域

$$V = \{(x_{1},x_{2},\ldots,x_{n}):x_{(1)} \geq 3\},$$

求犯第一类错误的概率 $\alpha$ .

解（1）似然函数

$$L(\theta) = \frac{\theta^{n}}{\prod_{i = 1}^{n}X_{i}^{2}},\quad\theta \leq X_{(1)},$$

故 ${\widehat{\theta}}_{L} = X_{(1)}$

(2) $X_{(1)}$ 的密度和期望分别为
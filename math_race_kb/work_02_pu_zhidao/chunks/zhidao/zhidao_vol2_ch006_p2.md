chars=11268 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 非数学类模拟试题 1 参考解答 | part=2/3
即 Y 服从参数为 $\lambda p$ 的泊松分布.

九、(8 分) 解 先求矩估计. 因

$$\begin{matrix}
E(X) = \int_{\mu}^{\infty}x\frac{1}{\theta}e^{- \frac{x - \mu}{\theta}}dx = \theta + \mu, \\
E(X^{2}) = \int_{\mu}^{\infty}x^{2}\frac{1}{\theta}e^{- \frac{x - \mu}{\theta}}dx = 2\theta^{2} + \mu^{2} + 2\theta\mu, \\
D(X) = E(X^{2}) - \lbrack E(X)\rbrack^{2} = \theta^{2},
\end{matrix}$$

按矩法，令 $\left\{ \begin{matrix}
\overline{X} = \theta + \mu, \\
S_{n}^{2} = \theta^{2},
\end{matrix} \right.\$ 解得矩估计 ${\widehat{\mu}}_{M} = \overline{X} - {\widehat{\theta}}_{M},{\widehat{\theta}}_{M} = S_{n}$ ，其中 $S_{n}^{2} = \frac{1}{n}\sum_{i = 1}^{n}(X_{i} - \overline{X})^{2}$ .

再求极大似然估计．似然函数为

$$L(\mu,\theta) = \prod_{i = 1}^{n}\frac{1}{\theta}e^{- \frac{X_{i} - \mu}{\theta}} = \left( \frac{1}{\theta} \right)^{n}e^{- \frac{1}{\theta}\sum_{i = 1}^{n}(X_{i} - \mu)},\quad X_{(1)} > \mu,$$

对任何固定的 $\theta$ ，有

$$L(\mu,\theta) = \left( \frac{1}{\theta} \right)^{n}e^{- \frac{1}{\theta}\sum_{i = 1}^{n}(X_{i} - \mu)} \leq \left( \frac{1}{\theta} \right)^{n}e^{- \frac{1}{\theta}\sum_{i = 1}^{n}(X_{i} - X_{(1)})} = L(X_{(1)},\theta),$$

故 $\mu$ 的极大似然估计为 ${\widehat{\mu}}_{L} = X_{(1)} = \min(X_{1},X_{2},\cdots,X_{n})$ ；为求 $\theta$ 的极大似然估计，解似然方程

$$\frac{\partial\ln L(X_{(1)},\theta)}{\partial\theta} = - \frac{n}{\theta} + \frac{1}{\theta^{2}}\sum_{i = 1}^{n}(X_{i} - X_{(1)}) = 0,$$

得 $\theta$ 的极大似然估计为 ${\widehat{\theta}}_{L} = \frac{1}{n}\sum_{i = 1}^{n}(X_{i} - X_{(1)}) = \overline{X} - X_{(1)}$ .

## 非数学类模拟试题2

## 一、解答下列各题(每小题8分,共24分)

1.  求极限 $\lim_{x \rightarrow + \infty}\left\{ \frac{e}{2}x + x^{2}\left\lbrack \left( 1 + \frac{1}{x} \right)^{x} - e \right\rbrack \right\}$ .

2.  已知 $u = 1 + \frac{x^{3}}{3!} + \frac{x^{6}}{6!} + \frac{x^{9}}{9!} + \cdots,v = x + \frac{x^{4}}{4!} + \frac{x^{7}}{7!} + \frac{x^{10}}{10!} + \cdots,w = \frac{x^{2}}{2!} + \frac{x^{5}}{5!} + \frac{x^{8}}{8!} + \cdots$ ，证明：

$$u^{3} + v^{3} + w^{3} - 3uvw = 1.$$

3.  设对于任意实数 $x$ ，函数 $f(x)$ 满足 $f'(x) = f(1 - x),f(0) = 1$ ，求 $f(x)$ 。

二、(10 分) 在球面 $x^{2} + y^{2} + z^{2} = 1$ 上以点 $A(1,0,0),B(0,1,0),C\left( \frac{1}{\sqrt{2}},0,\frac{1}{\sqrt{2}} \right)$ 为顶点的球面三角形 $ABC(\widehat{AB},\widehat{BC},\widehat{CA}$ 均为圆弧)，设其面密度为 $\rho = x^{2} + z^{2}$ ，试求此球面三角形的质量。

三、(10 分) 设 $D = \{(x,y) \mid x \geq 0,y \geq 0\}$ , 证明: $\frac{x^{2} + y^{2}}{4} \leq e^{x + y - 2},(x,y) \in D$ .

四、(10 分) 设函数 $f(x)$ 在区间 $(a,b)$ 上有定义, 如果对于任意 $x_{1},x_{2} \in (a,b)$ 及任意实数 $\lambda \in \lbrack 0,1\rbrack$ , 恒有

$$\lambda f(x_{1}) + (1 - \lambda)f(x_{2}) \leq f\lbrack\lambda x_{1} + (1 - \lambda)x_{2}\rbrack,$$

则称 $f(x)$ 为区间 $(a,b)$ 上的凸函数. 证明：在 $(a,b)$ 内可导的函数 $f(x)$ 为凸函数的充分必要条件是对任意 $x_{1},x_{2} \in (a,b)$ ，都有

$$f(x_{2}) \leq f(x_{1}) + f'(x_{1})(x_{2} - x_{1}).$$

五、(10分) 设函数 $f(x)$ 在 $\mathbb{R}$ 上有定义，在任意闭区间 $\lbrack a,b\rbrack$ 上可积，且对任意实数 $x,y$ ，满足

$$f(x + y) = f(x) + f(y) + xy(x + y),$$

已知 $f(1) = \frac{2}{3}$ , 求 $f(x)$ .

六、(10分) 设 A, B 为 n 阶实正定阵，证明：存在可逆阵 P，使 $P^{T}AP = E$ 且 $P^{T}BP = \text{diag}(\lambda_{1},\lambda_{2},\cdots,\lambda_{n})$ ，其中， $\lambda_{1} \geq \lambda_{2} \geq \cdots \geq \lambda_{n} > 0$ 为 $|\lambda A - B| = 0$ 的 n 个实根.

七、(10 分) 设 A 相似于对角阵, $\lambda_{0}$ 是 A 的特征值, $X_{0}$ 是 A 对应于 $\lambda_{0}$ 的特征向量. 证明:

(1) $r(A - \lambda_{0}E)^{2} = r(A - \lambda_{0}E)$ ;

(2) 不存在 Y, 使 $(\mathbf{A} - \lambda_{0}\mathbf{E})\mathbf{Y} = \mathbf{X}_{0}$ .

八、(8 分) 投掷一枚非均匀的硬币, 已知出现正面的概率为 $p$ , 求在 $n$ 次投掷试验中正面出现偶数次的概率.

九、（8分）设有 k 个事件 $A_{1},A_{2},\cdots,A_{k}$ 两两互不相容，出现的概率分别为 $p_{1},p_{2},\cdots,p_{k}$ ，其中 $\sum_{i = 1}^{k}p_{i} = 1$ 。在 n 次独立重复试验中，有 $n_{i}$ 次出现事件 $A_{i}(i = 1,2,\cdots,k),\sum_{i = 1}^{k}n_{i} = n$ 。求 $p_{1},p_{2},\cdots,p_{k}$ 的极大似然估计。

## 非数学类模拟试题 2 参考解答

## 一、解答下列各题(每小题8分,共24分)

## 1. 解 由泰勒公式

$$\begin{aligned}
\left( 1 + \frac{1}{x} \right)^{x} & = e^{x\ln\left( 1 + \frac{1}{x} \right)} = e^{x\left\lbrack \frac{1}{x} - \frac{1}{2x^{2}} + \frac{1}{3x^{3}} + o\left( \frac{1}{x^{3}} \right) \right\rbrack} = e^{1 - \frac{1}{2x} + \frac{1}{3x^{2}} + o\left( \frac{1}{x^{2}} \right)} \\
 & = e\left\{ 1 - \frac{1}{2x} + \frac{1}{3x^{2}} + o\left( \frac{1}{x^{2}} \right) + \frac{1}{2!}\left\lbrack - \frac{1}{2x} + \frac{1}{3x^{2}} + o\left( \frac{1}{x^{2}} \right) \right\rbrack^{2} + o\left( \frac{1}{x^{2}} \right) \right\} \\
 & = e - \frac{e}{2} \cdot \frac{1}{x} + \frac{11}{24}e \cdot \frac{1}{x^{2}} + o\left( \frac{1}{x^{2}} \right),
\end{aligned}$$

从而有， $x^{2}\left\lbrack \left( 1 + \frac{1}{x} \right)^{x} - e \right\rbrack = - \frac{e}{2}x + \frac{11}{24}e + o(1)$ ，所以

$$\lim_{x \rightarrow + \infty}\left\{ \frac{e}{2}x + x^{2}\left\lbrack \left( 1 + \frac{1}{x} \right)^{x} - e \right\rbrack \right\} = \lim_{x \rightarrow + \infty}\left\lbrack \frac{e}{2}x - \frac{e}{2}x + \frac{11}{24}e + o(1) \right\rbrack = \frac{11}{24}e.$$

2.  解 设 $f(x) = u^{3} + v^{3} + w^{3} - 3uvw$ ，则

$$f'(x) = 3u^{2}u' + 3v^{2}v' + 3w^{2}w' - 3u'vw - 3uv'w - 3uvw',$$

根据已知条件， $u' = w,v' = u,w' = v$ ，因此，

$$f'(x) = 3u^{2}w + 3v^{2}u + 3w^{2}v - 3vw^{2} - 3u^{2}w - 3uv^{2} \equiv 0,$$

则 $f(x) \equiv C$ （其中 $C$ 为常数），取 $x = 0$ 得， $C = 1$ ，即

$$u^{3} + v^{3} + w^{3} - 3uvw = 1.$$

3.  解 由 $f'(x) = f(1 - x)$ 知， $f'(1 - x) = f\lbrack 1 - (1 - x)\rbrack = f(x)$ ，且 $f''(x) = - f'(1 - x) = - f(x),$

即可得微分方程 $f''(x) + f(x) = 0$ ，解得 $f(x) = C_{1}\cos x + C_{2}\sin x$ .

由已知 $f(0) = 1$ 得， $C_{1} = 0$ ，又 $f'(1) = f(0) = 1$ ，得 $- C_{1}\sin 1 + C_{2}\cos 1 = 1$ ，即 $C_{2} = \frac{1 + \sin 1}{\cos 1}$ ，故 $f(x) = \cos x + \frac{1 + \sin 1}{\cos 1}\sin x.$

二、(10 分) 解 过原点 O 及点 B, C 的平面方程为 x = z，于是， $\widehat{BC}$ 的方程为

$$\left\{ \begin{matrix}
x^{2} + y^{2} + z^{2} = 1, \\
x = z,
\end{matrix} \right.\ $$

它在 $xOy$ 面的投影为

$$L:\left\{ \begin{matrix}
2x^{2} + y^{2} = 1, \\
z = 0,
\end{matrix} \right.\ $$

令球面三角形 ABC 表示的曲面为 S，则其质量为

$$m = \iint_{S}^{}(x^{2} + z^{2})dS.$$

记 $xOy$ 平面上由 $x^{2} + y^{2} = 1,2x^{2} + y^{2} = 1$ 及 $x$ 轴所围的区域为 $D$ ，则

$D$ 可表示为 $\left\{ \begin{matrix}
0 \leq y \leq 1, \\
\sqrt{\frac{1 - y^{2}}{2}} \leq x \leq \sqrt{1 - y^{2}},
\end{matrix} \right.\$

故

$$m = \iint_{D}^{}\frac{1 - y^{2}}{\sqrt{1 - x^{2} - y^{2}}}dxdy = \int_{0}^{1}(1 - y^{2})dy\int_{\sqrt{\frac{1 - y^{2}}{2}}}^{\sqrt{1 - y^{2}}}\frac{1}{\sqrt{1 - y^{2} - x^{2}}}dx = \frac{\pi}{6}.$$

三、(10 分) 证 问题转化为求 $f(x,y) = (x^{2} + y^{2})e^{- x - y}$ 在 $D$ 的最大值.

对于函数 $f(x,y)$ ，有 $f(0,0) = 0,f(x,y) \geq 0,\lim_{\begin{matrix}
x \rightarrow + \infty \\
y \rightarrow + \infty
\end{matrix}}f(x,y) = 0$ ，且

$$\forall y \geq 0,\quad\lim_{x \rightarrow + \infty}f(x,y) = 0;$$

$$\forall x \geq 0,\quad\lim_{y \rightarrow + \infty}f(x,y) = 0.$$

令

$$f_{x}' = (2x - x^{2} - y^{2})e^{- x - y} = 0,\quad f_{y}' = (2y - x^{2} - y^{2})e^{- x - y} = 0,$$

得

$$\left\{ \begin{matrix}
2x - x^{2} - y^{2} = 0, \\
2y - x^{2} - y^{2} = 0,
\end{matrix} \Rightarrow x = y \Rightarrow \left\{ \begin{matrix}
x - x^{2} = 0, & x > 0, \\
y - y^{2} = 0, & y > 0,
\end{matrix} \right.\  \right.\ $$

得唯一驻点(1,1), $f(1,1) = 2e^{- 2}$ .

在 $x$ 轴上， $f(x,0) = x^{2}e^{- x}$ ，令 $f_{x}'(x,0) = (2x - x^{2})e^{- x} = 0$ ，得唯一驻点 $x = 2,f(2,0) = 4e^{- 2}$ . 同理， $f(0,2) = 4e^{- 2}$ . 于是， $\max_{(x,y) \in D}f(x,y) = 4e^{- 2}$ ，所以 $f(x,y) \leq 4e^{- 2}$ ，即 $\frac{x^{2} + y^{2}}{4} \leq e^{x + y - 2},(x,y) \in D$ .

四、(10分)证 必要性 设 $f(x)$ 为区间 $(a,b)$ 上的凸函数, 则对于任意 $x_{1},x_{2} \in (a,b)$ 及任意实数 $\lambda \in (0,1)$ , 有

$$\lambda f(x_{2}) + (1 - \lambda)f(x_{1}) \leq f\lbrack\lambda x_{2} + (1 - \lambda)x_{1}\rbrack,$$

于是

$$f(x_{2}) - f(x_{1}) \leq \frac{f\lbrack x_{1} + \lambda(x_{2} - x_{1})\rbrack - f(x_{1})}{\lambda}.$$

由于 $f(x)$ 在 $(a,b)$ 内可导，故上式两边同时令 $\lambda \rightarrow 0^{+}$ ，得

$$\begin{aligned}
f(x_{2}) - f(x_{1}) & \leq \lim_{\lambda \rightarrow 0^{+}}\frac{f\lbrack x_{1} + \lambda(x_{2} - x_{1})\rbrack - f(x_{1})}{\lambda} \\
 & = \lim_{\lambda \rightarrow 0^{+}}\frac{f\lbrack x_{1} + \lambda(x_{2} - x_{1})\rbrack - f(x_{1})}{\lambda(x_{2} - x_{1})} \cdot (x_{2} - x_{1}) \\
 & = f'(x_{1})(x_{2} - x_{1}),
\end{aligned}$$

所以

$$f(x_{2}) \leq f(x_{1}) + f'(x_{1})(x_{2} - x_{1}).$$

充分性 如果对于任意 $x_{1},x_{2} \in (a,b)$ , 有

$$f(x_{2}) \leq f(x_{1}) + f'(x_{1})(x_{2} - x_{1}),$$

则对于任意 $\lambda \in \lbrack 0,1\rbrack$ ，取 $x = \lambda x_{1} + (1 - \lambda)x_{2} \in (a,b)$ ，从而

$$\begin{matrix}
f(x_{1}) \leq f(x) + f'(x)(x_{1} - x), \\
f(x_{2}) \leq f(x) + f'(x)(x_{2} - x),
\end{matrix}$$

上述两式分别乘以 $\lambda$ 和 $(1 - \lambda)$ 后，相加得

$$\begin{aligned}
 & \lambda f(x_{1}) + (1 - \lambda)f(x_{2}) \leq f(x) + f'(x)\lbrack\lambda x_{1} + (1 - \lambda)x_{2} - x\rbrack \\
 & \quad\quad = f(x) = f\lbrack\lambda x_{1} + (1 - \lambda)x_{2}\rbrack,
\end{aligned}$$

所以， $f(x)$ 为区间 $(a,b)$ 上的凸函数.

五、(10 分) 解 记 $\int_{0}^{1}f(t)dt = a$ ，对任意固定的 $x$ ，将题设等式在区间 $\lbrack 0,1\rbrack$ 上对 $y$ 求积分，有

$$\int_{0}^{1}f(x + y)dy = f(x) + a + \frac{x}{3} + \frac{x^{2}}{2}.$$

令 $x + y = t$ ，得 $\int_{0}^{1}f(x + y)dy = \int_{x}^{x + 1}f(t)dt$ ，于是

$$\int_{x}^{x + 1}f(t)dt = f(x) + a + \frac{x}{3} + \frac{x^{2}}{2}.$$

由已知条件可推得 $f(x)$ 连续且可导，对 x 求导得

$$f(x + 1) - f(x) = f'(x) + x + \frac{1}{3},$$

又在题设等式中令 $y = 1$ 得 $f(x + 1) - f(x) = f(1) + x + x^{2}$ ，代入上式整理得

$$f'(x) = \left\lbrack f(1) - \frac{1}{3} \right\rbrack + x^{2} = x^{2} + \frac{1}{3},$$

从而

$$f(x) = \frac{1}{3}x + \frac{1}{3}x^{3} + C.$$

又显然有 $f(0) = 0$ ，所以 $C = 0$ ，所以

$$f(x) = \frac{1}{3}x + \frac{1}{3}x^{3},\quad x \in \mathbb{R}.$$

六、(10分)证 因 $\mathbf{A}$ 正定，故存在可逆矩阵 $P_{1}$ ，使 $P_{1}^{T}AP_{1} = E$ ；因 $\mathbf{B}$ 正定，故存在可逆矩阵 $P_{2}$ ，使 $B = P_{2}^{T}P_{2}$ ，于是 $P_{1}^{T}BP_{1} = P_{1}^{T}P_{2}^{T}P_{2}P_{1} = (P_{2}P_{1})^{T}(P_{2}P_{1})$ 。

易见 $P_{1}^{T}BP_{1}$ 为正定矩阵，不妨设它的特征值为 $\lambda_{1} \geq \lambda_{2} \geq \cdots \geq \lambda_{n} > 0$ ，则

$$\left| \lambda E - P_{1}^{T}BP_{1} \right| = \left| \lambda P_{1}^{T}AP - P_{1}^{T}BP_{1} \right| = \left| P_{1} \right|^{T}|\lambda A - B|\left| P_{1} \right|,$$

故 $|\lambda E - P_{1}^{T}BP_{1}| = 0 \Leftrightarrow |\lambda A - B| = 0$ ，即 $\lambda_{1} \geq \lambda_{2} \geq \cdots \geq \lambda_{n} > 0$ 为 $|\lambda A - B| = 0$ 的几个实根。由 $P_{1}^{T}BP_{1}$ 为正定阵，知其为实对称矩阵，所以存在正交矩阵 $Q$ ，使

$$\mathbf{Q}^{T}\left( \mathbf{P}_{1}^{T}\mathbf{B}\mathbf{P}_{1} \right)\mathbf{Q} = diag\left( \lambda_{1},\lambda_{2},\ldots,\lambda_{n} \right).$$

令 $P = P_{1}Q$ ，则

$$\mathbf{P}^{T}\mathbf{AP} = \mathbf{E},\mathbf{P}^{T}\mathbf{BP} = diag\left( \lambda_{1},\lambda_{2},\ldots,\lambda_{n} \right).$$

七、(10分)证 (1) 设 $\mathbf{A}$ 相似于对角阵 $\mathbf{\Lambda},\mathbf{\Lambda}$ 的对角元为 $\mathbf{A}$ 的特征值 $\lambda_{0},\lambda_{1},\ldots,\lambda_{n - 1}$ , 即存在可逆矩阵 $P = (X_{0},X_{1},\ldots,X_{n - 1})$ ，使得

$$\mathbf{P}^{- 1}\mathbf{AP} = diag\left( \lambda_{0},\lambda_{1},\ldots,\lambda_{n - 1} \right) = \mathbf{\Lambda},$$

即满足

$$\mathbf{A}\mathbf{X}_{i} = \lambda_{i}\mathbf{X}_{i},\quad\mathbf{X}_{i} \neq \mathbf{0},\quad i = 0,1,\ldots,n - 1,$$

于是，

$$\begin{aligned}
(\mathbf{A} - \lambda_{0}\mathbf{E}) & = \mathbf{P}\mathbf{\Lambda}\mathbf{P}^{- 1} - \lambda_{0}\mathbf{P}\mathbf{P}^{- 1} = \mathbf{P}(\mathbf{\Lambda} - \lambda_{0}\mathbf{E})\mathbf{P}^{- 1} \\
 & = \mathbf{P}diag(0,\lambda_{1} - \lambda_{0},\ldots,\lambda_{n - 1} - \lambda_{0})\mathbf{P}^{- 1},
\end{aligned}$$

从而

$$(A - \lambda_{0}E)^{2} = Pdiag(0,(\lambda_{1} - \lambda_{0})^{2},\ldots,(\lambda_{n - 1} - \lambda_{0})^{2})P^{- 1}.$$

由于 $\lambda_{i} - \lambda_{0} = 0$ 的充分必要条件是 $(\lambda_{i} - \lambda_{0})^{2} = 0$ ，所以，
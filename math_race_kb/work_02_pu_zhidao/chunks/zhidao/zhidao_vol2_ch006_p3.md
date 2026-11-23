chars=2718 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 非数学类模拟试题 1 参考解答 | part=3/3
$$\begin{aligned}
\mathbf{r}(\mathbf{A} - \lambda_{0}\mathbf{E}^{2}) & = \mathbf{r}(\mathbf{P}diag(0,(\lambda_{1} - \lambda_{0})^{2},\ldots,(\lambda_{n - 1} - \lambda_{0})^{2})\mathbf{P}^{- 1}) \\
 & = \mathbf{r}(diag(0,(\lambda_{1} - \lambda_{0})^{2},\ldots,(\lambda_{n - 1} - \lambda_{0})^{2})) \\
 & = \mathbf{r}(diag(0,\lambda_{1} - \lambda_{0},\ldots,\lambda_{n - 1} - \lambda_{0})) \\
 & = \mathbf{r}(\mathbf{P}diag(0,\lambda_{1} - \lambda_{0},\ldots,\lambda_{n - 1} - \lambda_{0})\mathbf{P}^{- 1}) \\
 & = \mathbf{r}(\mathbf{A} - \lambda_{0}\mathbf{E}).
\end{aligned}$$

(2) 用反证法. 假设存在 Y, 使得 $(A - \lambda_{0}E)Y = X_{0}$ , 由于 $AX_{0} = \lambda_{0}X_{0}$ , 即

$$(A - \lambda_{0}E)X_{0} = 0,\quad X_{0} \neq 0,$$

将 $X_{0} = (A - \lambda_{0}E)Y$ 代入，得 $(A - \lambda_{0}E)^{2}Y = 0$ ，根据(1)题， $\mathbf{r}(A - \lambda_{0}E)^{2} = \mathbf{r}(A - \lambda_{0}E)$ ，可知 $(A - \lambda_{0}E)^{2}X = 0$ 与 $(A - \lambda_{0}E)X = 0$ 为同解方程组。因此，若存在 $Y$ ，使 $(A - \lambda_{0}E)Y = X_{0}$ ，即 $(A - \lambda_{0}E)^{2}Y = 0$ 时，也有 $(A - \lambda_{0}E)Y = 0$ ，这与 $(A - \lambda_{0}E)Y = X_{0} \neq 0$ 矛盾。所以，不存在 $Y$ ，使 $(A - \lambda_{0}E)Y = X_{0}$ 。

八、(8分)解 记 $A_{k}$ 为"在 $k$ 次投掷中硬币正面出现偶数次"的事件， ${\overline{A}}_{k}$ 为 $A_{k}$ 的对立事件，设 $p_{k} = P(A_{k})$ ，则 $P({\overline{A}}_{k}) = 1 - p_{k}$ ，且条件概率

$$P(A_{k} \mid A_{k - 1}) = 1 - p,P(A_{k} \mid {\overline{A}}_{k - 1}) = p,$$

由全概率公式得

$$\begin{aligned}
p_{k} & = P(A_{k} \mid A_{k - 1})P(A_{k - 1}) + P(A_{k} \mid {\overline{A}}_{k - 1})P({\overline{A}}_{k - 1}) \\
 & = (1 - p)p_{k - 1} + p(1 - p_{k - 1}),
\end{aligned}$$

即

$$p_{k} = p + p_{k - 1}(1 - 2p),$$

此等式可表示成如下形式

$$p_{k} - \frac{1}{2} = (1 - 2p)\left( p_{k - 1} - \frac{1}{2} \right),$$

取 $k = 1,2,\cdots,n$ ，得 n 个等式，且左右两端依次相乘得

$$p_{n} - \frac{1}{2} = (1 - 2p)^{n}\left( p_{0} - \frac{1}{2} \right),$$

因 $p_{0} = 1$ ，则所求概率为

$$p_{n} = \frac{1}{2}\lbrack 1 + (1 - 2p)^{n}\rbrack.$$

九、(8 分) 解 似然函数

$$L(p_{1},p_{2},\ldots,p_{k}) = \frac{n!}{n_{1}!n_{2}!\cdots n_{k}!}\prod_{i = 1}^{k}p_{i}^{n_{i}}\overset{\text{ def }}{=}c\left( \prod_{i = 1}^{k - 1}p_{i}^{n_{i}} \right)\left( 1 - \sum_{j = 1}^{k - 1}p_{j} \right)^{n_{k}},$$

$$\ln L = \ln c + \sum_{i = 1}^{k - 1}n_{i}\ln p_{i} + n_{k}\ln\left( 1 - \sum_{j = 1}^{k - 1}p_{j} \right),$$

似然方程为

$$\frac{\partial\ln L}{\partial p_{j}} = \frac{n_{j}}{p_{j}} - \frac{n_{k}}{1 - \sum_{i = 1}^{k - 1}p_{i}} = \frac{n_{j}}{p_{j}} - \frac{n_{k}}{p_{k}}\overset{\text{ def }}{=}0,\quad j = 1,2,\ldots,k - 1,$$

由此得

$$p_{k}n_{j} = n_{k}p_{j},\quad j = 1,2,\ldots,k,$$

$$p_{k}\sum_{j = 1}^{k}n_{j} = n_{k}\sum_{j = 1}^{k}p_{j},$$

$${\widehat{p}}_{k} = \frac{n_{k}}{n},$$

$${\widehat{p}}_{j\backslash} = \frac{n_{j}}{n},\quad j = 1,2,\ldots,k - 1,k,$$

即事件出现的频率是其概率的极大似然估计.
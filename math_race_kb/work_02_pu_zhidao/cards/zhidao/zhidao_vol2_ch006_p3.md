# 卡片: zhidao_vol2_ch006_p3
来源书名: 《大学数学竞赛指导》
章节: 非数学类模拟试题 1 参考解答
卷/分册: vol2 | 片段: _p3
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
\mathbf{r}(\mathbf{A} - \lambda_{0}\mathbf{E}^{2}) & = \mathbf{r}(\mathbf{P}diag(0,(\lambda_{1} - \lambda_{0})^{2},\ldots,(\lambda_{n - 1} - \lambda_{0})^{2})\mathbf{P}^{- 1}) \\
 & = \mathbf{r}(diag(0,(\lambda_{1} - \lambda_{0})^{2},\ldots,(\lambda_{n - 1} - \lambda_{0})^{2})) \\
 & = \mathbf{r}(diag(0,\lambda_{1} - \lambda_{0},\ldots,\lambda_{n - 1} - \lambda_{0})) \\
 & = \mathbf{r}(\mathbf{P}diag(0,\lambda_{1} - \lambda_{0},\ldots,\lambda_{n - 1} - \lambda_{0})\mathbf{P}^{- 1}) \\
 & = \mathbf{r}(\mathbf{A} - \lambda_{0}\mathbf{E}).
\end{aligned}
$$
- $(A - \lambda_{0}E)X_{0} = 0,\quad X_{0} \neq 0,$
- $P(A_{k} \mid A_{k - 1}) = 1 - p,P(A_{k} \mid {\overline{A}}_{k - 1}) = p,$
- $$
\begin{aligned}
p_{k} & = P(A_{k} \mid A_{k - 1})P(A_{k - 1}) + P(A_{k} \mid {\overline{A}}_{k - 1})P({\overline{A}}_{k - 1}) \\
 & = (1 - p)p_{k - 1} + p(1 - p_{k - 1}),
\end{aligned}
$$
- $p_{k} = p + p_{k - 1}(1 - 2p),$
- $p_{k} - \frac{1}{2} = (1 - 2p)\left( p_{k - 1} - \frac{1}{2} \right),$
- $p_{n} - \frac{1}{2} = (1 - 2p)^{n}\left( p_{0} - \frac{1}{2} \right),$
- $p_{n} = \frac{1}{2}\lbrack 1 + (1 - 2p)^{n}\rbrack.$
- $L(p_{1},p_{2},\ldots,p_{k}) = \frac{n!}{n_{1}!n_{2}!\cdots n_{k}!}\prod_{i = 1}^{k}p_{i}^{n_{i}}\overset{\text{ def }}{=}c\left( \prod_{i = 1}^{k - 1}p_{i}^{n_{i}} \right)\left( 1 - \sum_{j = 1}^{k - 1}p_{j} \right)^{n_{k}},$
- $\ln L = \ln c + \sum_{i = 1}^{k - 1}n_{i}\ln p_{i} + n_{k}\ln\left( 1 - \sum_{j = 1}^{k - 1}p_{j} \right),$
- $\frac{\partial\ln L}{\partial p_{j}} = \frac{n_{j}}{p_{j}} - \frac{n_{k}}{1 - \sum_{i = 1}^{k - 1}p_{i}} = \frac{n_{j}}{p_{j}} - \frac{n_{k}}{p_{k}}\overset{\text{ def }}{=}0,\quad j = 1,2,\ldots,k - 1,$
- $p_{k}n_{j} = n_{k}p_{j},\quad j = 1,2,\ldots,k,$
- $p_{k}\sum_{j = 1}^{k}n_{j} = n_{k}\sum_{j = 1}^{k}p_{j},$
- ${\widehat{p}}_{k} = \frac{n_{k}}{n},$
- ${\widehat{p}}_{j\backslash} = \frac{n_{j}}{n},\quad j = 1,2,\ldots,k - 1,k,$

## 二级结论与解题套路
(待提炼: 本切片未检测到显式二级结论/解题套路)

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 2792 | 切片: zhidao_vol2_ch006_p3*
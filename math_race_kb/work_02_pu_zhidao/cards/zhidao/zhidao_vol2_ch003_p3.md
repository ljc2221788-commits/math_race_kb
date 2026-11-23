# 卡片: zhidao_vol2_ch003_p3
来源书名: 《大学数学竞赛指导》
章节: 若尔当标准形
卷/分册: vol2 | 片段: _p3
映射模块: 线性代数(超出M1-M8)

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
 \mid \lambda E - AB \mid = & \mid \lambda E - Q^{T}QB \mid = \mid \lambda E - Q^{T}(QBQ^{T})(Q^{T})^{- 1} \mid \\
 = & \mid Q^{T} \mid \mid \lambda E - QBQ^{T} \mid \mid (Q^{T})^{- 1} \mid = \mid \lambda E - QBQ^{T} \mid .
\end{aligned}
$$
- $$
\begin{aligned}
 \mid \lambda E - AB \mid & = \mid A \mid \mid \lambda A^{- 1} - B \mid = \mid A \mid \mid \lambda P^{T}P - B \mid \\
 & = \mid A \mid \mid P^{T} \mid \mid \lambda E - (P^{T})^{- 1}BP^{- 1} \mid \mid P \mid \\
 & = \mid A \mid \mid P^{T} \mid \mid P \mid \mid \lambda E - (P^{T})^{- 1}BP^{- 1} \mid \\
 & = \mid A \mid \mid A^{- 1} \mid \mid \lambda E - (P^{T})^{- 1}BP^{- 1} \mid \\
 & = \mid \lambda E - (P^{T})^{- 1}BP^{- 1} \mid \\
 & = \mid \lambda E - (P^{- 1})^{T}BP^{- 1} \mid .
\end{aligned}
$$
- $$
\begin{aligned}
\mathbf{A}\mathbf{B} & = {\mathbf{P}\mathbf{D}}_{1}\mathbf{P}^{- 1}{\mathbf{P}\mathbf{D}}_{2}\mathbf{P}^{- 1} = {\mathbf{P}\mathbf{D}}_{1}\mathbf{D}_{2}\mathbf{P}^{- 1} = {\mathbf{P}\mathbf{D}}_{2}\mathbf{D}_{1}\mathbf{P}^{- 1} \\
 & = {\mathbf{P}\mathbf{D}}_{2}\mathbf{P}^{- 1}{\mathbf{P}\mathbf{D}}_{1}\mathbf{P}^{- 1} = \mathbf{B}\mathbf{A}.
\end{aligned}
$$

## 二级结论与解题套路
- 注6 设 $\mathbf{A}$ 是正定矩阵, $\mathbf{B}$ 是半正定的实对称矩阵, 则 $\mathbf{AB}$ 的特征值是非负的实数.

## 典型例题一句话思路索引 (书名 | 章节)
- 例 15.18 设 A, B 为 n 阶方阵, A 有 n 个不同的特征值 — 明: AB = BA 的充分必要条件是 A 的特征向量也是 B 的特征向量. [《大学数学竞赛指导》 | 若尔当标准形]

---
*字符数: 2252 | 切片: zhidao_vol2_ch003_p3*
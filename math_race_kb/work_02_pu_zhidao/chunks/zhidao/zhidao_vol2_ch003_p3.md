chars=2187 | book=《大学数学竞赛指导》 | vol=vol2 | ch=# 若尔当标准形 | part=3/3
$$\begin{aligned}
 \mid \lambda E - AB \mid = & \mid \lambda E - Q^{T}QB \mid = \mid \lambda E - Q^{T}(QBQ^{T})(Q^{T})^{- 1} \mid \\
 = & \mid Q^{T} \mid \mid \lambda E - QBQ^{T} \mid \mid (Q^{T})^{- 1} \mid = \mid \lambda E - QBQ^{T} \mid .
\end{aligned}$$

因为 B 是实反对称矩阵, 所以 $QBQ^{T}$ 也是实反对称矩阵, 因此它的特征值实部为零, 故 AB 的特征值实部也为零.

注6 设 $\mathbf{A}$ 是正定矩阵, $\mathbf{B}$ 是半正定的实对称矩阵, 则 $\mathbf{AB}$ 的特征值是非负的实数.

证 由于 $\mathbf{A}$ 是正定的，所以 $A^{- 1}$ 也是正定的，于是存在可逆矩阵 $\mathbf{P}$ ，使得 $A^{- 1} = P^{T}P$ ，因此，

$$\begin{aligned}
 \mid \lambda E - AB \mid & = \mid A \mid \mid \lambda A^{- 1} - B \mid = \mid A \mid \mid \lambda P^{T}P - B \mid \\
 & = \mid A \mid \mid P^{T} \mid \mid \lambda E - (P^{T})^{- 1}BP^{- 1} \mid \mid P \mid \\
 & = \mid A \mid \mid P^{T} \mid \mid P \mid \mid \lambda E - (P^{T})^{- 1}BP^{- 1} \mid \\
 & = \mid A \mid \mid A^{- 1} \mid \mid \lambda E - (P^{T})^{- 1}BP^{- 1} \mid \\
 & = \mid \lambda E - (P^{T})^{- 1}BP^{- 1} \mid \\
 & = \mid \lambda E - (P^{- 1})^{T}BP^{- 1} \mid .
\end{aligned}$$

由于 B 是半正定的实对称矩阵，故 $(P^{- 1})^{T}BP^{- 1}$ 是半正定的实对称矩阵，因此 $\left| \lambda E - (P^{- 1})^{T}BP^{- 1} \right| = 0$ 的根是非负实数。于是 $|\lambda E - AB| = 0$ 的根也是非负实数，即 AB 的特征值是非负的实数。

例 15.18 设 A, B 为 n 阶方阵, A 有 n 个不同的特征值, 证明: AB = BA 的充分必要条件是 A 的特征向量也是 B 的特征向量.

证 必要性.

设 A 有特征向量 $\xi$ ，对应的特征值为 $\lambda$ ，即 $A\xi = \lambda\xi$ 。将上式左乘 B，有 $BA\xi = AB\xi = \lambda B\xi$ ，即 $A(B\xi) = \lambda(B\xi)$ 。若 $B\xi \neq 0$ ，则 $B\xi$ 也是 A 的与 $\lambda$ 对应的特征向量。由于 A 有 n 个不同的特征值，特征值为单根，所以对应的线性无关的特征向量只有一个，故 $B\xi$ 与 $\xi$ 成比例，即得 $B\xi = \mu\xi$ ，所以 $\xi$ 也是 B 的特征向量。

若 $B\xi = 0$ ，则 $B\xi = 0\xi,\xi$ 也是 B 的特征向量.

充分性.

A 有 n 个特征值, 则 A 可对角化, 存在可逆的 P, 使 $P^{- 1}AP = D_{1}$ (对角阵). 由于 A 的特征向量也是 B 的特征向量, 因此 B 也有 n 个无关的特征向量, 即有相同的 P, 使 $P^{- 1}BP = D_{2}$ (对角阵), 从而 $A = PD_{1}P^{- 1},B = PD_{2}P^{- 1}$ . 最终得

$$\begin{aligned}
\mathbf{A}\mathbf{B} & = {\mathbf{P}\mathbf{D}}_{1}\mathbf{P}^{- 1}{\mathbf{P}\mathbf{D}}_{2}\mathbf{P}^{- 1} = {\mathbf{P}\mathbf{D}}_{1}\mathbf{D}_{2}\mathbf{P}^{- 1} = {\mathbf{P}\mathbf{D}}_{2}\mathbf{D}_{1}\mathbf{P}^{- 1} \\
 & = {\mathbf{P}\mathbf{D}}_{2}\mathbf{P}^{- 1}{\mathbf{P}\mathbf{D}}_{1}\mathbf{P}^{- 1} = \mathbf{B}\mathbf{A}.
\end{aligned}$$
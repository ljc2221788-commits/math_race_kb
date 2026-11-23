chars=3777 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol3 | ch=# 附录 D 全国大学生数学竞赛试题（非数学类） | part=8/8
当 $\theta = \frac{1}{3}$ 时，有 $\frac{2}{3}f^{(4)}(\eta) = f^{(4)}(\xi)$ ，令 $h \rightarrow 0$ ，注意到 $\xi \rightarrow x,\eta \rightarrow x$ ，有 $f^{(4)}(x) = 0$ ，从而 $f$ 是不超过三次的多项式.

## 三、（见7.1节例21）

四、证明 $I = \int_{0}^{1}dy\int_{0}^{1}f(x,y)dx = - \int_{0}^{1}dy\int_{0}^{1}f(x,y)d(1 - x)$

对固定的 $y$ ，有 $(1 - x)f(x,y)|_{x = 0}^{x = 1} = 0$ ，由分部积分法可得

$$\int_{0}^{1}f(x,y)d(1 - x) = - \int_{0}^{1}(1 - x)\frac{\partial f(x,y)}{\partial x}dx$$

调换积分次序后可得 $I = \int_{0}^{1}(1 - x)dx\int_{0}^{1}\frac{\partial f(x,y)}{\partial x}dy$

因为 $f(x,0) = 0$ ，所以 $\frac{\partial f(x,0)}{\partial x} = 0$ ，从而 $(1 - y)\frac{\partial f(x,y)}{\partial x}|_{y = 0}^{y = 1} = 0$ 。再由分部积分法得

$$\int_{0}^{1}\frac{\partial f(x,y)}{\partial x}dy = - \int_{0}^{1}\frac{\partial f(x,y)}{\partial y}d(1 - y) = \int_{0}^{1}(1 - y)\frac{\partial^{2}f}{\partial x\partial y}dy$$

$$I = \int_{0}^{1}(1 - x)dx\int_{0}^{1}(1 - y)\frac{\partial^{2}f}{\partial x\partial y}dy = \iint_{D}^{}(1 - x)(1 - y)\frac{\partial^{2}f}{\partial x\partial y}dxdy$$

因为 $\frac{\partial^{2}f}{\partial x\partial y} \leq A$ ，且 $(1 - x)(1 - y)$ 在 $D$ 上非负，故 $I \leq A\iint_{D}^{}(1 - x)(1 - y)dxdy = \frac{A}{4}$

五、答案： $\frac{\pi}{2}f'(0)$ .（见6.2节例6）

六、证明 必要性：设 AB 为两个 n 阶正定矩阵，从而为对称矩阵，即 $(AB)^{T} = AB$ 。又 $A^{T} = A,B^{T} = B,$ 所以 $(AB)^{T} = B^{T}A^{T} = BA,$ 所以 AB = BA 。

充分性：因为 AB = BA，则 $(AB)^{T} = B^{T}A^{T} = BA = AB$ ，所以 AB 为实对称矩阵.

因为 A, B 为正定矩阵，存在可逆阵 P, Q，使 $A = P^{T}P,B = Q^{T}Q$ ，于是 $AB = P^{T}PQ^{T}Q$ .

所以 $(\mathbf{P}^{T})^{- 1}\mathbf{AB}\mathbf{P}^{T} = \mathbf{P}\mathbf{Q}^{T}\mathbf{Q}\mathbf{P}^{T} = (\mathbf{Q}\mathbf{P}^{T})^{T}(\mathbf{Q}\mathbf{P}^{T})$ ，即 $(\mathbf{P}^{T})^{- 1}\mathbf{AB}\mathbf{P}^{T}$ 是正定矩阵.

所以矩阵 $(\mathbf{P}^{T})^{- 1}{\mathbf{A}\mathbf{B}\mathbf{P}}^{T}$ 的特征值全为正实数，而 $AB$ 相似于 $(\mathbf{P}^{T})^{- 1}{\mathbf{A}\mathbf{B}\mathbf{P}}^{T}$ ，所以 $AB$ 的特征值全为正实数。即 $AB$ 为正定矩阵.

七、证明 由 $\lim_{n \rightarrow \infty}na_{n} = 0$ ，知 $\lim_{n \rightarrow \infty}\frac{\sum_{k = 0}^{n}k|a_{k}|}{n} = 0$ ，故对于任意 $\varepsilon > 0$ ，存在 $N_{1} > 0$ ，使得当 $n > N_{1}$

$$0 \leq \frac{\sum_{k = 0}^{n}k \mid a_{k} \mid}{n} < \frac{\varepsilon}{3},n \mid a_{n} \mid < \frac{\varepsilon}{3}$$

时，有

又因为 $\lim_{x \rightarrow 1^{-}}\sum_{n = 0}^{\infty}a_{n}x^{n} = A$ ，所以存在 $\delta > 0$ ，当 $1 - \delta < x < 1$ 时， $\left| \sum_{n = 0}^{\infty}a_{n}x^{n} - A \right| < \frac{\varepsilon}{3}.$ 取 $N_{2} > 0$ ，当 $n > N_{2}$ 时， $\frac{1}{n} < \delta$ ，从而 $1 - \delta < 1 - \frac{1}{n}$ ，取 $x = 1 - \frac{1}{n}$ ，则

$$\left| \sum_{n = 0}^{\infty}a_{n}\left( 1 - \frac{1}{n} \right)^{n} - A \right| < \frac{\varepsilon}{3}$$

取 $N = \max\{ N_{1},N_{2}\}$ ，当 $n > N$ 时，有

$$\begin{aligned}
\left| \sum_{k = 0}^{n}a_{n} - A \right| & = \left| \sum_{k = 0}^{n}a_{k} - \sum_{k = 0}^{n}a_{k}x^{k} - \sum_{k = n + 1}^{\infty}a_{k}x^{k} + \sum_{k = 0}^{\infty}a_{k}x^{k} - A \right| \\
 & \leq \left| \sum_{k = 0}^{n}a_{k}(1 - x^{k}) \right| + \left| \sum_{k = n + 1}^{\infty}a_{k}x^{k} \right| + \left| \sum_{k = 0}^{\infty}a_{k}x^{k} - A \right|
\end{aligned}$$

取 $x = 1 - \frac{1}{n}$ ，有

$$\begin{aligned}
\left| \sum_{k = 0}^{n}a_{k}(1 - x^{k}) \right| & = \left| \sum_{k = 0}^{n}a_{k}(1 - x)(1 + x + x^{2} + \ldots + x^{k - 1}) \right| \leq \sum_{k = 0}^{n}|a_{k}|(1 - x)k = \frac{\sum_{k = 0}^{n}k|a_{k}|}{n} < \frac{\varepsilon}{3} \\
 & \left| \sum_{k = n + 1}^{\infty}a_{k}x^{k} \right| \leq \frac{1}{n}\sum_{k = n + 1}^{\infty}k|a_{k}|x^{k} < \frac{\varepsilon}{3n}\sum_{k = n + 1}^{\infty}x^{k} \leq \frac{\varepsilon}{3n}\frac{1}{1 - x} = \frac{\varepsilon}{3n \cdot \frac{1}{n}} = \frac{\varepsilon}{3}
\end{aligned}$$

又因为 $\left| \sum_{k = 0}^{\infty}a_{k}x^{k} - A \right| < \frac{\varepsilon}{3}$ , 则 $\left| \sum_{k = 0}^{n}a_{n} - A \right| < 3 \cdot \frac{\varepsilon}{3} = \varepsilon$ . 证毕.
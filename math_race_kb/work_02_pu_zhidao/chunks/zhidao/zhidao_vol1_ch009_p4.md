chars=11649 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 线性代数 | part=4/7
由于 $|A| = 0$ ，又由于A为实矩阵，所以 $a_{ij} = 0$ ，即A=0。

例10.11 $\mathbf{A}$ 为 $n(n \geq 3)$ 阶非零实矩阵， $A_{ij}$ 为 $\mathbf{A}$ 中元素 $a_{ij}$ 的代数余子式，则有下列结论：

(1) $a_{ij} = A_{ij} \Leftrightarrow \mathbf{A}^{T}\mathbf{A} = \mathbf{E}$ 且 $|\mathbf{A}| = 1$ ;

(2) $a_{ij} = - A_{ij} \Leftrightarrow A^{T}A = E$ 且 $|\mathbf{A}| = - 1$ .

证 (1) 当 $a_{ij} = A_{ij}$ 时, 有 $\mathbf{A}^{T} = \mathbf{A}^{*}$ , 则 ${\mathbf{A}\mathbf{A}}^{T} = {\mathbf{A}\mathbf{A}}^{*} = |\mathbf{A}|\mathbf{E}$ . 由于 $\mathbf{A}$ 为 $n$ 阶非零实矩阵, 即 $a_{ij}$ 不全为 0 , 所以 $tr({\mathbf{A}\mathbf{A}}^{T}) = \sum_{i = 1}^{n}{\sum_{j = 1}^{n}a_{ij}^{2}} > 0$ . 而 $tr({\mathbf{A}\mathbf{A}}^{T}) = tr(|\mathbf{A}|\mathbf{E}) = n|\mathbf{A}|$ , 这说明 $|\mathbf{A}| > 0$ . 在 ${\mathbf{A}\mathbf{A}}^{T} = |\mathbf{A}|\mathbf{E}$ 两边取行列式, 得 $|\mathbf{A}|^{n - 2} = 1,|\mathbf{A}| = 1$ .

反之，若 $\mathbf{A}^{T}\mathbf{A} = \mathbf{E}$ 且 $|\mathbf{A}| = 1$ ，则 $\mathbf{A}^{*}\mathbf{A} = |\mathbf{A}|\mathbf{E} = \mathbf{E}$ 且 $\mathbf{A}$ 可逆，于是， $\mathbf{A}^{T}\mathbf{A} =$ $\mathbf{A}^{*}\mathbf{A},\mathbf{A}^{T} = \mathbf{A}^{*}$ ，即 $a_{ij} = A_{ij}$

(2) 当 $a_{ij} = - A_{ij}$ 时, 有 $\mathbf{A}^{T} = - \mathbf{A}^{*}$ , 则 $\mathbf{A}^{T}\mathbf{A} = - \mathbf{A}^{*}\mathbf{A} = - |\mathbf{A}|\mathbf{E}$ . 由于 $\mathbf{A}$ 为 $n$ 阶非零实矩阵, 即 $a_{ij}$ 不全为 0 , 所以 $|\mathbf{A}| = \sum_{i = 1}^{n}a_{ij}A_{ij} = - \sum_{i = 1}^{n}a_{ij}^{2} < 0$ . 在 $\mathbf{A}^{T}\mathbf{A} = - |\mathbf{A}|\mathbf{E}$ 两边取行列式得 $|\mathbf{A}| = - 1$ .

反之，若 $\mathbf{A}^{T}\mathbf{A} = \mathbf{E}$ 且 $|\mathbf{A}| = - 1$ ，由于 $\mathbf{A}^{*}\mathbf{A} = |\mathbf{A}|\mathbf{E} = - \mathbf{E}$ ，于是， $\mathbf{A}^{T}\mathbf{A} =$ $- \mathbf{A}^{*}\mathbf{A}$ .进一步，由于 $\mathbf{A}$ 可逆，得 $\mathbf{A}^{T} = - \mathbf{A}^{*}$ ，即 $a_{ij} = - A_{ij}$

大学数学竞赛指导

## 第11讲

## 矩阵

例11.1 求下列方阵的 $n$ 次幂.

(1) $\begin{bmatrix}
    1 & 2 \\
    0 & 3
    \end{bmatrix}$ ; (2) $\begin{bmatrix}
    3 & 1 \\
    0 & 3
    \end{bmatrix}$ ; (3) $\begin{bmatrix}
    2 & 0 & 0 \\
     - 3 & 2 & 0 \\
    4 & 1 & 2
    \end{bmatrix}$ ;

$$\begin{bmatrix}
2 & - 1 & - 2 & 3 \\
 - 4 & 2 & 4 & - 6 \\
0 & 0 & 0 & 0 \\
6 & - 3 & - 6 & 9
\end{bmatrix},$$

$$\begin{bmatrix}
3 & 4 & 0 & 0 \\
4 & - 3 & 0 & 0 \\
0 & 0 & - 1 & 0 \\
0 & 0 & 0 & 2
\end{bmatrix}.$$

解 （1）归纳法， $\begin{bmatrix}
1 & 2 \\
0 & 3
\end{bmatrix}^{n} = \begin{bmatrix}
1 & 3^{n} - 1 \\
0 & 3^{n}
\end{bmatrix}.$

(2) 令 $A = \begin{bmatrix}
    3 & 0 \\
    0 & 3
    \end{bmatrix},B = \begin{bmatrix}
    0 & 1 \\
    0 & 0
    \end{bmatrix}$ ，则 AB=BA，于是

$$\begin{aligned}
\begin{bmatrix}
3 & 1 \\
0 & 3
\end{bmatrix}^{n} & = (\mathbf{A} + \mathbf{B})^{n} = \sum_{k = 0}^{n}C_{n}^{k}\mathbf{A}^{n - k}\mathbf{B}^{k} \\
 & = C_{n}^{0}\mathbf{A}^{n}\mathbf{B}^{0} + C_{n}^{1}\mathbf{A}^{n - 1}\mathbf{B} + C_{n}^{2}\mathbf{A}^{n - 2}\mathbf{B}^{2} + \ldots + C_{n}^{n}\mathbf{B}^{n}.
\end{aligned}$$

因为 $\mathbf{B}^{2} = \mathbf{0}$ ，所以

$$\begin{aligned}
 & \begin{bmatrix}
3 & 1 \\
0 & 3
\end{bmatrix}^{n} = \mathbf{A}^{n} + n\mathbf{A}^{n - 1}\begin{bmatrix}
0 & 1 \\
0 & 0
\end{bmatrix} \\
 & \quad\quad = \begin{bmatrix}
3^{n} & 0 \\
0 & 3^{n}
\end{bmatrix} + \begin{bmatrix}
n3^{n - 1} & 0 \\
0 & n3^{n - 1}
\end{bmatrix}\begin{bmatrix}
0 & 1 \\
0 & 0
\end{bmatrix} \\
 & \quad\quad = \begin{bmatrix}
3^{n} & 0 \\
0 & 3^{n}
\end{bmatrix} + \begin{bmatrix}
0 & n3^{n - 1} \\
0 & 0
\end{bmatrix} = \begin{bmatrix}
3^{n} & n3^{n - 1} \\
0 & 3^{n}
\end{bmatrix}.
\end{aligned}$$

$$\mathbf{A} = \begin{bmatrix}
2 & 0 & 0 \\
 - 3 & 2 & 0 \\
4 & 1 & 2
\end{bmatrix},\mathbf{B} = \begin{bmatrix}
0 & 0 & 0 \\
 - 3 & 0 & 0 \\
4 & 1 & 0
\end{bmatrix},$$

得

$$\mathbf{A} = \mathbf{B} + 2\mathbf{E},\quad\mathbf{B}^{2} = \begin{bmatrix}
0 & 0 & 0 \\
0 & 0 & 0 \\
 - 3 & 0 & 0
\end{bmatrix},\quad\mathbf{B}^{3} = \mathbf{0}.$$

$$\begin{aligned}
 & \mathbf{A}^{n} = (\mathbf{B} + 2\mathbf{E})^{n} = \sum_{k = 0}^{n}C_{n}^{k}\mathbf{B}^{k}(2\mathbf{E})^{n - k} \\
 & \quad = C_{n}^{0}\mathbf{B}^{0}(2\mathbf{E})^{n} + C_{n}^{1}\mathbf{B}^{1}(2\mathbf{E})^{n - 1} + C_{n}^{2}\mathbf{B}^{2}(2\mathbf{E})^{n - 2} \\
 & \quad = \begin{bmatrix}
2^{n} & 0 & 0 \\
 - 3n \cdot 2^{n - 1} & 2^{n} & 0 \\
n(19 - 3n) \cdot 2^{n - 3} & n \cdot 2^{n - 1} & 2^{n}
\end{bmatrix}.
\end{aligned}$$

(4) 由于 $\begin{bmatrix}
    2 & - 1 & - 2 & 3 \\
     - 4 & 2 & 4 & - 6 \\
    0 & 0 & 0 & 0 \\
    6 & - 3 & - 6 & 9
    \end{bmatrix} = \begin{bmatrix}
    1 \\
     - 2 \\
    0 \\
    3
    \end{bmatrix}\lbrack 2, - 1, - 2,3\rbrack$ , 则

$$\begin{aligned}
 & \begin{bmatrix}
2 & - 1 & - 2 & 3 \\
 - 4 & 2 & 4 & - 6 \\
0 & 0 & 0 & 0 \\
6 & - 3 & - 6 & 9
\end{bmatrix}^{n} = \left( \begin{bmatrix}
1 \\
 - 2 \\
0 \\
3
\end{bmatrix}\lbrack 2, - 1, - 2,3\rbrack \right)^{n} \\
 & \quad\quad = \left( \lbrack 2, - 1, - 2,3\rbrack\begin{bmatrix}
1 \\
 - 2 \\
0 \\
3
\end{bmatrix} \right)^{n - 1}\begin{bmatrix}
1 \\
 - 2 \\
0 \\
3
\end{bmatrix}\lbrack 2, - 1, - 2,3\rbrack
\end{aligned}$$

$$= 13^{n - 1}\begin{bmatrix}
2 & - 1 & - 2 & 3 \\
 - 4 & 2 & 4 & - 6 \\
0 & 0 & 0 & 0 \\
6 & - 3 & - 6 & 9
\end{bmatrix}.$$

(5) 设 $A = \begin{bmatrix}
    3 & 4 & 0 & 0 \\
    4 & - 3 & 0 & 0 \\
    0 & 0 & - 1 & 0 \\
    0 & 0 & 0 & 2
    \end{bmatrix}$ ，则

$$\mathbf{A}^{n} = \begin{bmatrix}
\begin{bmatrix}
3 & 4 \\
4 & - 3
\end{bmatrix}^{n} & 0 & 0 \\
0 & 0 \\
0 & 0
\end{bmatrix}\begin{bmatrix}
 - 1 & 0 \\
0 & 2
\end{bmatrix}^{n}$$

$$= \left\{ \begin{matrix}
\begin{bmatrix}
5^{n} & 0 & 0 & 0 \\
0 & 5^{n} & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 2^{n}
\end{bmatrix}, & n = 2k, \\
\begin{bmatrix}
3 \times 5^{n - 1} & 4 \times 5^{n - 1} & 0 & 0 \\
4 \times 5^{n - 1} & - 3 \times 5^{n - 1} & 0 & 0 \\
0 & 0 & - 1 & 0 \\
0 & 0 & 0 & 2^{n}
\end{bmatrix}, & n = 2k + 1.
\end{matrix} \right.\ $$

例11.2 求下列各题中方阵 $\mathbf{A}$ 的 $n$ 次幂.

（1）设三阶方阵 A 满足 $A\alpha_{i} = i\alpha_{i},i = 1,2,3$ ，其中 $\alpha_{1} = \lbrack 1,2,2\rbrack^{T},\alpha_{2} = \lbrack 2, - 2,1\rbrack^{T},\alpha_{3} = \lbrack - 2, - 1,2\rbrack^{T}$ .

(2) 设三阶实对称阵 A 的特征值为 -1, 1, 1, $\xi = \lbrack 0,1,1\rbrack^{T}$ 为对应于 -1 的特征向量.

(3) 设三阶实对称阵 A 的特征值为 1,2,3. 特征值 1,2 对应的特征向量分别为 $\xi_{1} = \lbrack - 1, - 1,1\rbrack^{T},\xi_{2} = \lbrack 1, - 2, - 1\rbrack^{T}$ .

解 （1）令 $P = \left\lbrack \alpha_{1}\quad\alpha_{2}\quad\alpha_{3} \right\rbrack = \begin{bmatrix}
1 & 2 & - 2 \\
2 & - 2 & - 1 \\
2 & 1 & 2
\end{bmatrix}$ ，P 可逆，则 A 可对角化，且

$$\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix},\quad\mathbf{A} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix}\mathbf{P}^{- 1}.$$

$$\begin{aligned}
 & \mathbf{A}^{n} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix}^{n}\mathbf{P}^{- 1} \\
 & \quad\quad = \frac{1}{9}\begin{bmatrix}
1 + 2^{n + 2} + 4 \times 3^{n} & 2 - 2^{n + 2} + 2 \times 3^{n} & 2 + 2^{n + 1} - 4 \times 3^{n} \\
2 - 2^{n + 2} + 2 \times 3^{n} & 4 + 2^{n + 2} + 3^{n} & 4 - 2^{n + 1} - 2 \times 3^{n} \\
2 + 2^{n + 1} - 4 \times 3^{n} & 4 - 2^{n + 1} - 2 \times 3^{n} & 4 + 2^{n} + 4 \times 3^{n}
\end{bmatrix}.
\end{aligned}$$

(2) 利用实对称阵属于不同特征值的特征向量正交, 求出属于特征值 1 的两个线性无关的特征向量为 $\mathbf{\xi}_{1} = \lbrack 1,0,0\rbrack^{T},\mathbf{\xi}_{2} = \lbrack 0,1, - 1\rbrack^{T}$ .

令 $P = \begin{bmatrix}
\mathbf{\xi}_{1} & \mathbf{\xi}_{2} & \mathbf{\xi}_{3}
\end{bmatrix}$ ，则 A 对角化，且

$$\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
1 & & \\
 & 1 & \\
 & & - 1
\end{bmatrix},\quad\mathbf{A} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 1 & \\
 & & - 1
\end{bmatrix}\mathbf{P}^{- 1}.$$

$$\mathbf{A}^{n} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 1 & \\
 & & - 1
\end{bmatrix}^{n}\mathbf{P}^{- 1} = \begin{bmatrix}
1 & 0 & 0 \\
0 & \frac{1}{2} + \frac{1}{2}( - 1)^{n} & - \frac{1}{2} + \frac{1}{2}( - 1)^{n} \\
0 & - \frac{1}{2} + \frac{1}{2}( - 1)^{n} & \frac{1}{2} + \frac{1}{2}( - 1)^{n}
\end{bmatrix}.$$

(3) 求出属于 3 的特征向量 $\mathbf{\xi}_{3} = \lbrack 1,0,1\rbrack^{T}$ . 令 $P = \lbrack\mathbf{\xi}_{1},\mathbf{\xi}_{2},\mathbf{\xi}_{3}\rbrack$ , 则 $\mathbf{A}$ 对角化, 且

$$\begin{matrix}
\mathbf{P}^{- 1}\mathbf{A}\mathbf{P} = \begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix},\quad\mathbf{A} = \mathbf{P}\begin{bmatrix}
1 & & \\
 & 2 & \\
 & & 3
\end{bmatrix}\mathbf{P}^{- 1}. \\
\mathbf{A}^{n} = \frac{1}{6}\begin{bmatrix}
2 + 2^{n} + 3^{n + 1} & 2 - 2^{n + 1} & - 2 - 2^{n} + 3^{n + 1} \\
2 - 2^{n + 1} & 2 + 2^{n + 2} & - 2 + 2^{n + 1} \\
 - 2 - 2^{n} + 3^{n + 1} & - 2 + 2^{n + 1} & 2 + 2^{n} + 3^{n + 1}
\end{bmatrix}.
\end{matrix}$$

注 在这个例题中, 特征向量可以取不同的, 但 $\mathbf{A}$ 是唯一的. 一般地, 设 $n$ 阶方阵 $\mathbf{A}$ 是可以对角化的, 且

$$\begin{matrix}
 \mid \lambda E - A \mid = (\lambda - \lambda_{1})^{t_{1}}(\lambda - \lambda_{2})^{t_{2}}\ldots(\lambda - \lambda_{s})^{t_{s}}, \\
\lambda_{i} \neq \lambda_{j}(i \neq j),t_{1} + t_{2} + \ldots + t_{s} = n.
\end{matrix}$$

我们用 $V_{\lambda_{i}}$ 表示 A 的特征值 $\lambda_{i}$ 对应的特征子空间，由于 A 可对角化，所以 $\dim V_{\lambda_{i}} = t_{i}$ . 在 $V_{\lambda_{i}}$ 中取一组基 $\alpha_{i1},\alpha_{i2},\cdots,\alpha_{it_{i}}$ ，令

$$\mathbf{P} = \begin{bmatrix}
\mathbf{\alpha}_{11} & \ldots & \mathbf{\alpha}_{1t_{1}} & \mathbf{\alpha}_{21} & \ldots & \mathbf{\alpha}_{2t_{2}} & \ldots & \mathbf{\alpha}_{s1} & \ldots & \mathbf{\alpha}_{st_{s}}
\end{bmatrix},$$

则

$$\begin{aligned}
 & \mathbf{A} = \mathbf{P}\begin{bmatrix}
\lambda_{1} & & & & & & & & \\
 & \ddots & & & & & & & \\
 & & \lambda_{1} & & & & & & \\
 & & & \lambda_{2} & & & & & \\
 & & & & \ddots & & & & \\
 & & & & & \lambda_{2} & & & \\
 & & & & & \ddots & & \\
 & & & & & & \lambda_{s} & \\
 & & & & & & \ddots \\
 & & & & & & & \lambda_{s}
\end{bmatrix}\mathbf{P}^{- 1} \\
 & = \mathbf{P}\begin{bmatrix}
\lambda_{1}\mathbf{E}_{t_{1}} & & & \\
 & \lambda_{2}\mathbf{E}_{t_{2}} & \\
 & & \ddots \\
 & & \lambda_{s}\mathbf{E}_{t_{s}}
\end{bmatrix}\mathbf{P}^{- 1}.
\end{aligned}$$

如果 $V_{\lambda_{i}}$ 中取另一组基 $\beta_{i1},\beta_{i2},\cdots,\beta_{it_{i}}$ ，令 $Q = \lbrack\beta_{11}\quad\cdots\quad\beta_{1t_{1}}\quad\beta_{21}\quad\cdots\quad\beta_{2t_{2}}\quad\cdots\quad\beta_{s1}\quad\cdots\quad\beta_{st_{s}}\rbrack$ 。如果再假设 $\lbrack\alpha_{i1}\quad\alpha_{i2}\quad\cdots\quad\alpha_{it_{i}}\rbrack = \lbrack\beta_{i1}\quad\beta_{i2}\quad\cdots\quad\beta_{it_{i}}\rbrack C_{1}$ ，那么

$$\mathbf{P} = \mathbf{Q}\begin{bmatrix}
\mathbf{C}_{1} & & & \\
 & \mathbf{C}_{2} & & \\
 & & \ddots & \\
 & & & \mathbf{C}_{s}
\end{bmatrix}.$$

因此，

$$\begin{aligned}
 & \mathbf{A} = \mathbf{P}\begin{bmatrix}
\lambda_{1}\mathbf{E}_{t_{1}} & & & \\
 & \lambda_{2}\mathbf{E}_{t_{2}} & & \\
 & & \ddots & \\
 & & & \lambda_{s}\mathbf{E}_{t_{s}}
\end{bmatrix}\mathbf{P}^{- 1} \\
 & = Q\begin{bmatrix}
\mathbf{C}_{1} & & & \\
 & \mathbf{C}_{2} & & \\
 & & \ddots & \\
 & & & \mathbf{C}_{s}
\end{bmatrix}\begin{bmatrix}
\lambda_{1}\mathbf{E}_{t_{1}} & & & \\
 & \lambda_{2}\mathbf{E}_{t_{2}} & & \\
 & & \ddots & \\
 & & & \lambda_{s}\mathbf{E}_{t_{s}}
\end{bmatrix}\begin{bmatrix}
\mathbf{C}_{1} & & & \\
 & \mathbf{C}_{2} & & \\
 & & \ddots & \\
 & & & \mathbf{C}_{s}
\end{bmatrix}^{- 1}\mathbf{Q}^{- 1} \\
 & = Q\begin{bmatrix}
\mathbf{C}_{1}(\lambda_{1}\mathbf{E}_{t_{1}})\mathbf{C}_{1}^{- 1} & & & \\
 & \mathbf{C}_{2}(\lambda_{2}\mathbf{E}_{t_{2}})\mathbf{C}_{2}^{- 1} & & \\
 & & \ddots & \\
 & & & \mathbf{C}_{s}(\lambda_{1}\mathbf{E}_{t_{s}})\mathbf{C}_{s}^{- 1}
\end{bmatrix}\mathbf{Q}^{- 1}. \\
 & = Q\begin{bmatrix}
\lambda_{1}\mathbf{E}_{t_{1}} & & & \\
 & \lambda_{2}\mathbf{E}_{t_{2}} & & \\
 & & \ddots & \\
 & & & \lambda_{s}\mathbf{E}_{t_{s}}
\end{bmatrix}{\mathbf{\Lambda}\mathbf{Q}}^{- 1}.
\end{aligned}$$

例11.3 已知 $\mathbf{A} = \begin{bmatrix}
0 & 1 & 0 \\
0 & 0 & 1 \\
2 & 3 & 0
\end{bmatrix}$ , 求 $2\mathbf{A}^{8} - 3\mathbf{A}^{5} + \mathbf{A}^{4} + \mathbf{A}^{2} - 4\mathbf{E}$ .
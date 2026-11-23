chars=2466 | book=《大学数学竞赛指导》 | vol=vol1 | ch=# 线性代数 | part=7/7
$$\begin{aligned}
\mathbf{A}\lbrack\mathbf{\beta} & \quad\mathbf{A}\mathbf{\beta}\quad\mathbf{A}^{2}\mathbf{\beta}\rbrack = \lbrack\mathbf{A}\mathbf{\beta}\quad\mathbf{A}^{2}\mathbf{\beta}\quad\mathbf{A}^{3}\mathbf{\beta}\rbrack = \lbrack\mathbf{A}\mathbf{\beta}\quad\mathbf{A}^{2}\mathbf{\beta}\quad\mathbf{A}\mathbf{\beta}\rbrack \\
 & = \lbrack\mathbf{\beta}\quad\mathbf{A}\mathbf{\beta}\quad\mathbf{A}^{2}\mathbf{\beta}\rbrack\begin{bmatrix}
0 & 0 & 0 \\
1 & 0 & 1 \\
0 & 1 & 0
\end{bmatrix},
\end{aligned}$$

令 $P = \left\lbrack \beta\quad A\beta\quad A^{2}\beta \right\rbrack$ ，则 P 可逆，且

$$\mathbf{P}^{- 1}\mathbf{AP} = \begin{bmatrix}
0 & 0 & 0 \\
1 & 0 & 1 \\
0 & 1 & 0
\end{bmatrix} = \mathbf{B},$$

从而有

$$\mathbf{r}(\mathbf{A} - \mathbf{E}) = \mathbf{r}(\mathbf{B} - \mathbf{E}) = \begin{bmatrix}
 - 1 & 0 & 0 \\
1 & - 1 & 1 \\
0 & 1 & - 1
\end{bmatrix} = 2,$$

$$|\mathbf{A} + 2\mathbf{E}| = |\mathbf{B} + 2\mathbf{E}| = \left| \begin{matrix}
2 & 0 & 0 \\
1 & 2 & 1 \\
0 & 1 & 2
\end{matrix} \right| = 6.$$

例11.19 证明矩阵的行最简形是唯一的.

证 假设 $A_{m \times n}$ 经过一系列初等行变换化为行最简形 $B_{m \times n}$ ，经过另外一系列初等行变换化为行最简形 $C_{m \times n}$ ，即存在可逆方阵 $T_{m \times m},Q_{m \times m}$ ，使得 TA = B, QA = C，因此 $B = TQ^{- 1}C$ 。记 $P = (TQ^{- 1})^{- 1}$ 。由此说明行最简形 $B_{m \times n}$ 经过一系列初等行变换化为行最简形 $C_{m \times n}$ ，即 PB = C。分别记 $B_{m \times n}$ 和 $C_{m \times n}$ 的列分块为 $B = \lbrack\alpha_{1},\alpha_{2},\cdots,\alpha_{n}\rbrack$ ， $C = \lbrack\beta_{1},\beta_{2},\cdots,\beta_{n}\rbrack$ ，列关系为

$$\mathbf{P}\alpha_{i} = \beta_{i},\quad 1 \leq i \leq n.$$

因此， $\alpha_{i} = 0 \Leftrightarrow \beta_{i} = 0$ 。另外，矩阵初等行(列)变换不改变列(行)向量组的线性相关性和线性组合关系，因此，可设

$$\begin{matrix}
\mathbf{P}_{m \times m} = \begin{bmatrix}
\mathbf{X}_{k \times k} & \mathbf{Y}_{k \times (m - k)} \\
\mathbf{Z}_{(m - k) \times k} & \mathbf{W}_{(m - k) \times (m - k)}
\end{bmatrix},\quad\mathbf{B}_{m \times n} = \begin{bmatrix}
\mathbf{E}_{k \times k} & \mathbf{U}_{k \times (n - k)} \\
\mathbf{0}_{(m - k) \times k} & \mathbf{0}_{(m - k) \times (n - k)}
\end{bmatrix}, \\
\mathbf{C}_{m \times n} = \begin{bmatrix}
\mathbf{E}_{k \times k} & \mathbf{V}_{k \times (n - k)} \\
\mathbf{0}_{(m - k) \times k} & \mathbf{0}_{(m - k) \times (n - k)}
\end{bmatrix}.
\end{matrix}$$

由 $\mathbf{PB} = \mathbf{C}$ 进行分块相乘得 $X_{k \times k} = E_{k \times k},U_{k \times (n - k)} = V_{k \times (n - k)}$ .问题得证.

![image](D:\math_race_kb\work_02_pu_zhidao\media/media/rId108.jpg){width="6.0in" height="6.017390638670166in"}
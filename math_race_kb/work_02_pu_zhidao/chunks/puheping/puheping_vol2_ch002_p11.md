chars=10260 | book=《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | vol=vol2 | ch=# 第8章 无穷级数 | part=11/11
例37 求 $I_{n} = \int_{0}^{\pi}\frac{\sin x\sin nx}{1 - 2a\cos x + a^{2}}dx,(|a| < 1)$

分析 直接计算积分很困难，如果将函数 $f(x) = \frac{\sin x}{1 - 2a\cos x + a^{2}}$ 展开为正弦级数，由欧拉---傅里叶公式知 $b_{n} = \frac{2}{\pi}I_{n}$ .

解 令 $f(x) = \frac{\sin x}{1 - 2a\cos x + a^{2}}$ ，将 $f(x)$ 展开为正弦级数 $f(x) = \sum_{n = 1}^{\infty}b_{n}\sin nx$ ，则 $b_{n} = \frac{2}{\pi}I_{n}$ ，另一方面

$$\begin{matrix}
f(x) = \frac{1}{2i} \cdot \frac{e^{ix} - e^{- ix}}{1 - a(e^{ix} + e^{- ix}) + a^{2}} = \frac{1}{2i}\left\lbrack \frac{e^{ix}}{1 - ae^{ix}} - \frac{e^{- ix}}{1 - ae^{- ix}} \right\rbrack \\
 = \frac{1}{2i}\sum_{n = 0}^{\infty}a^{n}\left\lbrack e^{i(n + 1)x} - e^{- i(n + 1)x} \right\rbrack = \sum_{n = 1}^{\infty}a^{n - 1}\sin nx
\end{matrix}$$

所以

$$I_{n} = \frac{\pi}{2}b_{n} = \frac{\pi}{2}a^{n - 1}$$

评注 对形如 $\int_{0}^{\pi}f(x)\sin nxdx$ 或 $\int_{0}^{\pi}f(x)\cos nxdx$ 的积分，若 $f(x)$ 可间接展开为正弦或余弦级数（通常利用欧拉公式），则积分就可通过展开式的系数而求得.

例38 设 $f(x)$ 在 $\lbrack 0,2\pi\rbrack$ 上连续且分段光滑，且有 $\int_{0}^{2\pi}f(x)dx = 0$ ，证明（Wirtinger不等式）： $\int_{0}^{2\pi}(f(x))^{2}dx \leq \int_{0}^{2\pi}(f'(x))^{2}dx$ ，当且仅当 $f(x) = a\cos x + b\sin x$ 时等式成立.

分析 这里涉及平方积分的大小，而傅里叶级数中的 Parseval 恒等式就是建立了函数的平方积分与级数的关系，因此积分的大小关系就转化为对应级数和的大小关系.

证明 考虑 $f(x)$ 在区间 $\lbrack 0,2\pi\rbrack$ 上的傅里叶级数

$$f(x) = \frac{a_{0}}{2} + \sum_{n = 1}^{\infty}\left( a_{n}\cos nx + b_{n}\sin nx \right)$$

由于 $\int_{0}^{2\pi}f(x)dx = 0$ ，则有 $a_{0} = 0$ ：对上式求导得

$$f'(x) = \sum_{n = 1}^{\infty}( - na_{n}\sin nx + nb_{n}\cos nx)$$

由 Parseval 恒等式可得

$$\int_{0}^{2\pi}(f(x))^{2}dx = \pi\sum_{n = 1}^{\infty}\left( a_{n}^{2} + b_{n}^{2} \right),\quad\int_{0}^{2\pi}\left( f'(x) \right)^{2}dx = \pi\sum_{n = 1}^{\infty}\left( n^{2}a_{n}^{2} + n^{2}b_{n}^{2} \right)$$

所以

$$\int_{0}^{2\pi}(f(x))^{2}dx \leq \int_{0}^{2\pi}(f'(x))^{2}dx$$

当且仅当 $a_{n} = b_{n} = 0(n > 1)$ ，即 $f(x) = a\cos x + b\sin x$ 时等式成立.

评注（1）傅里叶级数的逐项可积、逐项可微性：

定理 若 $f(x)$ 在区间 $\lbrack - \pi,\pi\rbrack$ 上分段连续，则 $f(x)$ 的傅里叶级数在该区间上可以数逐项积分；若 $f(x)$ 在区间 $\lbrack - \pi,\pi\rbrack$ 上分段光滑，且 $f( - \pi) = f(\pi)$ ，则 $f'(x)$ 的傅里叶级数可以由 $f(x)$ 的傅里叶级数逐项求导而得到.

(2) Parseval 恒等式:

设 $f(x)$ 是 $\lbrack 0,2\pi\rbrack$ 上的分段连续函数，且 $f(x) \sim \frac{a_{0}}{2} + \sum_{n = 1}^{\infty}(a_{n}\cos nx + b_{n}\sin nx)$ ，则有

$$\frac{1}{\pi}\int_{0}^{2\pi}(f(x))^{2}dx = \frac{a_{0}^{2}}{2} + \sum_{n = 1}^{\infty}\left( a_{n}^{2} + b_{n}^{2} \right)$$

## 习题8.2

1.  若 $\sum_{n = 1}^{\infty}( - 1)^{n}a_{n}$ 条件收敛，求 $\sum_{n = 1}^{\infty}\frac{a_{n}}{n + 1}(x - 1)^{n}$ 的收敛半径.

2.  求级数 $\sum_{n = 0}^{\infty}\frac{(n + x)^{n}}{n^{n + x}}$ 的收敛域.

3.  求函数项级数 $\sum_{n = 1}^{\infty}\frac{2^{n}\sin^{n}x}{n^{2}}$ 的收敛域.

4.  求函数项级数 $\sum_{n = 1}^{\infty}\frac{1^{n} + 2^{n} + \cdots + 50^{n}}{n^{2}}\left( \frac{1 - x}{1 + x} \right)^{n}$ 的收敛域.

5.  对 $p$ 讨论幂级数 $\sum_{n = 2}^{\infty}\frac{x^{n}}{n^{p}\ln n}$ 的收敛域.

6.  求下列幂级数的收敛半径与收敛域:

<!-- -->

(1) $\sum_{n = 1}^{\infty}\left( 1 - n\ln\left( 1 + \frac{1}{n} \right) \right)x^{n}$ ;

(2) $\sum_{n = 1}^{\infty}\frac{\ln n \cdot (x - a)^{2n}}{2^{n}}$ (a为常数);

(3) $\sum_{n = 1}^{\infty}\frac{3^{n} + ( - 2)^{n}}{n}(x - 1)^{n}$ ;

(4) $\sum_{n = 1}^{\infty}\left( \frac{1}{n^{2}} + ( - 1)^{n} + \sin n \right)x^{n}$

<!-- -->

7.  求 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}n^{3}}{(n + 1)!}x^{n}$ 的收敛区间及和函数.

8.  求级数 $\sum_{n = 0}^{\infty}\frac{1}{4n + 1}x^{2n}$ 的和函数.

9.  求级数 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}(n^{2} - n + 1)}{2^{n}}$ 的和.

10. 设 $I_{n} = \int_{0}^{\frac{\pi}{4}}\sin^{n}x\cos xdx,n = 0,1,2,\cdots$ ，求 $\sum_{n = 0}^{\infty}I_{n}$ .

11. 求 $\frac{1 + \frac{\pi^{4}}{2^{4} \cdot 4!} + \frac{\pi^{8}}{2^{8} \cdot 8!} + \frac{\pi^{12}}{2^{12} \cdot 12!} + \ldots}{\frac{1}{2!} + \frac{\pi^{4}}{2^{4} \cdot 6!} + \frac{\pi^{8}}{2^{8} \cdot 10!} + \frac{\pi^{12}}{2^{12} \cdot 14!}}$ 的值.

12. 求级数 $\sum_{n = 1}^{\infty}\left( 1 + \frac{1}{2} + \cdots + \frac{1}{n} \right)x^{n}$ 的收敛域与和函数.

13. 设 $a_{0} = 1,a_{1} = - 2,a_{2} = \frac{7}{2},a_{n + 1} = - \left( 1 + \frac{1}{n + 1} \right)a_{n}(n = 2,3,\cdots)$ . 证明当 $|x| < 1$ 时幂级数 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 收敛，并求其和函数 $S(x)$ .

14. 给定三个幂级数 $u = 1 + \frac{x^{3}}{3!} + \frac{x^{6}}{6!} + \cdots,v = x + \frac{x^{4}}{4!} + \frac{x^{7}}{7!} + \cdots,w = \frac{x^{2}}{2!} + \frac{x^{5}}{5!} + \frac{x^{8}}{8!} + \cdots$ 证明： $u^{3} + v^{3} + w^{3} - 3uvw = 1$ .

15. 设 $f_{0}(x) = e^{x}$ ，对于 $n = 0,1,2,\cdots$ ，定义 $f_{n + 1}(x) = xf_{n}'(x)$ 。证明 $\sum_{n = 0}^{\infty}\frac{f_{n}(x)}{n!} = e^{ex}$ .

16. 幂级数 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 的系数从某项起具有周期性. 证明: 此级数的和函数是有理函数.

17. 设 $S(x) = \sum_{n = 1}^{\infty}\frac{1 \cdot 4\cdots(3n - 2)}{3 \cdot 6\cdots(3n)}\left( \frac{x}{2} \right)^{n},( - 2 \leq x < 2).$

（1）证明 $S(x)$ 满足 $\left( 1 - \frac{x}{2} \right)S'(x) = \frac{1}{6}S(x) + \frac{1}{6}$ ; （2）求和函数 $S(x)$ .

18. 将 $f(x) = \frac{1}{x^{2}}$ 展开成 $(x - 3)$ 的幂级数.

19. 将函数 $f(x) = \frac{1}{4}\ln\frac{1 + x}{1 - x} + \frac{1}{2}\arctan x - x$ 展开成 $x$ 的幂级数.

20. 将函数 $f(x) = \arctan\frac{1 - 2x}{1 + 2x}$ 展开成 $x$ 的幂级数，并求级数 $\sum_{n = 0}^{\infty}\frac{( - 1)^{n}}{2n + 1}$ 的和.

21. 将函数 $e^{x}\sin x$ 展开为 x 的幂级数.

22. 设函数 $f(x) = \left\{ \begin{matrix}
    \frac{x^{2} + 1}{x}\arctan x, & x \neq 0 \\
    1, & x = 0
    \end{matrix} \right.\$ ，求：

<!-- -->

(1) $f(x)$ 的麦克劳林展开式 $\sum_{n = 0}^{\infty}a_{n}x^{n}( - 1 < x < 1)$ ;

（2）幂级数 $\sum_{n = 0}^{\infty}|a_{2n}|x^{2n}$ 的和函数 $S(x)( - 1 < x < 1)$ .

23. 将 $f(x) = \frac{\pi}{2} \cdot \frac{e^{x} + e^{- x}}{e^{\pi} - e^{- \pi}}$ 在 $\lbrack - \pi,\pi\rbrack$ 上展开为傅里叶级数，并求级数 $\sum_{n = 1}^{\infty}\frac{( - 1)^{n}}{1 + (2n)^{2}}$ 的和.

24. 设 $f(x)$ 是以 $2\pi$ 为周期的连续函数，其傅里叶系数为 $a_{0},a_{n},b_{n}$ .

（1）求函数 $G(x) = \frac{1}{\pi}\int_{- \pi}^{\pi}f(t)f(x + t)dt$ 的傅里叶系数 $A_{0},A_{n},B_{n}$

（2）利用（1）的结果证明巴塞瓦（Parseval）等式： $\frac{1}{\pi}\int_{0}^{2\pi}(f(x))^{2}dx = \frac{a_{0}^{2}}{2} + \sum_{n = 1}^{\infty}(a_{n}^{2} + b_{n}^{2})$

## 综合题8

1.  设 $a_{n} = \int_{0}^{\frac{\pi}{2}}t\left| \frac{\sin nt}{\sin t} \right|^{3}dt$ ，判断级数 $\sum_{n = 1}^{\infty}\frac{1}{a_{n}}$ 的敛散性.

2.  求级数 $S = \sum_{n = 1}^{\infty}\arctan\frac{2}{n^{2}}$ 的值.

3.  设 $u_{n} = \frac{1}{\left( \sqrt{n + 1} + \sqrt{n} \right)^{p}}\ln\frac{n + 1}{n - 1}(p > 0)$ ，判定级数 $\sum_{n = 1}^{\infty}u_{n}$ 的敛散性.

4.  讨论级数 $\sum_{n = 1}^{\infty}\frac{1}{n^{p}}\left( 1 - \frac{x\ln n}{n} \right)^{n}$ 的敛散性与参数 $p,x$ 的关系.

5.  证明弗林克（Frink）判别法：设 $\sum_{n = 1}^{\infty}a_{n}$ 为正项级数， $\lim_{n \rightarrow \infty}\left( \frac{a_{n}}{a_{n - 1}} \right)^{n} = k$ 存在，则当 $k < \frac{1}{e}$ 时，级数收敛；当 $k > \frac{1}{e}$ 时，级数发散.

6.  证明：若正项级数 $\sum_{n = 1}^{\infty}a_{n}$ 收敛，则级数 $\sum_{n = 1}^{\infty}\frac{a_{n}}{a_{n} + a_{n + 1} + \cdots}$ 发散.

7.  设 $a_{1} = a > 0,a_{n + 1} = \frac{1}{2}\left( a_{n} + \frac{a}{a_{n}} \right)(n = 1,2,\cdots)$ ，证明：级数 $\sum_{n = 1}^{\infty}\left\lbrack \left( \frac{a_{n + 1}}{a_{n + 2}} \right)^{2} - 1 \right\rbrack$ 收敛.

8.  设有一严格递增的正整数序列（例如 1, 2, 3, 4, 5, 6, 10, 12, ...）． $u_{n}$ 表示此序列前 n 项的最小公倍数．求证：级数 $\sum_{n = 1}^{\infty}\frac{1}{u_{n}}$ 收敛．

9.  求 $\sum_{n = 1}^{\infty}\frac{1}{(2n + 1)(3n + 1)}$ 的值.

10. 设 $E(n)$ 表示能使 $5^{k}$ 整除乘积 $1^{1}2^{2}3^{3}\cdots n^{n}$ 的最大的整数 k，计算 $\lim_{n \rightarrow \infty}\frac{E(n)}{n^{2}}$

11. 讨论级数的敛散性： $1 - \frac{1}{2^{p}} + \frac{1}{3^{q}} - \frac{1}{4^{p}} + \cdots - \frac{1}{(2n)^{p}} + \frac{1}{(2n + 1)^{q}} + \cdots$

12. 判定级数 $\sum_{n = 1}^{\infty}( - 1)^{n - 1}\frac{1}{2n - 1}\left( 1 + \frac{1}{2} + \cdots + \frac{1}{n} \right)$ 的敛散性.

13. 判定级数 $\sum_{n = 1}^{\infty}\sin\pi(3 + \sqrt{5})^{n}$ 的敛散性.

14. 判定级数 $\sum_{n = 1}^{\infty}\frac{\cos nx - \cos(n + 1)x}{n}$ 的敛散性.

15. 设 $\sum_{n = 1}^{\infty}a_{n}$ 收敛于 A，证明 $\sum_{n = 1}^{\infty}\frac{a_{1} + 2a_{2} + \cdots + na_{n}}{n(n + 1)} = A.$

16. 求 $\lim_{\begin{matrix}
    m \rightarrow + \infty \\
    n \rightarrow + \infty
    \end{matrix}}\sum_{i = 1}^{m}{\sum_{j = 1}^{n}\frac{( - 1)^{i + j}}{i + j}}$ .

17. 判定下列反常积分的敛散性.

<!-- -->

(1) $\int_{0}^{+ \infty}( - 1)^{\lbrack x^{2}\rbrack}dx$ ，(\[·\]为取整函数);
(2) $\int_{0}^{+ \infty}\frac{dx}{1 + x^{a}\sin^{2}x}.$

<!-- -->

18. 令 $A = \{(x,y)|0 \leq x,y < 1\}$ ，对任何 $(x,y) \in A$ ，令 $S(x,y) = \sum_{\frac{1}{2} \leq \frac{m}{n} \leq 2}^{}x^{m}y^{n}$ 。这里的求和对一切满足所列不等式的正整数 $m,n$ 进行。试计算 $\lim_{\begin{matrix}
    (x,y) \rightarrow (1,1) \\
    (x,y) \in A
    \end{matrix}}(1 - xy^{2})(1 - x^{2}y)S(x,y)$ 。

19. 当 r 取何值时，级数 $\frac{1}{2} + r\cos x + r^{2}\cos 2x + r^{3}\cos 4x + r^{4}\cos 8x + \cdots$ 的所有部分和对一切 x 都非负.

20. 已知 $a_{1} = 1,a_{2} = 1,a_{n + 1} = a_{n} + a_{n - 1}$ （ $n = 2,3,\cdots$ ），试求级数 $\sum_{n = 1}^{\infty}a_{n}x^{n}$ 的收敛半径与和函数.

21. 设 $u_{0} = 0,u_{1} = 1,u_{n + 1} = au_{n} + bu_{n - 1}$ （ $n = 1,2,3,\cdots$ ），其中 a, b 是满足 $a + b < 1$ 的正的常数，求 $\sum_{n = 0}^{\infty}\frac{u_{n}}{n!}x^{n}$ 的和函数.

22. 设 $a_{0} = 3,a_{1} = 5$ , 且对任何自然数 $n > 1$ , 有 $na_{n} = \frac{2}{3}a_{n - 1} - (n - 1)a_{n - 1}$ , 证明: 当 $|x| < 1$ 时级数 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 收敛, 并求其和函数.

23. 试证幂级数 $\sum_{n = 0}^{\infty}a_{n}x^{n}$ 逐项求导后所得的级数与原级数有相同的收敛半径.

24. 对于每一个正整数 $n$ ，用 $a(n)$ 表示 $n$ 的 3 进位数中 0 的个数。试求 $\sum_{n = 1}^{\infty}\frac{x^{a(n)}}{n^{3}}$ 的收敛域。

25. 幂级数 $f(x) = \sum_{n = 0}^{\infty}a_{n}x^{n}$ 的每一个系数 $a_{n}$ 只取值 0 或 1. 证明: $f(x)$ 是有理函数的充要条件为 $f\left( \frac{1}{2} \right)$ 是有理数.

26. 设 $y = y(x) = \frac{1}{4}(1 + x - \sqrt{1 - 6x + x^{2}})$ ，其幂级数展开式为 $y = a_{1}x + a_{2}x^{2} + a_{3}x^{3} + \cdots$ ，证明该幂级数展开式的系数都是正整数.

27. 将函数 $\frac{\ln(x + \sqrt{1 + x^{2}})}{\sqrt{1 + x^{2}}}$ 展开为 $x$ 的幂级数.

28. 证明： $\sum_{n = 1}^{\infty}\frac{1}{n}\left( \frac{2x^{2}}{1 + x^{2}} \right)^{n} = 2\sum_{n = 1}^{\infty}\frac{x^{4n - 2}}{2n - 1}(|x| < 1)$ .

29. 证明： $\int_{0}^{1}x^{- x}dx = \sum_{n = 1}^{\infty}\left( \frac{1}{n} \right)^{n}.$

30. 设 $f(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上可积，并且平方可积，证明Bessel不等式：

$$\frac{1}{\pi}\int_{- \pi}^{\pi}f^{2}(x)dx \geq \frac{a_{0}^{2}}{2} + \sum_{n = 1}^{\infty}\left( a_{n}^{2} + b_{n}^{2} \right)$$

其中 $a_{n},b_{n}$ 是 $f(x)$ 在 $\lbrack - \pi,\pi\rbrack$ 上的傅里叶系数.

31. 设 $f(x)$ 是以 $2\pi$ 为周期的可积函数，其傅里叶系数为 $a_{0},a_{n},b_{n}$ ，记 $S_{0}(x) = a_{0}/2$ ， $S_{n}(x) = \frac{a_{0}}{2} + \sum_{k = 1}^{n}(a_{k}\cos kx + b_{k}\sin kx)$ ， $\sigma_{n}(x) = \frac{1}{n}\sum_{k = 0}^{n - 1}S_{k}(x)$ . 证明：

<!-- -->

(1) $S_{n}(x) = \frac{1}{2\pi}\int_{- \pi}^{\pi}f(x + t)\frac{\sin(n + 1/2)t}{\sin(t/2)}dt;$

$$\sigma_{n}(x) = \frac{1}{2n\pi}\int_{- \pi}^{\pi}f(x + t)\left\lbrack \frac{\sin(nt/2)}{\sin(t/2)} \right\rbrack^{2}dt.$$
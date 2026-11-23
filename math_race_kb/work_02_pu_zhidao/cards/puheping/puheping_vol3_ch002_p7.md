# 卡片: puheping_vol3_ch002_p7
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录 D 全国大学生数学竞赛试题（非数学类）
卷/分册: vol3 | 片段: _p7
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId112.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $$
\begin{aligned}
\lim_{x \rightarrow 0^{+}}\left\lbrack \ln(x\ln a) \cdot \ln\left( \frac{\ln ax}{\ln\frac{x}{a}} \right) \right\rbrack & = \lim_{x \rightarrow 0^{+}}\ln\left( 1 + \frac{2\ln a}{\ln x - \ln a} \right)^{\frac{\ln x - \ln a}{2\ln a}2\ln a\frac{\ln x + \ln(\ln a)}{\ln x - \ln a}} \\
 & = \lim_{x \rightarrow 0^{+}}\ln e^{\ln a^{2}} = 2\ln a
\end{aligned}
$$
- $y = e^{- \int 2dx}\left( \int x^{2}e^{- 2x}e^{\int 2dx}dx + C \right) = \left( \frac{x^{3}}{3} + C \right)e^{- 2x}(C\text{为任意常数})$
- $\mathbf{n}_{1} = \left\{ F_{x},F_{y},F_{z} \right\} = 2\left\{ 3x,y, - z \right\}$
- $\mathbf{n}_{2} = \left\{ 10 + \lambda,2 + \lambda, - (2 + \lambda) \right\}$
- $$
\left\{ \begin{matrix}
\frac{10 + \lambda}{3x_{0}} = \frac{2 + \lambda}{y_{0}} = \frac{2 + \lambda}{z_{0}} \\
3x_{0}^{2} + y_{0}^{2} - z_{0}^{2} = 27 \\
(10 + \lambda)x_{0} + (2 + \lambda)y_{0} - (2 + \lambda)z_{0} - 27 = 0
\end{matrix} \right.\
$$
- $9x + y - z - 27 = 0\text{或}9x + 17y - 17z + 27 = 0$
- $dF = G\frac{\rho dS}{r^{2}},\text{ 而 }dF_{z} = G\frac{\rho dS}{r^{2}}\cos\theta = G\rho\frac{z}{r^{3}}dS$
- $F_{z} = \int_{\Sigma}^{}G\rho\frac{z}{r^{3}}dS$
- $dS = 2\pi z\sqrt{2}dz = 2\sqrt{2}\pi zdz$
- $\ln(1 + t) = \frac{t}{1 + \xi},0 < \xi < t$
- $$
\begin{aligned}
f'(x) & \leq \sqrt{\frac{1}{x}} - \sqrt{\ln\left( 1 + \frac{1}{x} \right)} \leq \sqrt{\frac{1}{x}} - \sqrt{\frac{1}{x + 1}} = \frac{\sqrt{x + 1} - \sqrt{x}}{\sqrt{x}\sqrt{x + 1}} \\
 & = \frac{1}{\sqrt{x(x + 1)}(\sqrt{x + 1} + \sqrt{x})} \leq \frac{1}{2\sqrt{x^{3}}}
\end{aligned}
$$
- $\sum_{i = 1}^{m_{1}}\left| a_{i} \right| \geq 1,\quad\sum_{i = m_{k - 1} + 1}^{m_{k}}\left| a_{i} \right| \geq k\quad(k = 2,3,\ldots)$
- $\sum_{i = m_{k - 1} + 1}^{m_{k}}a_{i}x_{i} = \sum_{i = m_{k - 1} + 1}^{m_{k}}\frac{\left| a_{i} \right|}{k} \geq 1$
- $$
\begin{aligned}
\text{原式} & = \lim_{n \rightarrow \infty}\left( 1 + \sin\frac{\pi}{2n\pi + \pi\sqrt{1 + 4n^{2}}} \right)^{n} = \exp\left\lbrack \lim_{n \rightarrow \infty}n\ln\left( 1 + \sin\frac{\pi}{2n\pi + \pi\sqrt{1 + 4n^{2}}} \right) \right\rbrack \\
 & = \exp\left( \lim_{n \rightarrow \infty}n\sin\frac{\pi}{2n\pi + \pi\sqrt{1 + 4n^{2}}} \right) = \exp\left( \lim_{n \rightarrow \infty}\frac{\pi n}{2n\pi + \pi\sqrt{1 + 4n^{2}}} \right) = e^{\frac{1}{4}}
\end{aligned}
$$
- $0 \leq \int_{\frac{\pi}{2}}^{+ \infty}\frac{\cos^{2}x}{x}dx = \int_{0}^{+ \infty}\frac{\sin^{2}x}{x + \frac{\pi}{2}}dx \leq \int_{0}^{+ \infty}\frac{\sin^{2}x}{x}dx$
- $$
\text{又}y^{''} = \frac{(2y^{2} - x^{2})(2x + 2xy' + 2y) + (x^{2} + 2xy)(4yy' - 2x)}{(2y^{2} - x^{2})^{2}}|_{\begin{matrix}
x = 0 \\
y = - 1 \\
y' = 0
\end{matrix}} = - 1 < 0,\quad y^{''}|_{\begin{matrix}
x = - 2 \\
y = 1 \\
y' = 0
\end{matrix}} = 1 > 0.
$$
- $y - \sqrt[3]{t} = \frac{1}{3\sqrt[3]{t^{2}}}(x - t)$
- $$
\begin{matrix}
I = \int_{0}^{\pi}\lbrack f(x) + f( - x)\rbrack dx = \int_{0}^{\pi}(\arctan e^{x} + \arctan e^{- x})\frac{x\sin x}{1 + \cos^{2}x}dx \\
 = \frac{\pi}{2}\int_{0}^{\pi}\frac{x\sin x}{1 + \cos^{2}x}dx = \left( \frac{\pi}{2} \right)^{2}\int_{0}^{\pi}\frac{\sin x}{1 + \cos^{2}x}dx = - \left( \frac{\pi}{2} \right)^{2}\arctan(\cos x)|_{0}^{\pi} = \frac{\pi^{3}}{8}
\end{matrix}
$$
- $f(0) = \lim_{x \rightarrow 0}f(x) = \lim_{x \rightarrow 0}\frac{f(x)}{x} \cdot x = 0,f'(0) = \lim_{x \rightarrow 0}\frac{f(x) - f(0)}{x - 0} = 0$
- $\lim_{x \rightarrow 0}\frac{f(x)}{x^{2}} = \lim_{x \rightarrow 0}\frac{f'(x)}{2x} = \lim_{x \rightarrow 0}\frac{f'(x) - f'(0)}{2(x - 0)} = \frac{1}{2}f^{''}(0)$

## 二级结论与解题套路
- ## 三、证明 当 $t > 0$ 时，对函数 $\ln(1 + x)$ 在区间 $\lbrack 0,t\rbrack$ 上用拉格朗日中值定理，有
- 2.  方法1 记 $a_{n} = \int_{n\pi}^{(n + 1)\pi}\frac{|\sin x|}{x}dx$ ，则只要证明 $\sum_{n = 0}^{\infty}a_{n}$ 发散
- 方法2（反证法）当 $x > 0$ 时，有 $0 \leq \frac{\sin^{2}x}{x} \leq \left| \frac{\sin x}{x} \right|$ .

## 典型例题一句话思路索引 (书名 | 章节)
- 例8 ） — 明 用反证法. 若 $\sum_{n = 1}^{\infty}|a_{n}|$ 发散，必有 $\sum_{n = 1}^{\infty}|a_{n}| = \infty$ ，则存在自然数 $m_{1} < m_{2} < \ldots < m_{k} < \ldots$ ，使得 [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]
- 例5 ） — 作变换 $\left\{ \begin{matrix} [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]
- 例 13 ） — 答（2014） [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]
- 例 42 ） — (思路待提炼) [《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014) | 附录 D 全国大学生数学竞赛试题（非数学类）]

---
*字符数: 11684 | 切片: puheping_vol3_ch002_p7*
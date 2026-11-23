# 卡片: zhidao_vol2_ch006_p2
来源书名: 《大学数学竞赛指导》
章节: 非数学类模拟试题 1 参考解答
卷/分册: vol2 | 片段: _p2
映射模块: M2-01/M2-02/M2-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $$
\begin{matrix}
E(X) = \int_{\mu}^{\infty}x\frac{1}{\theta}e^{- \frac{x - \mu}{\theta}}dx = \theta + \mu, \\
E(X^{2}) = \int_{\mu}^{\infty}x^{2}\frac{1}{\theta}e^{- \frac{x - \mu}{\theta}}dx = 2\theta^{2} + \mu^{2} + 2\theta\mu, \\
D(X) = E(X^{2}) - \lbrack E(X)\rbrack^{2} = \theta^{2},
\end{matrix}
$$
- $L(\mu,\theta) = \prod_{i = 1}^{n}\frac{1}{\theta}e^{- \frac{X_{i} - \mu}{\theta}} = \left( \frac{1}{\theta} \right)^{n}e^{- \frac{1}{\theta}\sum_{i = 1}^{n}(X_{i} - \mu)},\quad X_{(1)} > \mu,$
- $L(\mu,\theta) = \left( \frac{1}{\theta} \right)^{n}e^{- \frac{1}{\theta}\sum_{i = 1}^{n}(X_{i} - \mu)} \leq \left( \frac{1}{\theta} \right)^{n}e^{- \frac{1}{\theta}\sum_{i = 1}^{n}(X_{i} - X_{(1)})} = L(X_{(1)},\theta),$
- $\frac{\partial\ln L(X_{(1)},\theta)}{\partial\theta} = - \frac{n}{\theta} + \frac{1}{\theta^{2}}\sum_{i = 1}^{n}(X_{i} - X_{(1)}) = 0,$
- $u^{3} + v^{3} + w^{3} - 3uvw = 1.$
- $\lambda f(x_{1}) + (1 - \lambda)f(x_{2}) \leq f\lbrack\lambda x_{1} + (1 - \lambda)x_{2}\rbrack,$
- $f(x_{2}) \leq f(x_{1}) + f'(x_{1})(x_{2} - x_{1}).$
- $f(x + y) = f(x) + f(y) + xy(x + y),$
- $$
\begin{aligned}
\left( 1 + \frac{1}{x} \right)^{x} & = e^{x\ln\left( 1 + \frac{1}{x} \right)} = e^{x\left\lbrack \frac{1}{x} - \frac{1}{2x^{2}} + \frac{1}{3x^{3}} + o\left( \frac{1}{x^{3}} \right) \right\rbrack} = e^{1 - \frac{1}{2x} + \frac{1}{3x^{2}} + o\left( \frac{1}{x^{2}} \right)} \\
 & = e\left\{ 1 - \frac{1}{2x} + \frac{1}{3x^{2}} + o\left( \frac{1}{x^{2}} \right) + \frac{1}{2!}\left\lbrack - \frac{1}{2x} + \frac{1}{3x^{2}} + o\left( \frac{1}{x^{2}} \right) \right\rbrack^{2} + o\left( \frac{1}{x^{2}} \right) \right\} \\
 & = e - \frac{e}{2} \cdot \frac{1}{x} + \frac{11}{24}e \cdot \frac{1}{x^{2}} + o\left( \frac{1}{x^{2}} \right),
\end{aligned}
$$
- $\lim_{x \rightarrow + \infty}\left\{ \frac{e}{2}x + x^{2}\left\lbrack \left( 1 + \frac{1}{x} \right)^{x} - e \right\rbrack \right\} = \lim_{x \rightarrow + \infty}\left\lbrack \frac{e}{2}x - \frac{e}{2}x + \frac{11}{24}e + o(1) \right\rbrack = \frac{11}{24}e.$
- $f'(x) = 3u^{2}u' + 3v^{2}v' + 3w^{2}w' - 3u'vw - 3uv'w - 3uvw',$
- $f'(x) = 3u^{2}w + 3v^{2}u + 3w^{2}v - 3vw^{2} - 3u^{2}w - 3uv^{2} \equiv 0,$
- $u^{3} + v^{3} + w^{3} - 3uvw = 1.$
- $$
\left\{ \begin{matrix}
x^{2} + y^{2} + z^{2} = 1, \\
x = z,
\end{matrix} \right.\
$$
- $$
L:\left\{ \begin{matrix}
2x^{2} + y^{2} = 1, \\
z = 0,
\end{matrix} \right.\
$$
- $m = \iint_{S}^{}(x^{2} + z^{2})dS.$
- $m = \iint_{D}^{}\frac{1 - y^{2}}{\sqrt{1 - x^{2} - y^{2}}}dxdy = \int_{0}^{1}(1 - y^{2})dy\int_{\sqrt{\frac{1 - y^{2}}{2}}}^{\sqrt{1 - y^{2}}}\frac{1}{\sqrt{1 - y^{2} - x^{2}}}dx = \frac{\pi}{6}.$
- $\forall y \geq 0,\quad\lim_{x \rightarrow + \infty}f(x,y) = 0;$
- $\forall x \geq 0,\quad\lim_{y \rightarrow + \infty}f(x,y) = 0.$
- $f_{x}' = (2x - x^{2} - y^{2})e^{- x - y} = 0,\quad f_{y}' = (2y - x^{2} - y^{2})e^{- x - y} = 0,$

## 二级结论与解题套路
(待提炼: 本切片未检测到显式二级结论/解题套路)

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11343 | 切片: zhidao_vol2_ch006_p2*
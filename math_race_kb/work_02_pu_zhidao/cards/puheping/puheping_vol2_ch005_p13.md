# 卡片: puheping_vol2_ch005_p13
来源书名: 《蒲和平_大学生数学竞赛教程》(电子工业出版社, 2014)
章节: 附录B 各章综合题解答
卷/分册: vol2 | 片段: _p13
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
1. D:\math_race_kb\work_02_pu_zhidao\media/media/rId191.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
2. D:\math_race_kb\work_02_pu_zhidao\media/media/rId194.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
3. D:\math_race_kb\work_02_pu_zhidao\media/media/rId197.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
4. D:\math_race_kb\work_02_pu_zhidao\media/media/rId200.jpg  (需结合多模态看图理解后填充几何图/公式图内容)
5. D:\math_race_kb\work_02_pu_zhidao\media/media/rId203.jpg  (需结合多模态看图理解后填充几何图/公式图内容)

## 核心定理与 LaTeX 公式
- $f'(r) = e^{- \int\frac{1}{r}dr}\left\lbrack \int\pi\ln\left( 1 + r^{2} \right)e^{\int\frac{1}{r}dr}dr + C \right\rbrack = \frac{\pi\left( 1 + r^{2} \right)}{2r}\lbrack\ln\left( 1 + r^{2} \right) - 1\rbrack + \frac{1}{r}C$
- $f'(x) = \frac{\pi\left( 1 + x^{2} \right)}{2x}\left\lbrack \ln\left( 1 + x^{2} \right) - 1 \right\rbrack + \frac{C}{x}.$
- $\lim_{x \rightarrow 0^{+}}f'(x) = \lim_{x \rightarrow 0^{+}}\left\lbrack \frac{\pi\left( 1 + x^{2} \right)\ln\left( 1 + x^{2} \right)}{2x} + \frac{2C - \pi - \pi x^{2}}{2x} \right\rbrack = \lim_{x \rightarrow 0^{+}}\frac{2C - \pi - \pi x^{2}}{2x} = 0$
- $$
\begin{aligned}
\lim_{x \rightarrow 0^{+}}\frac{f(x)}{x^{4}} & = \lim_{x \rightarrow 0^{+}}\frac{f'(x)}{4x^{3}} = \frac{\pi}{8}\lim_{x \rightarrow 0^{+}}\frac{1}{x^{3}}\left\lbrack \frac{1 + x^{2}}{x}\ln(1 + x^{2}) - x \right\rbrack \\
 & = \frac{\pi}{8}\lim_{x \rightarrow 0^{+}}\frac{1}{x^{3}}\left\lbrack \frac{1 + x^{2}}{x}\left( x^{2} - \frac{1}{2}x^{4} + o(x^{4}) \right) - x \right\rbrack = \frac{\pi}{8}\lim_{x \rightarrow 0^{+}}\frac{1}{x^{3}}\left( \frac{1}{2}x^{3} + o(x^{3}) \right) = \frac{\pi}{16}.
\end{aligned}
$$
- $\oint_{L(t)}^{}f\left( x^{2} + y^{2} \right)\sqrt{x^{2} + y^{2}}ds = tf\left( t^{2} \right)\oint_{L(t)}^{}ds = 2\pi t^{2}f\left( t^{2} \right)$
- $$
\begin{matrix}
∯_{S(t)}^{}\left( x^{2} + y^{2} + z^{2} \right)dS = t^{2}∯_{S_{1}}^{}dS + ∯_{S_{2}}^{}\left( x^{2} + y^{2} \right)dS = 2\pi t^{4} + \frac{1}{2}\pi t^{4} = \frac{5}{2}\pi t^{4} \\
\iint_{D(t)}^{}f\left( x^{2} + y^{2} \right)d\sigma = \int_{0}^{2\pi}d\varphi\int_{0}^{t}f\left( \rho^{2} \right)\rho d\rho = 2\pi\int_{0}^{t}f\left( \rho^{2} \right)\rho d\rho \\
\iiint_{\Omega(t)}^{}\sqrt{x^{2} + y^{2} + z^{2}}dV = \int_{0}^{2\pi}d\varphi\int_{0}^{\frac{\pi}{2}}d\theta\int_{0}^{t}\sin\theta r^{3}dr = \frac{1}{2}\pi t^{4}
\end{matrix}
$$
- $2\pi t^{2}f(t^{2}) + \frac{5}{2}\pi t^{4} = 2\pi\int_{0}^{t}f(\rho^{2})\rho d\rho + \frac{1}{2}\pi t^{4},\text{即}t^{2}f(t^{2}) + t^{4} = \int_{0}^{t}f(\rho^{2})\rho d\rho$
- $\int_{0}^{x}\frac{1}{2}(z')^{2}dt = \frac{z^{2}}{x},(x > 0)$
- $$
\begin{aligned}
 & \frac{1}{2}(z')^{2} = \frac{x \cdot 2zz' - z^{2}}{x^{2}} \Rightarrow x^{2}(z')^{2} - 4xzz' + 2z^{2} = 0 \\
 & \Rightarrow (xz' - r_{1}z)(xz' - r_{2}z) = 0,(x > 0),\text{其中}r_{1} = 2 + \sqrt{2},r_{2} = 2 - \sqrt{2}.
\end{aligned}
$$
- $T = \int_{0}^{1200}\frac{dx}{1000 - (x/12)} = 12\ln\frac{10}{9}$
- $- \ln(1 - x) = x + \frac{1}{2}x^{2} + \frac{1}{3}x^{3} + \frac{1}{4}x^{4} + \ldots$
- $\frac{1}{10} + \frac{1}{200} + \frac{1}{3000} < - \ln\frac{9}{10} < \frac{1}{10} + \frac{1}{200} + \frac{1}{3}\sum_{n = 3}^{\infty}\left( \frac{1}{10} \right)^{n}$
- $T = \frac{900^{2} - 1000^{2}}{2k} = \frac{342}{271} \approx 1.26(\text{秒}).$
- $$
\left\{ \begin{matrix}
x = \rho\cos\theta \\
y = \rho\sin\theta \\
z = h - \frac{h}{R}\rho
\end{matrix} \right.\ \quad(0 \leq \theta \leq 2\pi,\rho = \rho(\theta))
$$
- $\dot{\mathbf{r}} = (\dot{x},\dot{y},\dot{z}) = \left( \rho'\cos\theta - \rho\sin\theta,\rho'\sin\theta + \rho\cos\theta, - \frac{h}{R}\rho' \right)$
- $(\mathbf{k},\dot{\mathbf{r}}) = \frac{\pi}{4} \Rightarrow \cos\frac{\pi}{4} = \frac{\mathbf{k} \cdot \dot{\mathbf{r}}}{\parallel \mathbf{k} \parallel \cdot \parallel \dot{\mathbf{r}} \parallel} = \frac{- \frac{h}{R}\rho'}{\sqrt{\rho^{'2} + \rho^{2} + \frac{h^{2}}{R^{2}}\rho^{'2}}},$
- $\tan\alpha = \tan(\omega + \beta) = \frac{\tan\omega + \tan\beta}{1 - \tan\omega\tan\beta},\quad\text{即}\frac{dy}{dx} = \frac{\frac{1}{a} + \frac{y}{x}}{1 - \frac{1}{a} \cdot \frac{y}{x}} = \frac{1 + a \cdot \frac{y}{x}}{a - \frac{y}{x}}$
- $\ln\left( x^{2} + y^{2} \right) - 2a\arctan\frac{y}{x} = C$
- $$
\begin{aligned}
\tan\beta = \tan(\omega + \alpha) & = \frac{\tan\omega + \tan\alpha}{1 - \tan\omega\tan\alpha},\text{即}\frac{y}{x} = \frac{\frac{1}{a} + \frac{dy}{dx}}{1 - \frac{1}{a} \cdot \frac{dy}{dx}} \\
 & \ln(x^{2} + y^{2}) + 2a\arctan\frac{y}{x} = C
\end{aligned}
$$
- $\frac{dy}{dx} = \frac{x - y}{- y - x}$

## 二级结论与解题套路
- 8.  解 方法1 运动的微分方程是 $m\frac{d^{2}x}{dt^{2}} = - k\frac{dx}{dt}$ .
- 方法2 设 $t$ 时刻的速度为 $v$ ，由题意 $\frac{dv}{dt} = \frac{k}{v}$ ( $k$ 为常数) $\Rightarrow \frac{1}{2}v^{2} = kt + c_{1}$ .
- 注：方程（\*）也可由以下方法得到：

## 典型例题一句话思路索引 (书名 | 章节)
(本切片未检测到编号例题)

---
*字符数: 11703 | 切片: puheping_vol2_ch005_p13*
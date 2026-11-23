# 卡片: zhidao_vol1_ch003_p4
来源书名: 《大学数学竞赛指导》
章节: 定积分与重积分
卷/分册: vol1 | 片段: _p4
映射模块: M1-01/M1-02/M1-03

## 图片/多模态
图片链接: 无

## 核心定理与 LaTeX 公式
- $F(t) = \int_{0}^{t}f^{2}(x)dx\int_{0}^{t}xf(x)dx - \int_{0}^{t}f(x)dx\int_{0}^{t}xf^{2}(x)dx,\quad 0 \leq t \leq 1.$
- $$
\begin{aligned}
F'(t) & = f^{2}(t)\int_{0}^{t}xf(x)dx + tf(t)\int_{0}^{t}f^{2}(x)dx - f(t)\int_{0}^{t}xf^{2}(x)dx - tf^{2}(t)\int_{0}^{t}f(x)dx \\
 & = f(t)\int_{0}^{t}(x - t)\lbrack f(t) - f(x)\rbrack f(x)dx.
\end{aligned}
$$
- $(x - t)\lbrack f(t) - f(x)\rbrack f(x) \geq 0,\quad f(t) > 0,$
- $$
\begin{aligned}
B & = \iint_{D_{1}}^{}(1 - xy)dxdy + \iint_{D_{2}}^{}(xy - 1)dxdy \\
 & = \int_{0}^{\frac{1}{2}}dx\int_{0}^{2}(1 - xy)dy + \int_{\frac{1}{2}}^{2}dx\int_{0}^{\frac{1}{x}}(1 - xy)dy + \int_{\frac{1}{2}}^{2}dx\int_{\frac{1}{x}}^{2}(xy - 1)dy \\
 & = \frac{3}{2} + \ln 2.
\end{aligned}
$$
- $$
J = \frac{\partial(x,y)}{\partial(u,v)} = \left| \begin{matrix}
x_{u}' & x_{v}' \\
y_{u}' & y_{v}'
\end{matrix} \right| = \left| \begin{matrix}
\frac{1}{1 + v} & - \frac{u}{(1 + v)^{2}} \\
\frac{v}{1 + v} & \frac{u}{(1 + v)^{2}}
\end{matrix} \right| = \frac{u}{(1 + v)^{2}}.
$$
- $$
\begin{aligned}
\iint_{D}^{}\frac{(x + y)\ln\left( 1 + \frac{y}{x} \right)}{\sqrt{1 - x - y}}dxdy & = \int_{0}^{1}du\int_{0}^{+ \infty}\frac{u\ln(1 + v)}{\sqrt{1 - u}}\frac{u}{(1 + v)^{2}}dv \\
 & = \int_{0}^{1}\frac{u^{2}}{\sqrt{1 - u}}du\int_{0}^{+ \infty}\frac{\ln(1 + v)}{(1 + v)^{2}}dv = \frac{16}{15} \cdot 1 = \frac{16}{15}.
\end{aligned}
$$
- $$
\begin{aligned}
 & \int_{0}^{+ \infty}\frac{\ln(1 + v)}{(1 + v)^{2}}dv = - \int_{0}^{+ \infty}\ln(1 + v)d\frac{1}{1 + v} \\
 & \quad\quad = - \left. \ \frac{\ln(1 + v)}{1 + v} \right|_{0}^{+ \infty} + \int_{0}^{+ \infty}\frac{1}{(1 + v)^{2}}dv = 1.
\end{aligned}
$$
- $$
x = v,y = u - v,D':0 \leq u \leq 1,0 \leq v \leq u,J = \frac{\partial(x,y)}{\partial(u,v)} = \left| \begin{matrix}
0 & - 1 \\
1 & - 1
\end{matrix} \right| = - 1.
$$
- $\iint_{D}^{}\frac{(x + y)\ln\left( 1 + \frac{y}{x} \right)}{\sqrt{1 - x - y}}dxdy = \int_{0}^{1}du\int_{0}^{u}\frac{u}{\sqrt{1 - u}}\ln\frac{u}{v}dv = \int_{0}^{1}\frac{u^{2}}{\sqrt{1 - u}}du = \frac{16}{15}.$
- $e^{f(x) - f(y)} \geq 1 - f(x) - f(y).$
- $$
\begin{aligned}
 & \int_{0}^{1}e^{f(x)}dx\int_{0}^{1}e^{- f(y)}dy \geq \int_{0}^{1}dx\int_{0}^{1}(1 - f(x) - f(y))dy \\
 & \quad\quad = 1 - \int_{0}^{1}dx\int_{0}^{1}f(x)dy - \int_{0}^{1}dx\int_{0}^{1}f(y)dy = 1.
\end{aligned}
$$
- $\int_{0}^{1}\frac{f(x)}{1 - f(x)}dx \geq \frac{\int_{0}^{1}f(x)dx}{1 - \int_{0}^{1}f(x)dx}.$
- $\int_{0}^{1}f(x) \bullet \left\lbrack \frac{1}{1 - f(x)} - 1 \right\rbrack dx - \int_{0}^{1}\frac{f(x)}{1 - f(x)}dx\int_{0}^{1}f(x)dx \geq 0,$
- $\int_{0}^{1}\frac{f^{2}(x)}{1 - f(x)}dxdy - \int_{0}^{1}\frac{f(x)f(y)}{1 - f(x)}dxdy \geq 0,$
- $I = \int_{0}^{1}\frac{f(x)}{1 - f(x)}\lbrack f(x) - f(y)\rbrack dxdy \geq 0.$
- $$
\begin{aligned}
I & = \frac{1}{2}\int_{0}^{1}\lbrack f(x) - f(y)\rbrack\left\lbrack \frac{f(x)}{1 - f(x)} - \frac{f(y)}{1 - f(y)} \right\rbrack dxdy \\
 & = \frac{1}{2}\int_{0}^{1}\frac{\lbrack f(x) - f(y)\rbrack^{2}}{\lbrack 1 - f(x)\rbrack\lbrack 1 - f(y)\rbrack}dxdy \geq 0.
\end{aligned}
$$
- $\int_{0}^{1}f(x)dx\int_{0}^{1}\frac{1}{f(x)}dx \leq \frac{9}{8}.$
- $\int_{0}^{1}\frac{\lbrack f(x) - 1\rbrack\lbrack f(x) - 2\rbrack}{f(x)}dx \leq 0,$
- $\int_{0}^{1}f(x)dx + 2\int_{0}^{1}\frac{1}{f(x)}dx \leq 3,$
- $2\sqrt{2\int_{0}^{1}f(x)dx \cdot \int_{0}^{1}\frac{1}{f(x)}dx} \leq 3,$

## 二级结论与解题套路
- 从而 $F'(t) \geq 0$ ，故 $F(t)$ 在 $\lbrack 0,1\rbrack$ 上单调增加.又 $F(0) = 0$ ，故 $F(1) \geq F(0) = 0$ 所以结论成立.
- (2) 由条件知 $\iint_{D}^{}(xy - 1)f(x,y)dxdy = 1$ ，从而由二重积分的性质知 $\iint_{D}^{}|xy - 1||f(x,y)|dxdy \geq 1.$
- 又由二重积分中值定理知，存在 $(\xi,\eta) \in D$ ，使得
- 解 方法1 令 $u = x + y,v = \frac{y}{x}$ , 则 $x = \frac{u}{1 + v},y = \frac{uv}{1 + v},D':0 \leq u \leq 1$ , $v \geq 0$ , 且
- 方法2 令 $u = x + y,v = x$ ，则
- 证 方法 1 将二次积分化为累次积分: $I = \int_{0}^{1}e^{f(x)}dx\int_{0}^{y}e^{- f(y)}dy = \iint_{D}^{}e^{f(x) - f(y)}dxdy$ . 由对称性, 知 $I = \iint_{D}^{}e^{f(y) - f(x)}dxdy = \frac{1}{2}\iint_{D}^{}\left( \frac{e^{f(y)}}{e^{f(x)}} + \frac{
- 方法2 由泰勒公式知， $\forall x \in \mathbb{R}$ ，恒有
- 注 练习：试证明 $\iint_{D}^{}\frac{\ln(2 + x^{2})}{\ln(2 + y^{2})}dxdy \geq 1,D:0 \leq x \leq 1,0 \leq y \leq 1.$
- 注 此结论可推广为康托罗维奇(Kantorovich)不等式：设 $f(x)$ 为 $\lbrack a,b\rbrack$ 上的一个正值连续函数，记 $m = \min_{x \in \lbrack a,b\rbrack}f(x),M = \max_{x \in \lbrack a,b\rbrack}f(x)$ ，那么有
- 注 在计算积分 $\int_{0}^{1}u(y)dy\int_{0}^{y}u(y - x)dx$ 时，可采用以下方法：
- 解 方法1 用截面法. 任取平面 $z = z(0 \leq z \leq 1)$ 截立体 $\Omega$ 得截面
- 方法2 作广义球坐标变换： $x = ar\sin\varphi\cos\theta,y = br\sin\varphi\sin\theta,z = cr\cos\varphi$ ，则
- 注 推广：由方程 $\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} \right)^{n} + \frac{z^{2n}}{c^{2n}} = \left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} \right)^{n}z$ 所确定的曲面 $\Sigma$ 所围空间立体 $\Omega$ 的体积，其中 $a,b,c$ 为正常数.

## 典型例题一句话思路索引 (书名 | 章节)
- 例2.47 设 $D = \{(x,y)|0 \leq x \leq 2,0 \leq y \leq 2\}$ , (1) 计算 — 存在 $(\xi,\eta) \in D$ , 使得 $|f(\xi,\eta)| \geq \frac{1}{B}$ . [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.48 计算 $\iint_{D}^{}\frac{(x + y)\ln\left( 1 + \frac{y}{x} \right)}{\sqrt{1 - x - y}}dxdy$ ，其中 $D:x + y \leq 1,x \geq 0,y \geq 0$ — 方法1 令 $u = x + y,v = \frac{y}{x}$ , 则 $x = \frac{u}{1 + v},y = \frac{uv}{1 + v},D':0 \leq u \leq 1$ , $v \geq 0$ , 且 [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.49 设函数 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续， — 明： $\int_{0}^{1}e^{f(x)}dx\int_{0}^{y}e^{- f(y)}dy \geq 1.$ [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.50 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，且 $0 \leq f(x) < 1$ ，试证 — $$\int_{0}^{1}\frac{f(x)}{1 - f(x)}dx \geq \frac{\int_{0}^{1}f(x)dx}{1 - \int_{0}^{1}f(x)dx}.$$ [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.51 设 $f(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，且 $1 \leq f(x) \leq 2$ ， — 明： [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.52 设 $u(x)$ 在 $\lbrack 0,1\rbrack$ 上连续，且 $u(x) = 1 + \lambda\int_{x}^{1}u(y)u(y - x)dy$ — 明 $\lambda \leq \frac{1}{2}$ . [《大学数学竞赛指导》 | 定积分与重积分]
- 例2.53 求由方程 $\left( \frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} \right)^{2} + \frac{z^{4}}{c^{4}} = z$ 所确定的曲面 $\Sigma$ 所围空间立体 $\Omega$ 的体积，其中 $a,b,c$ 为正常数 — 方法1 用截面法. 任取平面 $z = z(0 \leq z \leq 1)$ 截立体 $\Omega$ 得截面 [《大学数学竞赛指导》 | 定积分与重积分]

---
*字符数: 9968 | 切片: zhidao_vol1_ch003_p4*
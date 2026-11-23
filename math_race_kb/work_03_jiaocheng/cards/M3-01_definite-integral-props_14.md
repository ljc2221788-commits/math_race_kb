---
id: M3-01
tags: [M3-01, M3-02, M1-02]
source: 大学生数学竞赛教程
chapter: 第3章 §3.2 定积分
examples: [例22-28]
difficulty: 中等
---

# 定积分计算八大特性与恒等式

## 核心内容

定积分计算中，善用积分的结构性特性可大幅简化运算，竞赛中常以"计算含参积分"或"证明积分等式"形式出现。

## 方法要点

### 1. 区间可加性与换元同步改限

$$\int_a^b f(x)dx = \int_a^c f(x)dx + \int_c^b f(x)dx$$

换元时必须同步改变积分上下限。特别地，$\int_a^b f(x)dx = \int_a^b f(a+b-x)dx$（$x \to a+b-x$）。

### 2. 对称区间奇偶性

$$\int_{-a}^{a} f(x) dx = \begin{cases} 2\int_0^a f(x)dx, & f \text{ 偶} \\ 0, & f \text{ 奇} \end{cases}$$

**推广**：$\int_a^b f(x)dx = \int_a^b f(a+b-x)dx$，若 $f(x) = f(a+b-x)$ 则积分等于 $\int_a^{(a+b)/2} f(x)dx \cdot 2$。

### 3. 周期函数积分

若 $f$ 周期为 $T$，则 $\int_a^{a+T} f(x)dx$ 与 $a$ 无关。

**充要条件**：$f$ 周期 $T$ → $\int_0^x f(t)dt$ 也是周期 $T$ $\iff$ $\int_0^T f(t)dt = 0$。

### 4. Wallis（瓦里斯）公式

$$\int_0^{\pi/2} \sin^n x dx = \int_0^{\pi/2} \cos^n x dx = \begin{cases} \frac{(n-1)!!}{n!!} \cdot \frac{\pi}{2}, & n \text{ 偶} \\ \frac{(n-1)!!}{n!!}, & n \text{ 奇} \end{cases}$$

即偶数 $n$：$\frac{1 \cdot 3 \cdot 5 \cdots (n-1)}{2 \cdot 4 \cdot 6 \cdots n} \cdot \frac{\pi}{2}$；奇数 $n$：$\frac{1 \cdot 3 \cdot 5 \cdots (n-1)}{2 \cdot 4 \cdot 6 \cdots n}$。

**应用**：与定积分定义求极限（M1-02_card05）结合，求 $\lim_{n \to \infty} \left(\prod_{k=1}^{n} \frac{2k}{2k-1} \cdot \frac{2k}{2k+1}\right)$ 等。

### 5. 含参积分求导（Feynman 技巧）

设 $F(a) = \int_0^{\pi/2} \ln(a^2\cos^2 x + b^2\sin^2 x)dx$，则：
$$F'(a) = 2a\int_0^{\pi/2} \frac{\cos^2 x}{a^2\cos^2 x + b^2\sin^2 x}dx = \frac{\pi}{a+b}$$
（通过 $x \to \frac{\pi}{2}-x$ 和相加化简）

### 6. 积分恒等式推导

- $\int_0^{\pi/2} \sin^n x dx = \int_0^{\pi/2} \cos^n x dx$（$x \to \frac{\pi}{2}-x$）
- $\int_0^{\pi/2} \frac{\sin x}{\sin x + \cos x} dx = \int_0^{\pi/2} \frac{\cos x}{\sin x + \cos x} dx = \frac{\pi}{4}$
- $\int_0^a f(x)dx = \int_0^a f(a-x)dx$

### 7. 变限积分求导

设 $\Phi(x) = \int_a^{g(x)} f(t)dt$，则 $\Phi'(x) = f(g(x))g'(x)$。

**求导去参技巧**：
- 换元去参：$\int_a^x f(t)g(x-t)dt$ → 令 $u = x-t$
- Leibniz 公式：$\frac{d}{dx}\int_{\alpha(x)}^{\beta(x)} f(x,t)dt = f(x,\beta(x))\beta'(x) - f(x,\alpha(x))\alpha'(x) + \int_{\alpha(x)}^{\beta(x)} \frac{\partial f}{\partial x}(x,t)dt$
- 积分中值定理去积分号：$\frac{f(a)+f(b)}{b-a}$ 型

### 8. 变限积分奇偶性

- $f$ 奇 → $\int_0^x f(t)dt$ 偶
- $f$ 偶 → $\int_0^x f(t)dt$ 奇 $\iff$ $f(0) = 0$

## 典型例题

**例22**（对称性）：$\int_{-\pi/2}^{\pi/2} \frac{x^2\sin x}{1+\cos x} dx = 0$（奇函数对称区间）。

**例24**（Wallis）：$\int_0^{\pi/2} \sin^4 x dx = \frac{3}{4}\cdot\frac{1}{2}\cdot\frac{\pi}{2} = \frac{3\pi}{16}$。

**例25**（含参积分）：$F(a) = \int_0^{\pi/2} \ln(a^2\cos^2 x + b^2\sin^2 x)dx = \pi\ln\frac{a+b}{2}$（$a,b > 0$）。

**例26**（变限积分）：设 $f(x) = \int_0^x \sin t dt$，求 $f''(x) = \sin x$。

**例28**（积分等式证明）：$\int_0^1 x^n(1-x)^n dx = \frac{[(n!)^2]}{(2n+1)!}$（利用 $\beta$ 函数或分部积分递推）。

## 公式速查表

```
区间可加: ∫_a^b f = ∫_a^c f + ∫_c^b f
换元改限: ∫_a^b f(x)dx = ∫_{g(a)}^{g(b)} f(g(t))g'(t)dt
对称: ∫_a^b f(x)dx = ∫_a^b f(a+b-x)dx
偶函数: ∫_{-a}^a f(x)dx = 2∫_0^a f(x)dx (f 偶)
奇函数: ∫_{-a}^a f(x)dx = 0 (f 奇)
周期: ∫_a^{a+T} f(x)dx = ∫_0^T f(x)dx (f 周期 T)
变限求导: d/dx [∫_a^{g(x)} f(t)dt] = f(g(x))·g'(x)
Leibniz: d/dx [∫_{α(x)}^{β(x)} f(x,t)dt] = f(x,β)β' - f(x,α)α' + ∫ ∂f/∂x
Wallis: ∫_0^{π/2} sinⁿx dx = (n-1)!!/n!! · (π/2 if n 偶, 1 if n 奇)
Feynman: F'(a) = ∫ (∂F/∂a) dx
```

## 方法决策树

```
计算定积分 ∫f(x)dx:
│
├─ 积分区间是否对称 [-a,a]?
│  ├─ 是 → 判断奇偶性
│  │  ├─ f 奇 → 积分 = 0
│  │  └─ f 偶 → 积分 = 2∫_0^a f
│  └─ 否 → 继续
│
├─ f 是否周期 T?
│  └─ 是 → ∫_a^{a+T} f = ∫_0^T f (与 a 无关)
│
├─ 是否含参积分 F(a) = ∫f(a,x)dx?
│  └─ 是 → Feynman: 对 a 求导 → 算简单积分 → 积分回 a
│
├─ 是否含 sinⁿx 或 cosⁿx?
│  └─ 是 → Wallis 公式
│
└─ 是否含 ∫_0^a f(x)g(a-x)dx?
   └─ 换元 u = a-x → 利用对称性
```

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 换元后忘记改上下限 | 换元必须同步改变积分限 |
| 2 | 周期函数积分区间搞错 | ∫_a^{a+T} 与 a 无关，可改为 ∫_0^T |
| 3 | 变限积分求导忘乘 g'(x) | d/dx ∫_a^{g(x)} f = f(g(x))·g'(x) |
| 4 | Wallis 公式奇偶混淆 | n 偶含 π/2，n 奇不含 |
| 5 | 奇偶性判断错误 | 先化简 f，再判断 |

## 竞赛关联

- 定积分计算特性是竞赛计算题的必备基础
- Wallis 公式 + 定积分定义 → 无穷乘积极限（跨 M1-02）
- 含参积分求导（Feynman）是积分不等式证明的核心工具
- 变限积分奇偶性在函数方程题中高频出现
- 积分中值定理去积分号与微分中值定理（M2-02）交叉应用

---
id: M3-01
tags: [M3-01, M3-02, M1-02]
source: 大学生数学竞赛教程
chapter: 第3章 §3.1 不定积分
examples: [例13-21]
difficulty: 中等
quality: ★★★
---

# 不定积分计算八大技巧

## 核心内容

不定积分是竞赛计算题的基础，核心在于识别被积函数类型并选择恰当方法。

## 公式速查表

| 公式 | 内容 |
|------|------|
| 凑微分 | $\int f(g(x))g'(x)dx = \int f(g)dg$ |
| 三角代换 | $\sqrt{a^2-x^2} \to x = a\sin t$；$\sqrt{x^2-a^2} \to x = a\sec t$；$\sqrt{a^2+x^2} \to x = a\tan t$ |
| 分部积分 | $\int u\,dv = uv - \int v\,du$ |
| 循环分部 | $\int e^{ax}\sin bx\,dx = \frac{e^{ax}(a\sin bx - b\cos bx)}{a^2+b^2} + C$ |
| 递推积分 | $\int \sin^n x\,dx = -\frac{1}{n}\sin^{n-1}x\cos x + \frac{n-1}{n}\int \sin^{n-2}x\,dx$ |
| Wallis 公式 | $\int_0^{\pi/2}\sin^n x\,dx = \int_0^{\pi/2}\cos^n x\,dx = \frac{(n-1)!!}{n!!}$（$n$ 偶：乘 $\frac{\pi}{2}$；$n$ 奇：不乘） |
| 部分分式 | $\frac{P(x)}{Q(x)}$（$\deg P < \deg Q$）→ 真分式分解 → 逐项积分 |
| 分段函数原函数 | 分段积分 + 连续性条件 $G(a)+C_1 = H(a)+C_2$ |
| 隐函数参数化 | $\int y\,dx = \int \psi(t)\varphi'(t)\,dt$ |
| 含参积分求导 | $\frac{d}{da}\int_a^b f(x,a)dx = \int_a^b \frac{\partial f}{\partial a}dx - f(b,a) + f(a,a)$（Feynman 技巧） |

## 方法要点

### 1. 凑微分法（第一类换元）

| 被积形式 | 凑微分识别 |
|---------|-----------|
| $\int f(g(x))g'(x)dx$ | 凑 $du = g'(x)dx$ |
| $\int f(x^2) \cdot x dx$ | $x dx = \frac{1}{2} d(x^2)$ |
| $\int f(\sin x) \cos x dx$ | $\cos x dx = d(\sin x)$ |
| $\int f(e^x) e^x dx$ | $e^x dx = d(e^x)$ |
| $\int f(\ln x) \frac{dx}{x}$ | $\frac{dx}{x} = d(\ln x)$ |
| $\int f(\frac{1}{x}) \frac{dx}{x^2}$ | $\frac{dx}{x^2} = -d(\frac{1}{x})$ |

**三角代换表**（根号消去）：

| 被积函数 | 代换 | 说明 |
|---------|------|------|
| $\int \sqrt{a^2-x^2} dx$ | $x = a\sin t$ | $t \in (-\frac{\pi}{2}, \frac{\pi}{2})$ |
| $\int \sqrt{x^2-a^2} dx$ | $x = a\sec t$ | 或 $x = a\cosh t$ |
| $\int \sqrt{a^2+x^2} dx$ | $x = a\tan t$ | 或 $x = a\sinh t$ |
| $\int \sqrt{ax^2+bx+c} dx$ | 配方后三角代换 | 判别式分三种情况 |

### 2. 第二类换元（根式代换）

- $\int \sqrt[n]{ax+b} dx$ → $t = \sqrt[n]{ax+b}$
- $\int \frac{dx}{\sqrt{x^2\pm a^2}}$ → $t = x \pm \sqrt{x^2\mp a^2}$（三角代换或双曲代换）
- **万能代换**：$\int R(\sin x, \cos x) dx$，令 $t = \tan\frac{x}{2}$

### 3. 三角函数积分分解

$$\int \sin^n x \cos^m x dx$$

- **奇次幂**：留一个 $\sin x$ 或 $\cos x$，其余用倍角降次 $\sin^2 x = \frac{1-\cos 2x}{2}$
- **偶次幂**：全部倍角降次
- 公式：$\int \sin^n x dx = -\frac{1}{n}\sin^{n-1}x \cos x + \frac{n-1}{n}\int \sin^{n-2} x dx$

### 4. 分部积分法 $\int u dv = uv - \int v du$

**u-dv 选择原则**（LIATE 法则）：对数 → 反三角 → 代数 → 三角 → 指数

| 被积函数类型 | u 的选择 | dv 的选择 |
|------------|---------|----------|
| $x^n e^{ax} dx$ | $x^n$ | $e^{ax} dx$ |
| $x^n \sin ax dx$ | $x^n$ | $\sin ax dx$ |
| $\ln x \cdot f(x) dx$ | $\ln x$ | $f(x) dx$ |
| $\arctan x \cdot f(x) dx$ | $\arctan x$ | $f(x) dx$ |

**循环分部**：$\int e^{ax}\sin bx dx$ → 分部两次后出现原积分，解方程得：
$$\int e^{ax}\sin bx dx = \frac{e^{ax}(a\sin bx - b\cos bx)}{a^2+b^2} + C$$

### 5. 有理函数部分分式分解

$$\frac{P(x)}{Q(x)} = \text{多项式} + \frac{A_1}{x-x_1} + \frac{A_2}{(x-x_2)^2} + \frac{Bx+C}{x^2+px+q} + \cdots$$

关键：真分式分解后逐项积分，$\int \frac{dx}{x-a} = \ln|x-a|$，$\int \frac{dx}{x^2+a^2} = \frac{1}{a}\arctan\frac{x}{a}$。

### 6. 分段函数不定积分（例21）

设 $f(x) = \begin{cases} g(x), & x < a \\ h(x), & x \ge a \end{cases}$

原函数 $F(x)$ 必须满足：
1. $x < a$ 时 $F = G + C_1$（$G$ 是 $g$ 的原函数）
2. $x \ge a$ 时 $F = H + C_2$（$H$ 是 $h$ 的原函数）
3. **连续性**：$G(a) + C_1 = H(a) + C_2$ → 确定常数关系

**关键错误**：不能独立确定 $C_1, C_2$，必须用连续性条件关联。

### 7. 隐函数参数化积分

若 $y = y(x)$ 由方程 $F(x, y) = 0$ 确定，可通过参数化 $x = \varphi(t), y = \psi(t)$ 将 $\int y dx$ 化为 $\int \psi(t)\varphi'(t)dt$。

### 8. 竞赛高频题型

- **递推积分**：$I_n = \int \sin^n x dx$ → $I_n = \frac{n-1}{n} I_{n-2}$
- **含参积分**：$\int \frac{dx}{(x+a)(x+b)}$ → 部分分式 $\frac{1}{b-a}\left(\frac{1}{x+a} - \frac{1}{x+b}\right)$
- **绝对值处理**：$\int |f(x)| dx$ 需先确定零点分段

### 9. 方法决策树

```
被积函数类型
├─ 复合函数 f(g(x))·g'(x) → 凑微分（第一类换元）
├─ 含根号 √(ax²+bx+c) → 三角代换（配方后）
├─ 含根式 √[n]{ax+b} → 第二类换元（t = √[n]{ax+b}）
├─ 三角有理式 R(sin,cos) → 万能代换 t = tan(x/2)
├─ 幂指函数 xⁿ·e^(ax) → 分部积分（LIATE：u = xⁿ）
├─ 循环类型 e^(ax)sin(bx) → 循环分部（两次分部解方程）
├─ 有理函数 P(x)/Q(x)
│   ├─ deg P ≥ deg Q → 多项式除法
│   └─ deg P < deg Q → 部分分式分解
├─ 分段函数 → 分段积分 + 连续性条件
├─ 隐函数 → 参数化
└─ 递推类型 ∫sinⁿx → 递推公式 Iₙ = (n-1)/n · Iₙ₋₂
```

## 典型例题

**例13**（三角代换）：$\int \frac{dx}{\sqrt{x^2+a^2}}$。令 $x = a\tan t$：
$$= \int \frac{a\sec^2 t dt}{a\sec t} = \int \sec t dt = \ln|\sec t + \tan t| + C = \ln\left|x + \sqrt{x^2+a^2}\right| + C$$

**例15**（循环分部）：$\int e^x \sin x dx$。两次分部后：
$$I = e^x\sin x - I \Rightarrow I = \frac{e^x(\sin x - \cos x)}{2} + C$$

**例17**（部分分式）：$\int \frac{x^2+1}{(x^2+1)(x-1)} dx = \int \frac{1}{x-1} dx + \int \frac{x^2+1}{(x^2+1)(x-1)} - \frac{1}{x-1} \cdot \frac{x^2+1}{x^2+1} dx$
实际：$\frac{x^2+1}{(x^2+1)(x-1)} = \frac{1}{x-1}$ → $\int \frac{dx}{x-1} = \ln|x-1| + C$。

**例21**（分段函数）：$f(x) = \begin{cases} \sin x, & x < 0 \\ \cos x - 1, & x \ge 0 \end{cases}$
原函数：$F(x) = \begin{cases} -\cos x + C_1, & x < 0 \\ \sin x + C_2, & x \ge 0 \end{cases}$
连续性：$-1 + C_1 = C_2$，令 $C_1 = C$，则 $C_2 = C - 1$。

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 凑微分后忘记乘系数 | $x\,dx = \frac{1}{2}d(x^2)$，$\frac{dx}{x^2} = -d(\frac{1}{x})$，系数不能省 |
| 2 | 三角代换后忘记还原 | 代换 $x = a\sin t$ 后必须用 $t = \arcsin\frac{x}{a}$ 还原，并画三角形求 $\cos t$ |
| 3 | 分部积分 u-dv 选择错误 | 按 LIATE 法则：对数 → 反三角 → 代数 → 三角 → 指数；u 选求导后简化的 |
| 4 | 循环分部方程解错 | $\int e^x\sin x\,dx$：两次分部得 $I = e^x\sin x - e^x\cos x - I$ → $2I = e^x(\sin x - \cos x)$ → $I = \frac{e^x(\sin x - \cos x)}{2} + C$ |
| 5 | 分段函数原函数常数独立确定 | 必须用连续性条件 $G(a)+C_1 = H(a)+C_2$ 关联，不可取 $C_1 = C_2 = 0$ |
| 6 | 部分分式分解后未验证 | 分解后通分验证：$\frac{A_1}{x-x_1} + \frac{A_2}{x-x_2} + \cdots = \frac{P(x)}{Q(x)}$ |

## 竞赛关联

- 不定积分计算是几乎所有高等数学竞赛的基础技能
- 分段函数原函数的连续性问题在选择题中高频出现
- 递推积分公式（Wallis 公式）与定积分定义求极限（M1-02）紧密关联
- 含参积分对参数求导（Feynman 技巧）是积分不等式证明的核心方法

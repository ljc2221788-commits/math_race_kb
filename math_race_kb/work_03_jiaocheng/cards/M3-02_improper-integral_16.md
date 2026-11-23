---
id: M3-02
tags: [M3-02, M1-02]
source: 大学生数学竞赛教程
chapter: 第3章 §3.3 反常积分
examples: [例54-62]
difficulty: 中等
quality: ★★
---

# 反常积分敛散性判定体系

## 核心内容

反常积分分两类：无穷限（$\int_a^{+\infty}$）和瑕积分（$\int_a^b$，被积函数在端点无界）。竞赛中常考敛散性判定与奇点拆分。

## 公式速查表

| 类型 | 判据 | 条件 |
|------|------|------|
| $\int_1^{+\infty} \frac{dx}{x^p}$ | $p > 1$ 收敛 | $p$-级数型 |
| $\int_1^{+\infty} \frac{dx}{x(\ln x)^p}$ | $p > 1$ 收敛 | 代换 $u = \ln x$ |
| $\int_0^1 \frac{dx}{x^q}$ | $q < 1$ 收敛 | 瑕点 $x = 0$ |
| $\int_0^1 \frac{dx}{x^q (\ln x)^p}$ | $q < 1$ 收；$q = 1$ 时 $p > 1$ 收 | 代换 $u = -\ln x$ |
| $\int_0^{+\infty} e^{-x} x^n dx$ | 收敛，$= n!$ | $\Gamma$ 函数 |
| $\int_0^{+\infty} e^{-x^2} dx$ | 收敛，$= \frac{\sqrt{\pi}}{2}$ | Gauss 积分 |
| $\int_0^{+\infty} \frac{\sin x}{x} dx$ | 条件收敛 | Dirichlet 判别法 |
| $\int_a^b \frac{dx}{(x-a)^q}$ | $q < 1$ 收敛 | 奇点 $x = a$ |

**单调函数积分估计**（$f$ 单调递减，$f \ge 0$）：
$$\int_1^{n+1} f(x) dx \le \sum_{k=1}^{n} f(k) \le f(1) + \int_1^{n} f(x) dx$$

## 方法决策树

```
判断 ∫f 的敛散性
│
├─ f ≥ 0（正项积分）
│   ├─ 比较法：找 g（p-级数型）
│   │   ├─ 0 ≤ f ≤ g 且 ∫g 收敛 → ∫f 收敛
│   │   └─ f ≥ g ≥ 0 且 ∫g 发散 → ∫f 发散
│   ├─ 极限比较法：lim f/g = c（0 < c < ∞）→ 同敛散
│   └─ p-级数型直接判定
│
├─ f 变号（条件收敛）
│   ├─ 先判绝对收敛：∫|f| 收敛？
│   │   ├─ 是 → 绝对收敛
│   │   └─ 否 → 检查条件收敛
│   ├─ Dirichlet 判别法：f 单调→0 + g 变上限有界 → ∫fg 收敛
│   └─ Abel 判别法：∫f 收敛 + g 单调有界 → ∫fg 收敛
│
└─ 多个奇点
    └─ 拆分：每个奇点单独判断 → 全部收敛才整体收敛
```

## 方法要点

### 1. 无穷限反常积分 $\int_a^{+\infty} f(x)dx$

**比较审敛法**：
- 若 $0 \le f(x) \le g(x)$ 且 $\int_a^{+\infty} g$ 收敛 → $\int_a^{+\infty} f$ 收敛
- 若 $f(x) \ge g(x) \ge 0$ 且 $\int_a^{+\infty} g$ 发散 → $\int_a^{+\infty} f$ 发散

**极限比较法**：$\lim_{x\to+\infty} \frac{f(x)}{g(x)} = c$（$0 < c < +\infty$）→ 两者同敛散。

**$p$-级数型**：$\int_1^{+\infty} \frac{dx}{x^p}$ 收敛 $\iff p > 1$。

**例54**（Gauss 积分）：$\int_0^{+\infty} e^{-x^2} dx = \frac{\sqrt{\pi}}{2}$。
证明：$I = \int_0^{+\infty} e^{-x^2}dx$，$I^2 = \iint_{\mathbb{R}^2} e^{-(x^2+y^2)}dxdy$，极坐标 → $\int_0^{2\pi}\int_0^{+\infty} e^{-r^2}r dr d\theta = 2\pi \cdot \frac{1}{2} = \pi$。

### 2. 瑕积分 $\int_a^b f(x)dx$（$f$ 在 $a$ 处无界）

**奇点拆分**：若 $f$ 在 $(a,b)$ 内有多个奇点 $c_1, c_2, \ldots$，需拆分：
$$\int_a^b f = \int_a^{c_1} f + \int_{c_1}^{c_2} f + \cdots + \int_{c_n}^b f$$
每个子积分单独判断敛散性。

**$\frac{1}{(x-a)^q}$ 型**：$\int_a^{a+\delta} \frac{dx}{(x-a)^q}$ 收敛 $\iff q < 1$。

**例55**（奇点拆分）：$\int_0^1 \frac{dx}{\sqrt{x}(1-x)^2}$，$x=0$ 处 $q=\frac{1}{2}<1$ 收敛，$x=1$ 处 $q=2>1$ 发散 → 整体发散。

### 3. 绝对收敛与条件收敛

- **绝对收敛**：$\int_a^{+\infty} |f(x)|dx$ 收敛
- **条件收敛**：$\int f$ 收敛但 $\int |f|$ 发散

**Dirichlet 判别法**：若 $f$ 单调趋于 0，$g$ 的变上限积分有界，则 $\int fg$ 收敛。

**Abel 判别法**：若 $\int f$ 收敛，$g$ 单调有界，则 $\int fg$ 收敛。

### 4. 单调函数积分估计

设 $f$ 在 $[1,+\infty)$ 单调递减且 $f(x) \ge 0$，则：
$$\int_1^{n+1} f(x)dx \le \sum_{k=1}^{n} f(k) \le f(1) + \int_1^n f(x)dx$$

**例61**：$\sum_{k=1}^{n} \frac{1}{k} = \ln n + C + O(\frac{1}{n})$（调和级数渐近展开）。

## 典型例题

**例56**：$\int_0^{+\infty} \frac{\sin x}{x} dx$ 条件收敛（Dirichlet：$\frac{1}{x}$ 单调趋于 0，$\int_0^A \sin x$ 有界）。

**例57**：$\int_0^1 \frac{\ln x}{\sqrt{x}} dx$。奇点 $x=0$：$\ln x \to -\infty$ 但 $\int_0^{1/2} |\ln x| \cdot x^{-1/2} dx$ 收敛（$q=\frac{1}{2}<1$ 且 $\ln x$ 的无界增长慢于幂函数）。

**例58**（比较）：$\int_1^{+\infty} \frac{\ln x}{x^2} dx$ 收敛（$\ln x < x^\alpha$ 任意 $\alpha>0$ → $\frac{\ln x}{x^2} < \frac{1}{x^{2-\alpha}}$，取 $\alpha = \frac{1}{2}$）。

**例60**（瑕积分拆分）：$\int_0^2 \frac{dx}{(x-1)^2}$ 发散（$x=1$ 处 $q=2>1$）。

**例62**（单调函数估计）：$\sum_{k=1}^{n} \frac{1}{\sqrt{k}} < 2\sqrt{n}$（单调递减积分估计）。

## 常见错误清单

| 错误 | 正确做法 |
|------|----------|
| 多个奇点不拆分，直接判断整体敛散 | 每个奇点单独判断，全部收敛才整体收敛 |
| 混淆 $\frac{1}{x^p}$（$p > 1$ 收）和 $\frac{1}{x(\ln x)^p}$（$p > 1$ 收）的边界 | 前者 $p = 1$ 发散，后者 $p = 1$ 也发散；$p > 1$ 都收敛 |
| 用比较法时方向搞反（大收敛推小收敛是错的） | $0 \le f \le g$，$\int g$ 收敛 → $\int f$ 收敛（小跟大收敛） |
| 条件收敛误判为绝对收敛 | 先判 $\int \|f\|$，不收敛再用 Dirichlet/Abel 判条件收敛 |
| Gauss 积分直接计算 | 必须用二重积分 + 极坐标，不能直接对 $e^{-x^2}$ 求原函数 |
| 单调函数估计中积分上下限搞错 | $\int_1^{n+1} f \le \sum_{k=1}^{n} f(k) \le f(1) + \int_1^{n} f$（注意 $n$ 和 $n+1$） |

## 竞赛关联

- 反常积分敛散性判断是竞赛选择题/填空题高频考点
- 奇点拆分是常见陷阱（多个奇点需分别判断）
- $\int_0^{+\infty} e^{-x^2}dx$（Gauss 积分）的极坐标证明是经典
- 单调函数积分估计与级数敛散性（M8-01）交叉
- Dirichlet/Abel 判别法与级数判别法（M8-01）统一

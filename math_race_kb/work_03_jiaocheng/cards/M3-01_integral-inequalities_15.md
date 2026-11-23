---
id: M3-01
tags: [M3-01, M3-02]
source: 大学生数学竞赛教程
chapter: 第3章 §3.2
examples: [例39-51]
difficulty: 困难
---

# 积分不等式证明五途径

## 核心内容

积分不等式证明是竞赛压轴题高频考点，需要灵活运用积分基本性质、中值定理、已知不等式等工具。

## 方法要点

### 途径一：放大缩小 + 夹逼

**原则**：将积分拆成若干小段，在每段上用被积函数的最大/最小值放缩。

**例30**：$f \ge 0$ 在 $[0,1]$ 连续，$\int_0^1 f = 0$ → $f \equiv 0$（非负连续函数积分为零必恒零）。

**推广**：设 $f$ 在 $[a,b]$ 连续，$M = \max|f|$，则 $|\int_a^b f| \le M(b-a)$。

### 途径二：变限函数 + 微分学

构造辅助函数 $F(x) = \int_a^x f(t)dt$，通过 $F'(x) = f(x)$ 的符号/单调性判断 $F$ 的增减性，从而得到积分不等式。

**例46**：设 $f$ 在 $[0,1]$ 连续，$f(0)=0$，证明 $\left|\int_0^1 f\right| \le \int_0^1 |f|$。构造 $F(x) = \int_0^x f$，讨论 $F$ 的单调性。

### 途径三：积分中值定理

$$\int_a^b f(x)dx = f(\xi)(b-a), \quad \xi \in (a,b)$$

**加权积分中值定理**：若 $g$ 不变号，则 $\int_a^b f(x)g(x)dx = f(\xi)\int_a^b g(x)dx$。

**例31**：利用积分中值定理 + 介值定理去积分号。

**例32**：$f$ 三阶可导，$f(0)=f'(0)=0, f(1)=f'(1)=1$，证明存在 $\xi \in (0,1)$ 使 $|f''(\xi)| \ge 2$（构造辅助函数 $g(x) = f(x) - x$，对 $g$ 用 Rolle）。

### 途径四：已知不等式（柯西/均值/Jensen/Young）

**柯西不等式**（积分形式）：
$$\left(\int_a^b fg\right)^2 \le \int_a^b f^2 \cdot \int_a^b g^2$$

**例40**：$\left(\int_0^1 xf(x)dx\right)^2 \le \int_0^1 f(x)^2 dx \cdot \int_0^1 x^2 dx = \frac{1}{3}\int_0^1 f^2$。

**Jensen 不等式**（积分形式）：若 $\varphi$ 凸，则 $\frac{1}{b-a}\int_a^b \varphi(f(x))dx \ge \varphi\left(\frac{1}{b-a}\int_a^b f(x)dx\right)$。

**例50**：$\frac{1}{b-a}\int_a^b \sin f(x)dx \le \sin\left(\frac{1}{b-a}\int_a^b f(x)dx\right)$（$\sin$ 在 $[0,\pi]$ 上凹 → 反向 Jensen）。

**Young 不等式**：$ab \le \frac{a^p}{p} + \frac{b^q}{q}$，$\frac{1}{p}+\frac{1}{q}=1$。

**例51**：$\int_0^1 \int_0^{f(x)} y dy dx = \frac{1}{2}\int_0^1 f^2(x)dx$（二重积分换序，$f$ 的反函数积分）。

### 途径五：二重积分 + 换序

将 $\int_a^b \int_a^b f(x)g(y) dxdy$ 视为二重积分，通过区域对称性或换序化简。

**例43**：$\int_0^1 \int_0^x f(x)f(y)dydx = \frac{1}{2}\int_0^1 \int_0^1 f(x)f(y)dxdy - \frac{1}{2}\int_0^1 \int_0^1 f(x)f(y)dydx$。

**例48**：设 $f$ 在 $[0,1]$ 连续，$0 \le f(x) \le 1$，证明 $\int_0^1 f(x)^2 dx - \left(\int_0^1 f(x)dx\right)^2 \le \frac{1}{4}$（二重积分换序 + 区域面积估计）。

### 特殊技巧：参数作自变量引入辅助函数

设 $I(a) = \int_0^1 \ln(a^2\cos^2 x + b^2\sin^2 x)dx$，对 $a$ 求导得 $I'(a)$，积分回 $a$ 得 $I(a)$。

## 典型例题

**例44**（Jensen）：$\int_0^{\pi} \ln(\sin x) dx = -\pi\ln 2$（利用 Jensen：$\ln$ 凹 → $\frac{1}{\pi}\int_0^{\pi}\ln\sin x dx \le \ln\frac{1}{\pi}\int_0^{\pi}\sin x dx = \ln\frac{2}{\pi}$，等号成立条件需另证，此处用 Wallis 公式）。

**例45**（比较函数大小）：$f(x) = \int_0^1 x^t dt = \frac{x-1}{\ln x}$（$x > 0, x \ne 1$）。
利用均值不等式：$\frac{x-1}{\ln x}$ 介于几何平均和算术平均之间：$\sqrt{x} \le \frac{x-1}{\ln x} \le \frac{x+1}{2}$。

**例49**（Taylor 估计积分）：$f$ 二阶可导，$|f''(x)| \le M$，则 $\left|\int_0^1 f(x)dx - \frac{f(0)+f(1)}{2}\right| \le \frac{M}{12}$（Taylor 展开 + 积分估计）。

**例51**（Young 不等式证明）：$ab \le \frac{a^p}{p} + \frac{b^q}{q}$，$a,b \ge 0$。
积分证明：$\int_0^a x^{p-1}dx + \int_0^b y^{q-1}dy \ge ab$（几何面积，$y = x^{p-1}$ 曲线下的面积 ≥ 矩形 $ab$）。

## 公式速查表

```
放大缩小:
  |∫f| ≤ M·(b-a),  M = max|f|
  ∫_a^b f ≥ m·(b-a),  m = min f (f ≥ 0)

变限函数:
  F(x) = ∫_a^x f,  F' = f
  F 单调 ⟺ f 不变号

积分中值:
  ∫_a^b f = f(ξ)(b-a)  [f 连续]
  ∫_a^b f·g = f(ξ)∫g  [g 不变号]  [加权]

柯西 (积分):
  (∫fg)² ≤ ∫f² · ∫g²

Jensen:
  (1/(b-a))∫φ(f) ≥ φ((1/(b-a))∫f)  [φ 凸]

Young:
  ab ≤ aᵖ/p + b^q/q,  1/p + 1/q = 1

二重积分换序:
  ∫_0^1 ∫_0^x f(x)f(y)dydx
  = ½∫_0^1∫_0^1 f(x)f(y) [x≥y] dxdy
  = ½[∫∫f(x)f(y) - ∫∫f(x)f(y)(y>x)]
```

## 方法决策树

```
证明 ∫f ≤ C:
│
├─ f 是否有界?
│  └─ 是 → 放大缩小: ∫f ≤ M(b-a)
│
├─ 是否含 ∫∫ 二重积分?
│  └─ 是 → 换序 + 对称性
│
├─ 是否含加权 ∫fg?
│  └─ 是 → 加权中值 / 柯西
│
├─ φ 是否凸?
│  └─ 是 → Jensen 不等式
│
└─ 是否含参数?
   └─ 是 → Feynman: 对参数求导 → 算 → 积分回
```

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | Jensen 不等式方向错（凸 vs 凹） | φ 凸 → ∫φ ≥ φ(∫)；φ 凹 → 反向 |
| 2 | 柯西不等式条件不足 | 需 f, g ∈ L² |
| 3 | 二重积分换序忘改区域 | 换序后区域需重新描述 |
| 4 | 放大缩放过松 | 取 min/max 时注意 f 的符号 |
| 5 | Feynman 积分回时忘常数 | F(a) = ∫F'(a)da + C，需定 C |

## 竞赛关联

- 积分不等式是竞赛大题的高频压轴考点
- Jensen 不等式与凸函数（M2-03）交叉应用
- 柯西不等式（积分形式）与向量内积不等式（M7-01）统一
- 二重积分换序是多重积分计算（M3-04/M3-05）的核心技巧
- 积分中值定理去积分号与微分中值定理（M2-02）交叉

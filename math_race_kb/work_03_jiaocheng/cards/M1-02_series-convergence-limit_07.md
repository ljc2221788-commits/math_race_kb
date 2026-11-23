---
id: M1-02_series-convergence-limit_07
tags: [M1, M1-02, M8]
source: 蒲和平《大学生数学竞赛教程》(电子工业出版社, 2014)
chapter: 第1章 §1.2 极限 — 用级数敛散性求数列极限
examples: [例42, 例43, 例44, 例45, 例46]
difficulty: ★★★
quality: ★★★
---

# 用级数敛散性求数列极限（跨模块技巧）

## 核心内容

**核心思想**：数列极限 $\lim a_n$ 与级数 $\sum a_n$ 的收敛性紧密相关。

### 工具1：收敛级数的必要条件
若 $\sum a_n$ 收敛，则 $a_n \to 0$。

**推论**：若 $\sum |a_n|$ 收敛（绝对收敛），则 $a_n \to 0$。

**逆否命题（更常用）**：若 $a_n \not\to 0$，则 $\sum a_n$ 发散。

### 工具2：Cauchy 准则
数列 $\{a_n\}$ 收敛 $\iff$ 对任意 $\varepsilon > 0$，$\exists N$ 使 $n,m > N$ 时 $|a_n - a_m| < \varepsilon$。

**级数版**：$\sum a_n$ 收敛 $\iff$ 对任意 $\varepsilon > 0$，$\exists N$ 使 $p > 0, n > N$ 时 $\left|\sum_{k=n+1}^{n+p} a_k\right| < \varepsilon$。

**应用**：若 $\sum |a_{n+1} - a_n|$ 收敛，则 $\{a_n\}$ 收敛（因为 $|a_n - a_m| \le \sum_{k=m}^{n-1}|a_{k+1}-a_k|$）。

### 工具3：Dirichlet 判别法
若 $\{a_n\}$ 单调递减趋于 0，且 $\{b_n\}$ 的部分和有界，则 $\sum a_n b_n$ 收敛。

**推论**：$\sum \frac{\sin n}{n}$ 收敛（$a_n = \frac{1}{n}$ 单调递减 $\to 0$，$\sum_{k=1}^n \sin k$ 有界）。

### 工具4：Wallis 公式（例46）
$$\frac{\pi}{2} = \prod_{k=1}^{\infty}\frac{(2k)^2}{(2k-1)(2k+1)} = \frac{2\cdot 2}{1\cdot 3}\cdot\frac{4\cdot 4}{3\cdot 5}\cdot\frac{6\cdot 6}{5\cdot 7}\cdots$$

**证明思路**：
1. 设 $I_n = \int_0^{\pi/2} \sin^n x\,dx$
2. 递推：$I_n = \frac{n-1}{n}I_{n-2}$
3. Wallis 不等式：$\frac{I_{2n}}{I_{2n-1}} \to 1$（夹逼）
4. 结合 $\int_0^{\pi/2}\sin^2 x\,dx = \frac{\pi}{4}$ 得 Wallis 公式

**严格表述**：
$$\frac{I_{2n}}{\pi/2} \le 1 \le \frac{I_{2n+1}}{\pi/2}\cdot\frac{2}{1}$$

取极限得 $\prod_{k=1}^n \frac{(2k)^2}{(2k-1)(2k+1)} \to \frac{\pi}{2}$

### 工具5：级数敛散性求 $\frac{a_n}{n^p}$ 型极限
若 $\sum a_n$ 收敛且 $a_n > 0$，则 $a_n \to 0$。

更精细：若 $\sum a_n$ 收敛且 $a_n$ 递减，则 $n a_n \to 0$（Abel 求和法推论）。

**证明**：$n a_n = \frac{S_n - S_{n-1}}{1/n - 1/(n-1)} \cdot \frac{1/n - 1/(n-1)}{a_n - a_{n-1}}$... 用 Stolz 或直接估计。

## 公式速查表

```
级数 → 数列极限 常用结论:

① Σa_n 收敛, a_n > 0  ⟹  a_n → 0
② Σ|a_n| 收敛        ⟹  a_n → 0 (绝对收敛)
③ a_n ↓ 0, Σa_n 发散  ⟹  n·a_n → 0 (Abel 推论)
④ Σ|a_{n+1}-a_n| 收敛 ⟹  {a_n} 收敛 (Cauchy)
⑤ Wallis: Π (2k)²/((2k-1)(2k+1)) → π/2

级数敛散性工具:
  比较法: 0 ≤ a_n ≤ b_n, Σb_n 收敛 ⟹ Σa_n 收敛
  比值法: lim a_{n+1}/a_n = ρ < 1 ⟹ Σa_n 收敛
  根值法: lim ⁿ√|a_n| = ρ < 1 ⟹ Σa_n 收敛
  Dirichlet: a_n ↓ 0, Σb_n 部分和有界 ⟹ Σa_nb_n 收敛
  Abel: a_n ↓, Σb_n 收敛 ⟹ Σa_nb_n 收敛
```

## 方法决策树

```
面对递推数列 a_{n+1} = f(a_n):
│
├─ 是否可构造差值级数 Σ|a_{n+1}-a_n|?
│  ├─ 是 + 可证收敛 → Cauchy 准则: {a_n} 收敛
│  └─ 否 → 用单调有界或不动点 (卡片 04)
│
├─ 是否为 a_{n+1} = a_n²/(1+a_n²) 型?
│  └─ 构造 Σ|a_n|³ 或 Σa_n^(2^k) → 收敛 ⟹ a_n → 0
│
├─ 是否为 a_n/n^p 型?
│  └─ 用 Abel 推论: 若 Σa_n 收敛且 a_n ↓, 则 n·a_n → 0
│
└─ 是否为 Wallis 型乘积?
   └─ 用 Wallis 公式: Π(2k)²/((2k-1)(2k+1)) → π/2
```

## 典型例题

### 例1（例44）：$a_0=1$，$a_{n+1} = \frac{a_n}{2+n}$

**解**：
1. **直接观察**：$a_{n+1} = \frac{a_n}{n+2}$，故 $a_n = \frac{1}{2\cdot 3\cdot 4\cdots(n+1)} = \frac{1}{(n+1)!}$
2. $\lim_{n\to\infty} a_n = \lim \frac{1}{(n+1)!} = 0$

**级数验证**：$\sum a_n = \sum \frac{1}{(n+1)!}$ 收敛（比 $\sum \frac{1}{n!}$ 少一项），故 $a_n \to 0$ ✓

### 例2（例45）：$a_{n+1} = \frac{a_n^2}{1+a_n^2}$（$a_1 > 0$）

**解**：
1. **单调性**：$a_{n+1} = \frac{a_n^2}{1+a_n^2} < a_n$（$a_n > 0$ 时），故递减
2. **有界性**：$a_{n+1} > 0$，故 $a_n \ge 0$
3. **收敛**：单调有界 → $a_n \to L \ge 0$
4. **不动点**：$L = \frac{L^2}{1+L^2} \Rightarrow L(1+L^2) = L^2 \Rightarrow L = 0$（$L>0$ 时矛盾）

**级数加强**：$|a_{n+1} - a_n| = a_n - \frac{a_n^2}{1+a_n^2} = \frac{a_n^3}{1+a_n^2} \le a_n^3$

若 $a_1 \le 1$：$a_{n+1} \le a_n^2$，归纳 $a_n \le a_1^{2^{n-1}}$（几何衰减），$\sum a_n^{2^{n-1}}$ 收敛。

若 $a_1 > 1$：$a_2 = \frac{a_1^2}{1+a_1^2} < 1$，从 $a_2$ 起满足 $a_{n+1} \le a_n^2$。

**结论**：$a_n \to 0$ 对任意 $a_1 > 0$。

### 例3：$\sum \frac{\sin k}{k}$ 的收敛性（Dirichlet）

**解**：$a_k = \frac{1}{k}$ 单调递减 $\to 0$，$\sum_{k=1}^n \sin k$ 有界（$|\sum \sin k| \le \frac{2}{|\sin(1/2)|}$），故 $\sum \frac{\sin k}{k}$ 收敛。

**推论**：$\frac{\sin n}{n} \to 0$（由收敛级数必要条件）。

### 例4：Wallis 公式应用
$$\lim_{n\to\infty}\frac{2\cdot 2\cdot 4\cdot 4\cdots(2n)\cdot(2n)}{1\cdot 3\cdot 3\cdot 5\cdots(2n-1)\cdot(2n+1)} = \frac{\pi}{2}$$

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 用 $\sum a_n$ 发散证明 $a_n \not\to 0$ | 逆命题不成立：$\sum a_n$ 发散 ≠ $a_n \not\to 0$ |
| 2 | 条件收敛级数用比值法 | 比值法对交错级数不适用，需 Dirichlet |
| 3 | 忘记 $a_n > 0$ 条件 | Abel 推论 $n a_n \to 0$ 需 $a_n$ 递减 |
| 4 | Wallis 公式证明中 $I_n$ 递推错误 | $I_n = \frac{n-1}{n}I_{n-2}$（非 $I_{n-1}$） |
| 5 | 在 $a_n \to 0$ 证明中循环论证 | 需独立于级数收敛性的论证 |

## 竞赛关联

- 与 M8-01（级数敛散性）直接交叉：需要熟练掌握比较判别法、比值判别法
- 与 M8-02（幂级数）交叉：用和函数法求级数值
- 与 M1-02（Stolz）交叉：对 $\frac{a_n}{b_n}$ 型用 Stolz
- 全国赛 2012 预赛：$\sum \frac{\sin n}{n}$ 型（Dirichlet）
- 高频题型：**构造差值级数 + Cauchy 准则**（递推数列收敛性）

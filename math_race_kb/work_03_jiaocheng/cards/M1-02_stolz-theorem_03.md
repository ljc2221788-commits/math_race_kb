---
id: M1-02_stolz-theorem_03
tags: [M1, M1-02, M8]
source: 蒲和平《大学生数学竞赛教程》(电子工业出版社, 2014)
chapter: 第1章 §1.2 极限 — Stolz 定理（数列的洛必达法则）
examples: [例40]
difficulty: ★★★
quality: ★★★
---

# Stolz 定理（数列的洛必达法则）

## 核心内容

**Stolz 定理（$\frac{\infty}{\infty}$ 型）**：

设 $\{b_n\}$ 严格单调增加且 $b_n \to +\infty$。若

$$\lim_{n\to\infty} \frac{a_n - a_{n-1}}{b_n - b_{n-1}} = L \quad (L \text{ 存在，可为 } \pm\infty)$$

则

$$\lim_{n\to\infty} \frac{a_n}{b_n} = L$$

**0/0 型变体（Cesàro-Stolz）**：

设 $b_n \to 0$ 且 $b_n > 0$ 单调递减。若 $\lim \frac{a_n - a_{n-1}}{b_n - b_{n-1}} = L$，则 $\lim \frac{a_n}{b_n} = L$。

**Arzelà 变体**：设 $b_n \to +\infty$ 单调增加，$a_n \ge 0$。若 $\limsup \frac{a_{n+1}-a_n}{b_{n+1}-b_n} \le L$，则 $\limsup \frac{a_n}{b_n} \le L$。

## 公式速查表

```
Stolz (∞/∞):
  b_n ↑, b_n → ∞
  lim (a_n - a_{n-1})/(b_n - b_{n-1}) = L  ⟹  lim a_n/b_n = L

常见分母:
  b_n = n:       lim (a_n - a_{n-1})/(n - (n-1)) = lim (a_n - a_{n-1})
  b_n = n²:      lim (a_n - a_{n-1})/(2n-1)
  b_n = n^p:     lim (a_n - a_{n-1})/(n^p - (n-1)^p) ≈ lim (a_n - a_{n-1})/(p·n^{p-1})

经典结果:
  Σ k^p / n^{p+1} → 1/(p+1)        [用 Stolz + 等价]
  Σ 1/k / n → (1/n)·ln n → 0       [调和级数渐近]
  n!/n^n → 0 (取对数后 Stolz)
```

## 方法决策树

```
面对 lim a_n / b_n:
│
├─ b_n 是否单调增加且 → +∞?
│  ├─ 是 → Stolz ∞/∞ 型:
│  │   计算 lim (a_n - a_{n-1})/(b_n - b_{n-1})
│  │   ├─ 差分为有限值 L → 极限 = L
│  │   └─ 差分又是不定式 → 再用等价无穷小
│  └─ 否 → Stolz 不适用
│
├─ 是否 0/0 型 (b_n → 0)?
│  └─ Cesàro-Stolz 变体
│
└─ 是否含 n! 或 n^n?
   └─ 先取对数: ln a_n/b_n → 再用 Stolz
```

## 方法要点

- Stolz 定理是**数列版的洛必达法则**，对 $\frac{\infty}{\infty}$ 型数列极限非常有效
- **核心操作**：将 $a_n$ 表示为差分累加 $a_n = a_1 + \sum_{k=2}^{n}(a_k - a_{k-1})$，然后控制差分的累积
- 常见应用：$\lim \frac{1^p + 2^p + \cdots + n^p}{n^{p+1}} = \frac{1}{p+1}$
  - Stolz：分子差分 $= (n+1)^p$，分母差分 $= (n+1)^{p+1}-n^{p+1} \sim (p+1)n^p$
  - $\frac{(n+1)^p}{(p+1)n^p} \to \frac{1}{p+1}$ ✓

## 典型例题

### 例1（例40）：阶乘与幂的和
$$\lim_{n\to\infty}\frac{1}{n}\left(\frac{n}{1}\cdot\frac{n}{2}\cdots\frac{n}{n}\right)^{1/n} = \lim_{n\to\infty}\left(\frac{n!}{n^n}\right)^{1/n}\cdot n = ?$$

**解**：取对数：$\ln L = \lim_{n\to\infty}\frac{1}{n}\ln n + \frac{1}{n}\ln\frac{n!}{n^n} = 1 + \lim\frac{\ln n! - n\ln n}{n}$

用 Stolz 处理 $\frac{\ln n!}{n}$：
- $a_n = \ln n!$，$b_n = n$
- $a_n - a_{n-1} = \ln n$，$b_n - b_{n-1} = 1$
- $\frac{\ln n}{1} \to \infty$，故 $\frac{\ln n!}{n} \to \infty$（发散，但速度为 $\ln n$）

更精细：$\frac{\ln n! - n\ln n}{n} = \frac{1}{n}\sum_{k=1}^n \ln\frac{k}{n} \to \int_0^1 \ln x\,dx = -1$

$$\ln L = 1 + (-1) = 0, \quad L = 1$$

### 例2：幂和极限
$$\lim_{n\to\infty}\frac{1^3+2^3+\cdots+n^3}{n^4}$$

**解**：Stolz，$a_n = \sum_{k=1}^n k^3$，$b_n = n^4$

- $a_n - a_{n-1} = n^3$
- $b_n - b_{n-1} = n^4 - (n-1)^4 = 4n^3 - 6n^2 + 4n - 1 \sim 4n^3$

$$\frac{n^3}{4n^3} = \frac{1}{4} \quad \Longrightarrow \quad \lim = \frac{1}{4}$$

（验证：$\sum k^3 = [\frac{n(n+1)}{2}]^2 \sim \frac{n^4}{4}$ ✓）

### 例3：指数和
$$\lim_{n\to\infty}\frac{2^n + 3^n + 5^n}{6^n}$$

**解**：这是 $\frac{\infty}{\infty}$ 型。注意各项增长率不同，主项是 $5^n$。

$$\frac{2^n+3^n+5^n}{6^n} = \left(\frac{2}{6}\right)^n + \left(\frac{3}{6}\right)^n + \left(\frac{5}{6}\right)^n \to 0+0+\left(\frac{5}{6}\right)^n \to 0$$

**不用 Stolz 也能做**（直接各项除）。Stolz 更适合**求和型**：

$$\lim_{n\to\infty}\frac{\sum_{k=1}^n k^2 \cdot 2^k}{3^{n+1}}$$

$- a_n - a_{n-1} = n^2 \cdot 2^n$，$b_n - b_{n-1} = 3^{n+1} - 3^n = 2\cdot 3^n$
$\frac{n^2 \cdot 2^n}{2\cdot 3^n} = \frac{n^2}{2}\left(\frac{2}{3}\right)^n \to 0$

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | $b_n$ 不单调或不发散时使用 | 必须验证 $b_n \uparrow$ 且 $b_n \to \infty$ |
| 2 | 对 $0\cdot\infty$ 型直接用 Stolz | 先化为 $\frac{\infty}{\infty}$（取倒数或取对数） |
| 3 | 差分后仍为不定式就停住 | 继续用等价无穷小或再取对数 |
| 4 | 忽略 $a_1$ 的常数项 | 常数项不影响极限（被 $b_n\to\infty$ 稀释） |

## 竞赛关联

- 与 M8（级数）交叉：判断级数敛散性时可结合 Stolz（如 Cauchy 凝聚判据）
- 与 M1-02（等价无穷小）交叉：有时先等价替换再用 Stolz
- 全国赛 2011 决赛：$\sum k^p/n^{p+1}$ 型（Stolz + 定积分）
- Stolz 是**递推数列极限**（卡片 04）的替代方法

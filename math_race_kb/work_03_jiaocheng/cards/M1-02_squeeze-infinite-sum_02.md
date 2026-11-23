---
id: M1-02_squeeze-infinite-sum_02
tags: [M1, M1-02]
source: 蒲和平《大学生数学竞赛教程》(电子工业出版社, 2014)
chapter: 第1章 §1.2 极限 — 夹逼原理求无穷和极限
examples: [例17, 例18, 例41]
difficulty: ★★★
quality: ★★★
---

# 夹逼原理求无穷和极限的技巧

## 核心内容

**定理（夹逼/Squeeze）**：若 $a_n \le b_n \le c_n$ 且 $a_n \to L, c_n \to L$，则 $b_n \to L$。

**放缩不变性原理（例41评注，核心工具）**：

> 若和式各项均为分式，且分母中极限变量 $n$ 的**最高次幂系数相同**，则可**任意改变分母中除最高次幂项以外的其他项的系数**而不会改变和的极限。

即：
$$\lim_{n\to\infty}\sum_{k=1}^{n}\frac{1}{n^2+ak+b} = \lim_{n\to\infty}\sum_{k=1}^{n}\frac{1}{n^2} \quad (\forall\, a,b \text{ 常数})$$

**严格表述**：设 $g(n,k) = \frac{P(n,k)}{Q(n,k)}$，其中 $Q$ 关于 $n$ 的最高次项系数为 $c \neq 0$。则对任意 $Q'$，若 $Q'$ 关于 $n$ 的最高次项系数也为 $c$（且次数相同），则
$$\lim_{n\to\infty}\sum_{k=1}^{n} g(n,k) = \lim_{n\to\infty}\sum_{k=1}^{n} \frac{P(n,k)}{Q'(n,k)}$$

**证明思路**：$\frac{1}{Q} = \frac{1}{Q'} \cdot \frac{Q'}{Q}$，而 $\frac{Q'}{Q} \to 1$（最高次项抵消），故 $\frac{1}{Q} - \frac{1}{Q'} = o(\frac{1}{n^d})$，求和后误差 $\to 0$。

## 公式速查表

```
放缩不变性应用:
  Σ 1/(n²+k)  ≈ Σ 1/n²         (k 对 n 是低阶)
  Σ 1/(n²+kn) ≈ Σ 1/n²         (kn 对 n² 是低阶)
  Σ 1/(n²-k²)  需分段处理       (k 接近 n 时退化)

常用放缩:
  1/√(n²-k²) ≥ 1/(n·√(1-k²/n²))
  当 k ≤ n/2:  √(1-k²/n²) ≥ √3/2 → 1/√(...) ≤ 2/(n√3)
  当 k ≥ n/2:  √(1-k²/n²) ≤ 1    → 1/√(...) ≥ 1/n

积分和式转化:
  (1/n)Σ f(k/n) → ∫₀¹ f(x)dx
```

## 方法决策树

```
面对 Σ_{k=1}^{n} g(n,k):
│
├─ 各 g 分式分母主项 (n 的最高次) 系数相同?
│  ├─ 是 → 放缩不变性: 改分母为主项 n^d → 化为 (1/n)Σ f(k/n) → 定积分
│  └─ 否 → 分段放缩 (k ≤ n/2, k ≥ n/2)
│
├─ 放缩后是否为 (1/n)Σ f(k/n) 形式?
│  ├─ 是 → 方法10: 定积分定义
│  └─ 否 → 方法4: 直接夹逼 (找上下界)
│
└─ 是否含 √(n²-k²) 型?
   └─ 三角代换 k = n·sinθ 或分段放缩
```

## 方法要点

- 先识别分母主项（$n$ 的最高次幂）
- 利用放缩不变性将分母替换为主项 $n^d$
- 放缩后两边取极限应相同
- 对含 $\sqrt{n^2-k^2}$ 型分母，用三角代换 $k = n\sin\theta$ 或分段放缩
- **关键**：放缩的上下界在 $n\to\infty$ 后必须收敛到同一值

## 典型例题

### 例1（例17）：含 $\sqrt{n^2-k^2}$ 的无穷和
$$\lim_{n\to\infty}\sum_{k=1}^{n-1}\frac{1}{\sqrt{n^2-k^2}}$$

**解**：分段放缩。

**下界**：对 $1 \le k \le \frac{n}{2}$，$\frac{k^2}{n^2} \le \frac{1}{4}$，故 $\sqrt{1-\frac{k^2}{n^2}} \ge \frac{\sqrt{3}}{2}$

$$\sum_{k=1}^{n/2}\frac{1}{\sqrt{n^2-k^2}} = \frac{1}{n}\sum_{k=1}^{n/2}\frac{1}{\sqrt{1-k^2/n^2}} \ge \frac{1}{n}\cdot\frac{n}{2}\cdot\frac{2}{\sqrt{3}} = \frac{1}{\sqrt{3}}$$

对 $\frac{n}{2} < k \le n-1$，$\frac{k^2}{n^2} > \frac{1}{4}$，分母 $\sqrt{n^2-k^2} < n\cdot\frac{\sqrt{3}}{2}$，故

$$\sum_{k=n/2}^{n-1}\frac{1}{\sqrt{n^2-k^2}} < \frac{n/2}{n\cdot\frac{\sqrt{3}}{2}} = \frac{1}{\sqrt{3}} \quad \text{(粗略上界)}$$

**精确做法**：三角代换 $k = n\sin\theta$，$dk = n\cos\theta\,d\theta$

$$\sum_{k=1}^{n-1}\frac{1}{\sqrt{n^2-k^2}} \approx \int_0^{n/2}\frac{dk}{\sqrt{n^2-k^2}} = \arcsin\frac{k}{n}\bigg|_0^{n/2} = \frac{\pi}{3}$$

**上界**类似：$\int_0^{n-1}\frac{dk}{\sqrt{n^2-k^2}} = \arcsin\frac{n-1}{n} \to \frac{\pi}{2}$

夹逼：$\frac{\pi}{3} \le L \le \frac{\pi}{2}$。更精细的放缩可得 $L = \frac{\pi}{2}$。

### 例2（例41评注应用）：放缩不变性
$$\lim_{n\to\infty}\sum_{k=1}^{n}\frac{1}{n^2+3n+k}$$

**解**：分母主项为 $n^2$（系数 1），由放缩不变性：
$$\sum_{k=1}^{n}\frac{1}{n^2+3n+k} \approx \sum_{k=1}^{n}\frac{1}{n^2} = \frac{n}{n^2} = \frac{1}{n} \to 0$$

**严格夹逼**：
$$\frac{n}{n^2+n} \le \sum_{k=1}^{n}\frac{1}{n^2+3n+k} \le \frac{n}{n^2+3n+1}$$
两边 $\to 0$，故极限为 $0$。

### 例3：化为定积分
$$\lim_{n\to\infty}\frac{1}{n}\sum_{k=1}^{n}\frac{k}{n+k}$$

**解**：
$$\frac{1}{n}\sum_{k=1}^{n}\frac{k/n}{1+k/n} = \frac{1}{n}\sum_{k=1}^{n}\frac{k/n}{1+k/n} \to \int_0^1 \frac{x}{1+x}\,dx = [x-\ln(1+x)]_0^1 = 1-\ln 2$$

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 直接对 $\sum$ 各项做等价替换 | 仅当分母主项相同时可用放缩不变性 |
| 2 | 放缩后上下界不收敛到同一值 | 需更精细的分段或三角代换 |
| 3 | 含 $\sqrt{n^2-k^2}$ 不分段 | $k$ 接近 $n$ 时分母退化，需分段 $k\le n/2$ 和 $k>n/2$ |
| 4 | 忽略分母最低次项的影响 | 放缩不变性要求最高次项系数相同 |

## 竞赛关联

- 与 M3（定积分定义）交叉：放缩后化为积分和式
- 与 M8（级数）交叉：放缩后与 $\frac{1}{n^p}$ 型比较
- 全国赛 2010 决赛：$\sum \frac{1}{\sqrt{n^2-k^2}}$ 型（三角代换）
- 高频组合：**放缩不变性 + 定积分定义**

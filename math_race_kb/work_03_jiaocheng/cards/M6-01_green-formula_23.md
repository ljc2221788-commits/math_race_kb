---
id: M6-01
tags: [M6-01, M6-02, M3-05]
source: 大学生数学竞赛教程
chapter: 第6章 第二型曲线积分
examples: [例1-18]
difficulty: 困难
quality: ★★
---

# 第二型曲线积分与 Green 公式

## 核心内容

第二型（对坐标）曲线积分与路径方向有关。核心工具是 Green 公式将闭曲线积分化为二重积分，以及路径无关条件的判定。

## 公式速查表

| 公式 | 表达式 | 适用条件 |
|------|--------|----------|
| 曲线积分参数化 | $\int_L Pdx+Qdy = \int_\alpha^\beta [Px'(t)+Qy'(t)]dt$ | 曲线有参数方程 |
| 路径无关条件 | $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ | 单连通区域 |
| Green 公式 | $\oint_L Pdx+Qdy = \iint_D (\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y})dxdy$ | $L$ 为 $D$ 正向边界 |
| 含奇点挖奇点 | $\oint_L = \oint_{\epsilon} = 2\pi$（绕奇点一圈） | 奇点在闭路内 |
| 齐次函数缩放 | $\int_{L_r} Pdx+Qdy = r^{k+1}\int_{L_1} Pdx+Qdy$ | $P,Q$ 为 $k$ 次齐次 |
| Stokes 公式 | $\oint_L \mathbf{F}\cdot d\mathbf{r} = \iint_S (\nabla\times\mathbf{F})\cdot\mathbf{n} dS$ | 空间曲线 |

**经典奇点积分**：$\oint \frac{-y dx + x dy}{x^2+y^2} = 2\pi$（绕原点逆时针）。

## 方法决策树

```
计算第二型曲线积分 ∫_L Pdx + Qdy
│
├─ L 是闭曲线？
│   ├─ 是 → 检查 ∂P/∂y = ∂Q/∂x？
│   │   ├─ 是（全域无奇点）→ Green 公式 → 二重积分
│   │   └─ 否 → 参数化直接计算
│   │
│   └─ 否（开曲线）
│       ├─ 路径无关？（∂P/∂y = ∂Q/∂x）
│       │   ├─ 是 → 找原函数 u，∫ = u(B) - u(A)
│       │   └─ 否 → 参数化计算
│       └─ 添加辅助线段形成闭路 → Green 公式 → 减去辅助线段积分
│
├─ 含奇点（∂P/∂y = ∂Q/∂x 在某点无定义）
│   ├─ 奇点在闭路内 → 挖奇点 → ∮_L = ∮_ε（小圆）= 2π·(奇点数)
│   ├─ 多个奇点 → 分情况：每个奇点在/不在闭路内
│   └─ 重组积分式使每式只含一个奇点 → 分别计算
│
└─ 空间曲线
    └─ Stokes 公式 → 曲面积分 → 选最简曲面
```

## 方法要点

### 1. 第二型曲线积分 $\int_L P dx + Q dy$

**参数化**：$x = x(t), y = y(t), t: \alpha \to \beta$。
$$\int_L Pdx + Qdy = \int_\alpha^\beta [P(x(t),y(t))x'(t) + Q(x(t),y(t))y'(t)] dt$$

**方向**：逆时针为正（Green 公式标准方向）。

### 2. 路径无关条件

**定理**：$\int_L Pdx + Qdy$ 与路径无关 $\iff \frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$（在单连通区域内）。

**等价条件**：存在 $u(x,y)$ 使 $du = Pdx + Qdy$（$P = u_x, Q = u_y$）。

**例8-9**（由路径无关确定函数）：
$\int_A^B Pdx + Qdy = 0$ 对任意闭路 $AB$ 成立 → $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$。
若已知 $P$，则 $Q = \int P_y dy + \varphi(x)$（由偏导关系确定）。

### 3. Green 公式

$$\oint_L Pdx + Qdy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dxdy$$

（$L$ 为 $D$ 的正向边界，逆时针）

**例2**（椭圆切线段 + Green）：$L$ 为椭圆 $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ 的第一象限弧，从 $A(a,0)$ 到 $B(0,b)$。
添加辅助线段 $BC$（$B \to O$）和 $CA$（$O \to A$）形成闭路。
$\oint = \int_L + \int_{BC} + \int_{CA}$。
$BC$：$x=0$，$dx=0$ → $\int_{BC} Q dy = \int_b^0 Q(0,y)dy$。
$CA$：$y=0$，$dy=0$ → $\int_{CA} P dx = \int_0^a P(x,0)dx$。

**例3**（只有边界信息 → Green 反向）：已知 $\oint_L Pdx+Qdy$，求 $\iint_D (\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}) dxdy$。

### 4. 含奇点的曲线积分

**例1**（挖奇点）：$P = \frac{-y}{x^2+y^2}, Q = \frac{x}{x^2+y^2}$（原点奇点）。
$\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 0$（$r \ne 0$ 处）→ 闭路积分为 0（不含奇点时）。
但含原点的闭路：$\oint \frac{-y dx + x dy}{x^2+y^2} = 2\pi$（绕原点一圈）。

**方法**：挖奇点 → 小圆 $\epsilon$ → 闭路积分为 0（Green）→ $\oint_L = \oint_{\epsilon} = 2\pi$。

**例4**（多奇点）：$P = \frac{-(y-y_1)}{(x-x_1)^2+(y-y_1)^2} + \frac{-(y-y_2)}{(x-x_2)^2+(y-y_2)^2}$。
分情况：奇点在闭路内/外 → 分别挖奇点 → 每个奇点贡献 $\pm 2\pi$。

**例7**（双奇点分情况讨论）：重组积分式使每式只含一个奇点 → 分别计算。

### 5. 含参曲线积分的连续性

**例6**：$\int_{L_\epsilon} Pdx + Qdy$（$L_\epsilon$ 为含参曲线），当 $\epsilon \to 0$ 时积分趋于什么？
利用 Green 公式 + 区域面积 → $\epsilon \to 0$ 时积分 $\to 0$（或 $\to$ 奇点贡献）。

### 6. 齐次函数与曲线积分

**例10**（齐次性）：$P,Q$ 为 $k$ 次齐次函数 → $\int_{L_r} Pdx + Qdy = r^{k+1}\int_{L_1} Pdx + Qdy$（$L_r$ 为 $L_1$ 的 $r$ 倍缩放）。

### 7. 方向导数与曲线积分

**例11**（方向导数）：$\int_\Gamma \frac{\partial f}{\partial n} ds$（$n$ 为法向）→ 与方向导数相关。

### 8. Stokes 公式（空间曲线）

$$\oint_L \mathbf{F} \cdot d\mathbf{r} = \iint_S (\nabla \times \mathbf{F}) \cdot \mathbf{n} dS$$

**例16**（球面柱面交线）：$L$ 为 $x^2+y^2=R^2, x^2+y^2+z^2=4R^2$ 的交线。
选 $S$ 为平面 $z = R$ 上的圆盘（$x^2+y^2 \le R^2$）→ 简化计算。

**例17**（对称性）：$\mathbf{F}$ 的旋度具有对称性 → 部分分量为 0。

**例18**（变力做功最值）：$\oint_L \mathbf{F} \cdot d\mathbf{r}$ 最值 → 用 Stokes + 面积最大化。

### 9. 物理应用

**例15**（彗星引力做功）：$\mathbf{F} = -\frac{GMm}{r^3}\mathbf{r}$（中心力场）。
$\oint \mathbf{F} \cdot d\mathbf{r} = 0$（保守力场 → 路径无关 → 闭路积分为 0）。

## 典型例题

**例5**（路径无关 + Jacobian）：$\int_L \frac{x dy - y dx}{x^2+y^2}$，$L: \frac{x^2}{a^2}+\frac{y^2}{b^2}=1$。
令 $x = a\cos\phi, y = b\sin\phi$：
$\int_0^{2\pi} \frac{a\cos\phi \cdot b\cos\phi d\phi + b\sin\phi \cdot a\sin\phi d\phi}{a^2} = \int_0^{2\pi} d\phi = 2\pi$。

**例12**（上半圆微分方程）：$L: y = \sqrt{1-x^2}$（上半圆），$\int_L Pdx + Qdy = 0$ → 确定 $P,Q$ 关系。

## 竞赛关联

- Green 公式是第二型曲线积分的核心工具
- 含奇点曲线积分（挖奇点法）是竞赛高频考点
- 路径无关条件与全微分方程（M7-01）交叉
- Stokes 公式与第二型曲面积分（M6-02）统一
- 物理应用（做功/引力）是综合题常见形式

## 常见错误清单

| 错误 | 正确做法 |
|------|----------|
| 闭路含奇点时直接用 Green 公式 | 需挖奇点（小圆 $\epsilon$），$\oint_L = \oint_\epsilon$（小圆积分为 $2\pi$） |
| 路径无关条件验证时未检查单连通性 | 单连通区域内 $\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$ 才保证路径无关 |
| 多奇点时未分情况讨论 | 需判断每个奇点在闭路内/外，分别贡献 $\pm 2\pi$ |
| 开曲线添加辅助线段后忘记减去辅助线段积分 | $\int_L = \oint - \int_{辅助}$（辅助线段方向与 $L$ 一致时取负） |
| 齐次函数缩放时指数错误 | $k$ 次齐次 → $r^{k+1}$（不是 $r^k$），因为 $dx, dy$ 各贡献 $r$ |
| Stokes 公式选曲面时选复杂曲面 | 应选最简曲面（平面圆盘/球面 patch），使 $(\nabla \times \mathbf{F}) \cdot \mathbf{n}$ 为常数 |

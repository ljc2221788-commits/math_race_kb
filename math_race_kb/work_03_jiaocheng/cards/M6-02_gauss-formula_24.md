---
id: M6-02
tags: [M6-02, M6-01, M3-05]
source: 大学生数学竞赛教程
chapter: 第6章 第二型曲面积分
examples: [例1-8]
difficulty: 困难
quality: ★★★
---

# 第二型曲面积分与 Gauss 公式

## 核心内容

第二型（对坐标）曲面积分与曲面侧（法向）有关。核心工具是 Gauss 公式将闭曲面积分化为三重积分。

## 公式速查表

| 公式 | 内容 |
|------|------|
| Gauss（散度）公式 | $\oiint_S P\,dydz + Q\,dzdx + R\,dxdy = \iiint_V \left(\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}\right) dV$ |
| 分面投影 | $\iint_S R\,dxdy = \pm\iint_{D_{xy}} R(x,y,z(x,y))\,dxdy$（$+$ 上侧，$-$ 下侧） |
| 合一投影 | 统一投影到某坐标面，注意法向分量符号 |
| 无源场 | $\nabla \cdot \mathbf{F} = 0$（$V$ 内）→ $\oiint_S \mathbf{F} \cdot \mathbf{n}\,dS = 0$（$S$ 闭曲面） |
| 挖奇点 | $\mathbf{F} = \frac{\mathbf{r}}{r^3}$：$\oiint_S \mathbf{F} \cdot \mathbf{n}\,dS = 4\pi$（$S$ 含原点） |
| 球面轮换对称 | $S$ 为球面：$\oiint_S x^2\,dxdy = \oiint_S y^2\,dxdy = \oiint_S z^2\,dxdy$ |
| 压力浮力 | $\mathbf{F}_{\text{浮}} = -\oiint_S p\,\mathbf{n}\,dS = -\iiint_V \nabla p\,dV = (0,0,-\rho g V)$ |
| 流量守恒 | $\nabla \cdot \mathbf{v} = 0$ → $\oiint_S \mathbf{v} \cdot \mathbf{n}\,dS = 0$（不可压缩流体） |

## 方法要点

### 1. 第二型曲面积分 $\iint_S P dydz + Q dzdx + R dxdy$

**分面投影法**：$S: z = z(x,y)$（$z$ 朝上为正侧）。
$$\iint_S R dxdy = \pm\iint_{D_{xy}} R(x,y,z(x,y)) dxdy$$
（$+$ 取上侧，$-$ 取下侧）

**合一投影法**：对 $S$ 统一投影到某坐标面，注意侧的取向。

**例1**（下半球面，三种方法）：$S: x^2+y^2+z^2 = R^2, z \le 0$（下侧）。
- **Gauss + 补面**：补上圆盘 $D: z=0, x^2+y^2 \le R^2$（上侧），闭曲面 → Gauss → 减去圆盘贡献
- **分面投影**：$z = -\sqrt{R^2-x^2-y^2}$，$dxdy$ 取 $-$（下侧）
- **合一投影**：投影到 $xy$ 面，注意法向 $z$ 分量符号

### 2. Gauss（散度）公式

$$\oiint_S P dydz + Q dzdx + R dxdy = \iiint_V \left(\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}\right) dV$$

（$S$ 为 $V$ 的外侧面）

**例4**（确定最小积分曲面）：$\oiint_S P dydz + Q dzdx + R dxdy$ 中 $S$ 为某曲面。
Gauss → 三重积分 → 选择区域 $V$ 使三重积分最小。

### 3. 含奇点的 Gauss 公式

**例3**（挖奇点）：$\mathbf{F} = \frac{\mathbf{r}}{r^3}$（原点奇点），$\nabla \cdot \mathbf{F} = 0$（$r \ne 0$）。
$\oiint_S \mathbf{F} \cdot \mathbf{n} dS$（$S$ 含原点）→ 挖小椭球面 $\epsilon$ → Gauss（无源区）→ $\oiint_S = \oiint_{\epsilon} = 4\pi$。

### 4. 对称性化简

**例5**（球面对称性）：$S$ 为球面，$\iint_S x^2 dxdy$（$S$ 上侧）。
球面关于 $x,y,z$ 轮换对称 → $\iint_S x^2 dxdy = \iint_S y^2 dxdy = \iint_S z^2 dxdy$。
→ $\iint_S (x^2+y^2+z^2) dxdy = 3\iint_S x^2 dxdy$。
但注意 $dxdy$ 是投影面积，需考虑侧的取向。

**例6**（分片计算）：曲面分多块，每块用不同投影面。

**例7**（圆柱体分片）：侧面 + 上下底面分别计算。

### 5. 无源场改曲面

**例2**（锥面旋度场）：$\nabla \times \mathbf{F} = 0$（无旋场）→ $\oint_L \mathbf{F} \cdot d\mathbf{r}$ 与路径无关。
或 $\nabla \cdot \mathbf{F} = 0$（无源场）→ $\oiint_S \mathbf{F} \cdot \mathbf{n} dS = 0$（$S$ 闭曲面）。
→ 改曲面（换为更简单的同边界曲面）。

### 6. 阿基米德浮力定理证明

**例8**：均匀流体中物体受到的浮力 $= \rho g V$（$V$ 为排开流体体积）。
证明：压力 $p = \rho g h$（$h$ 为深度），力 $\mathbf{F} = -\oiint_S p \mathbf{n} dS$。
Gauss：$-\oiint_S p \mathbf{n} dS = -\iiint_V \nabla p dV = -\iiint_V (0,0,\rho g) dV = (0,0,-\rho g V)$。
→ 浮力大小 $\rho g V$，方向向上。✓

### 7. 不可压缩流体速度场

**例8 续**：$\nabla \cdot \mathbf{v} = 0$（不可压缩）→ $\oiint_S \mathbf{v} \cdot \mathbf{n} dS = 0$（流量守恒）。

### 8. 计算要点清单

| 要点 | 说明 |
|------|------|
| 曲面侧 | 上/下/左/右/内/外侧 |
| 投影面选择 | 法向分量非零的坐标面 |
| 分面/合一 | 复杂曲面分块 |
| Gauss 适用 | 闭曲面 + 散度连续 |
| 奇点处理 | 挖奇点 + 小曲面 |
| 对称性 | 轮换/奇偶性化简 |

### 9. Gauss 公式应用决策树

```
第二型曲面积分 $\oiint_S P\,dydz + Q\,dzdx + R\,dxdy$
├─ S 是闭曲面？
│   ├─ 是 + ∇·F 在 V 内连续？
│   │   ├─ 是 → 直接用 Gauss 公式 → 三重积分
│   │   └─ 否（含奇点）→ 挖奇点 → 小曲面（球面/椭球面）→ Gauss + 小曲面计算
│   └─ 否（开曲面）
│       ├─ 能补面成闭曲面？ → 补面 + Gauss → 减去补面贡献
│       └─ 否 → 分面投影法 / 合一投影法
├─ 对称性化简？
│   ├─ 球面 + 轮换对称 → 利用 $\oiint x^2 = \oiint y^2 = \oiint z^2$
│   └─ 奇偶性 → 部分积分为零
└─ 物理应用？
    ├─ 浮力 → Gauss + 压力梯度
    └─ 流量守恒 → ∇·v = 0 → 闭曲面流量为零
```

## 典型例题

**例1**（下半球面 Gauss）：$\oiint_S z dxdy$（$S: x^2+y^2+z^2=R^2, z\le0$，下侧）。
Gauss + 补面（$z=0$ 圆盘）：$\iiint_V \frac{\partial z}{\partial z} dV = \iiint_V 1 dV = \frac{2\pi R^3}{3}$（下半球体积）。
补面：$\iint_{D} z dxdy = 0$（$z=0$）。
→ $\oiint_S z dxdy = \frac{2\pi R^3}{3} - 0 = \frac{2\pi R^3}{3}$（注意下侧取负 → $-\frac{2\pi R^3}{3}$）。

**例3**（含奇点）：$\oiint_S \frac{x dydz + y dzdx + z dxdy}{(x^2+y^2+z^2)^{3/2}}$，$S$ 为单位球面（外侧）。
$\mathbf{F} = \frac{\mathbf{r}}{r^3}$，$\nabla \cdot \mathbf{F} = 0$（$r \ne 0$）。
但 $S$ 含原点 → 不能直接用 Gauss。
$\oiint_S \frac{\mathbf{r} \cdot \mathbf{n}}{r^3} dS = \oiint_S \frac{1}{1} dS = 4\pi$（单位球面上 $\mathbf{n} = \mathbf{r}/r$）。

**例4**（最小积分曲面）：$\oiint_S R dxdy$ 中 $S$ 为 $z = f(x,y) \ge 0$ 曲面（上侧），$R = R(x,y)$。
$= \iint_{D} R(x,y) dxdy$（与曲面形状无关，只与投影域 $D$ 有关）。
→ 最小化 $\iint_D R dxdy$ → 选 $D$ 使积分最小。

**例5**（球面对称性）：$\iint_S x^2 dxdy$（$S$：球面 $x^2+y^2+z^2=R^2$，上侧 $z\ge0$）。
上侧：$z = \sqrt{R^2-x^2-y^2}$，$dxdy$ 为正。
由对称性：$\iint_{S_{up}} x^2 dxdy = \iint_{S_{up}} y^2 dxdy$。
$x^2 + y^2 = R^2 - z^2$ → $\iint_{S_{up}} (R^2-z^2) dxdy = 2\iint_{S_{up}} x^2 dxdy$。
→ $\iint_{S_{up}} x^2 dxdy = \frac{1}{2}\iint_{S_{up}} (R^2-z^2) dxdy$。
极坐标：$= \frac{1}{2}\int_0^{2\pi}\int_0^R (R^2-r^2)r dr d\phi = \frac{1}{2}\cdot 2\pi \cdot \frac{R^4}{4} = \frac{\pi R^4}{4}$。

## 常见错误清单

| # | 错误 | 正确做法 |
|---|------|---------|
| 1 | 分面投影时侧的取向搞反 | 上侧 $z = z(x,y)$：$\iint R\,dxdy$ 取 $+$；下侧取 $-$；内侧/外侧同理 |
| 2 | Gauss 公式用于开曲面 | Gauss 公式要求 $S$ 是闭曲面；开曲面需先补面成闭曲面，再减去补面贡献 |
| 3 | 含奇点时直接用 Gauss 公式 | $\nabla \cdot \mathbf{F}$ 在奇点处无定义 → 必须挖奇点（小球面/椭球面），分别计算 |
| 4 | 补面时忘记减去补面贡献 | $\oiint_S + \oiint_{S_{\text{补}}} = \iiint_V \nabla \cdot \mathbf{F}\,dV$ → $\oiint_S = \iiint - \oiint_{S_{\text{补}}}$ |
| 5 | 对称性化简时忽略 $dxdy$ 的投影含义 | $\iint_S x^2\,dxdy$ 中 $dxdy$ 是投影面积，需考虑侧的取向（上正下负） |
| 6 | 无源场改曲面时边界方向不一致 | 改曲面后边界曲线方向必须保持一致（右手定则），否则符号相反 |

## 竞赛关联

- Gauss 公式是第二型曲面积分的核心工具
- 含奇点处理（挖奇点）是竞赛高频考点
- 对称性化简（轮换/奇偶）大幅简化计算
- 与 Stokes 公式（M6-01）统一：$\oiint_S \nabla\times\mathbf{F}\cdot\mathbf{n} dS = \oint_{\partial S}\mathbf{F}\cdot d\mathbf{r}$
- 物理应用（浮力/流量）是综合题常见形式
- 与三重积分（M3-04）交叉：Gauss 公式 ↔ 三重积分

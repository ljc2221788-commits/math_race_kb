---
id: M3-05
tags: [M3-05, M6-01]
source: 大学生数学竞赛教程
chapter: 第5章 §5.3 第一型曲线/曲面积分
examples: [例1-9]
difficulty: 中等
quality: ★★
---

# 第一型曲线积分与曲面积分

## 核心内容

第一型（对弧长/面积）积分与路径方向无关，是"标量场沿曲线/曲面的积分"。核心是将曲线积分参数化为定积分，将曲面积分化为投影域二重积分。

## 公式速查表

| 积分类型 | 公式 | 说明 |
|----------|------|------|
| 曲线积分参数化 | $\int_\Gamma f ds = \int_a^b f(\varphi,\psi,\chi)\sqrt{\varphi'^2+\psi'^2+\chi'^2}dt$ | 空间曲线 |
| 平面曲线 | $\int_\Gamma f ds = \int_a^b f(x,y(x))\sqrt{1+y'^2}dx$ | $y = y(x)$ |
| 极坐标弧长 | $ds = \sqrt{r^2 + (dr/d\theta)^2} d\theta$ | 极坐标曲线 |
| 曲面积分投影 | $\iint_S f dS = \iint_{D_{xy}} f(x,y,z)\sqrt{1+z_x^2+z_y^2}dxdy$ | $z = z(x,y)$ |
| 球面面积微元 | $dS = R^2\sin\theta d\theta d\phi$ | 球坐标 |
| 柱面面积微元 | $dS = R d\phi dz$ | 柱坐标 |
| 隐曲面面积微元 | $dS = \frac{\|\nabla F\|}{\|F_z\|} dxdy$（$F_z \ne 0$） | $F(x,y,z) = 0$ |

**柱面面积**：$S = 2\pi R \cdot h$（$h$ 为高）。
**球面面积**：$S = 4\pi R^2$。

## 方法决策树

```
计算第一型曲线/曲面积分
│
├─ 曲线积分 ∫Γ f ds
│   ├─ 曲线有方程 x² + y² = R²（圆/球面）
│   │   └─ 利用曲线方程化简被积函数 → 常数 × 弧长
│   ├─ 曲线是柱面/球面
│   │   └─ 直接用柱面/球面面积公式
│   ├─ 曲线是参数方程
│   │   └─ 参数化 → 定积分
│   └─ 曲线有对称性
│       └─ 利用对称性化简（四倍第一象限等）
│
├─ 曲面积分 ∬_S f dS
│   ├─ 曲面是球面
│   │   └─ 球坐标 dS = R²sinθdθdφ
│   ├─ 曲面是柱面
│   │   └─ 柱坐标 dS = Rdφdz
│   ├─ 曲面可表示为 z = z(x,y)
│   │   └─ 投影法 dS = √(1+zx²+zy²) dxdy
│   ├─ 曲面有对称性
│   │   └─ 分块 + 对称性化简
│   └─ 曲面是隐函数 F(x,y,z) = 0
│       └─ 法向量法 dS = ‖∇F‖/|Fz| dxdy
│
└─ 物理/几何应用
    ├─ 旋转体表面积
    │   └─ 参数化 + 弧长公式
    ├─ 球壳引力
    │   └─ 对称性 + 投影 → 0
    └─ 不等式估计
        └─ ∬_S f dS ≤ max|f| · S
```

## 方法要点

### 1. 第一型曲线积分 $\int_\Gamma f ds$

**参数化**：$\Gamma: x = \varphi(t), y = \psi(t), z = \chi(t), t \in [a,b]$。
$$\int_\Gamma f ds = \int_a^b f(\varphi(t),\psi(t),\chi(t)) \sqrt{\varphi'^2 + \psi'^2 + \chi'^2} dt$$

**平面曲线**：$y = y(x), x \in [a,b]$：
$$\int_\Gamma f ds = \int_a^b f(x, y(x)) \sqrt{1 + y'^2} dx$$

**例1**（双纽线）：$r^2 = a^2\cos 2\theta$。
弧长微元：$ds = \sqrt{r^2 + (dr/d\theta)^2} d\theta$。
对称性：双纽线关于两轴对称 → 四倍第一象限积分。

### 2. 利用曲线方程化简被积函数

**例2**（关键技巧）：$\int_\Gamma (x^2+y^2) ds$，$\Gamma: x^2+y^2 = R^2$。
→ 被积函数 $= R^2$（常数）→ $\int_\Gamma R^2 ds = R^2 \cdot 2\pi R = 2\pi R^3$。

**⚠️ 重要区别**：曲线积分可以利用曲线方程化简被积函数，但**二重积分不能这样做**（区域内部点不一定满足边界方程）。

### 3. 柱面/球面面积公式

**例3**（柱面面积）：$S = \int_\Gamma p ds$（$p$ 为点到轴的距离）。
柱面 $x^2+y^2 = R^2$，$z \in [a,b]$：$S = 2\pi R(b-a)$。

**例4**（分块曲面 + 对称性）：曲面分几块计算，利用对称性化简。

**例5**（椭球面距离）：椭球 $\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$ 上点到原点距离的曲面积分。
与 Gauss 公式联系：$\iint_S \frac{x}{a}dS = \iiint \frac{\partial}{\partial x}\frac{x}{a} dV = \iiint \frac{1}{a} dV = \frac{1}{a} \cdot \frac{4\pi abc}{3}$。

### 4. 第一型曲面积分 $\iint_S f dS$

**投影法**：$S: z = z(x,y)$，投影域 $D_{xy}$。
$$dS = \sqrt{1+z_x^2+z_y^2} dxdy$$
$$\iint_S f dS = \iint_{D_{xy}} f(x,y,z(x,y)) \sqrt{1+z_x^2+z_y^2} dxdy$$

**例6**（隐函数曲面）：$F(x,y,z) = 0$ 确定曲面。
$$dS = \frac{|F_z|}{|F_z|} dxdy = \frac{1}{|n_z|} |n| dxdy$$
其中 $\mathbf{n} = (F_x, F_y, F_z)$ 为法向量。

**切平面垂直条件**：$F_z = 0$ 时曲面垂直于 $z$ 轴 → 需换投影面（$dS = \frac{1}{|n_x|} |n| dxdy$ 等）。

### 5. 球面坐标面积微元

$$dS = R^2\sin\theta d\theta d\phi$$
（$R$ 球面，$\theta \in [0,\pi], \phi \in [0,2\pi]$）

### 6. 柱面面积公式

$$dS = R d\phi dz$$
（半径 $R$ 柱面，$\phi$ 为方位角）

### 7. 几何/物理应用

**例7**（雪堆融化 ODE）：雪堆表面积与体积关系 → ODE 模型。

**例8**（球壳引力）：均匀球壳对壳内质点的引力为零（Newton 定理）。
证明：球壳面密度 $\sigma$，引力 $F = Gm\sigma \iint_S \frac{1}{r^2} \cos\alpha dS$，由对称性 + 投影 → $= 0$。

**例9**（不等式估计）：$\iint_S f dS \le \max|f| \cdot S$（$S$ 为曲面面积）。

## 典型例题

**例1**（双纽线弧长）：$r^2 = a^2\cos 2\theta$。
$L = 4\int_0^{\pi/4} \sqrt{r^2 + (dr/d\theta)^2} d\theta$。
$r = a\sqrt{\cos 2\theta}$，$dr/d\theta = -a\frac{\sin 2\theta}{\sqrt{\cos 2\theta}}$。
$r^2 + (dr/d\theta)^2 = a^2\cos 2\theta + a^2\frac{\sin^2 2\theta}{\cos 2\theta} = a^2\sec 2\theta$。
$L = 4a\int_0^{\pi/4} \sec\theta' d\theta'$（需更仔细计算）。

**例2**（圆上积分）：$\int_\Gamma (x^2+y^2) ds$，$\Gamma: x^2+y^2=4$。
$= \int_0^{2\pi} 4 \cdot 2 d\phi = 16\pi$。

**例3**（柱面面积）：$x^2+y^2 = 2x$（$(x-1)^2+y^2 = 1$），$0 \le z \le 1$。
$S = 2\pi \cdot 1 \cdot 1 = 2\pi$。

**例5**（椭球 + Gauss）：$\iint_S \frac{x}{a} dS$，$S: \frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$。
Gauss：$= \iiint_V \frac{\partial}{\partial x}\frac{x}{a} dV = \frac{1}{a}\iiint_V dV = \frac{1}{a}\cdot\frac{4\pi abc}{3} = \frac{4\pi bc}{3}$。

## 竞赛关联

- 第一型曲线积分参数化是计算题基础
- 利用曲线/曲面方程化简被积函数是核心技巧
- 与第二型积分（M6-01/M6-02）方向性对比
- 与 Gauss 公式（M6-02）交叉：曲面积分 ↔ 三重积分
- 球壳引力定理是经典物理应用题

## 常见错误清单

| 错误 | 正确做法 |
|------|----------|
| 二重积分中利用区域边界方程化简被积函数 | **只有曲线积分可以**（被积点在曲线上），二重积分区域内部点不满足边界方程 |
| 曲面垂直于投影面时仍用 $dS = \sqrt{1+z_x^2+z_y^2} dxdy$ | 需换投影面（$F_z = 0$ 时改用 $dS = \frac{\|\nabla F\|}{\|F_x\|} dydz$ 等） |
| 柱面面积公式中混淆 $R$ 和 $h$ | $S = 2\pi R \cdot h$（$R$ 是半径，$h$ 是高），不是 $R \cdot h$ |
| 球面坐标中 $\theta$ 和 $\phi$ 范围搞混 | $\theta \in [0,\pi]$（极角），$\phi \in [0,2\pi]$（方位角），$dS = R^2\sin\theta d\theta d\phi$ |
| 隐函数曲面法向量 $\nabla F$ 计算错误 | $\nabla F = (F_x, F_y, F_z)$，$dS = \frac{\|\nabla F\|}{\|F_z\|} dxdy$（$F_z \ne 0$） |
| 曲线积分利用对称性时未验证对称性成立 | 需确认曲线关于某轴/原点对称，且被积函数对应奇偶性 |

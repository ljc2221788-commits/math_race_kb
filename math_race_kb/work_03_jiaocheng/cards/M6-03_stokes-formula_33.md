---
id: M6-03_stokes-formula_33
tags: [M6-03, Stokes公式, 旋度, 环流量, 向量分析]
source: "蒲和平《大学生数学竞赛教程》第6章 §6.2"
chapter: "第6章 曲线积分与曲面积分"
examples: [例16, 例17, 例18, 综合题6-5]
difficulty: ★★★☆☆
---

# M6-03 Stokes 公式（旋度场环流）

## 核心内容

### 一、Stokes 公式

**公式**：
$$\oint_L \vec{F} \cdot d\vec{r} = \iint_S (\nabla \times \vec{F}) \cdot d\vec{S}$$

其中：
- $L$ 是边界曲线 $\partial S$
- $\vec{F} = P\,dx + Q\,dy + R\,dz$
- $\nabla \times \vec{F} = (R_y - Q_z, P_z - R_x, Q_x - P_y)$
- $d\vec{S} = \vec{n}\, dS$（法向量方向与 $L$ 右手定则一致）

**分量形式**：
$$\oint_L P\,dx + Q\,dy + R\,dz = \iint_S \left(\frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z}\right)dydz + \left(\frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}\right)dzdx + \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dxdy$$

### 二、Green 公式是 Stokes 的特例

**Green 公式**（$S$ 在 $xy$ 平面内，$R=0$）：
$$\oint_L P\,dx + Q\,dy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dxdy$$

**关系**：
- Green 公式：平面区域 → 线积分
- Stokes 公式：空间曲面 → 线积分
- Gauss 公式：空间区域 → 面积分

### 三、Stokes 公式应用要点

**适用条件**：
- $\vec{F}$ 在 $S$ 上连续可微
- $S$ 是光滑（或分段光滑）有界曲面
- $L = \partial S$ 是 $S$ 的边界

**计算策略**：
1. **简单曲面**（平面/坐标面）：直接投影计算
2. **复杂曲面**：换成简单曲面（同边界）
   - 例：球面边界 → 换成平面
3. **对称性利用**：被积函数奇偶性
4. **旋度场**（$\nabla \times \vec{F} = 0$）：路径无关

### 四、竞赛高频题型

**题型1：计算曲线积分（Stokes 法）**
- 方法：求旋度 → 换曲面 → 计算面积分
- 例：$\oint_L y^2\,dx + z^2\,dy + x^2\,dz$，$L$ 是单位球面与 $x+y+z=1$ 的交线
  - 旋度：$(2z, 2x, 2y)$
  - 换曲面：$S$ 是 $x+y+z=1$ 在第一卦限的部分（平面）
  - 投影到 $xy$ 平面计算

**题型2：证明曲线积分为零**
- 方法：证明 $\nabla \times \vec{F} = 0$ → 路径无关 → 闭路积分为零
- 或：利用对称性

**题型3：变力做功最值**
- 方法：Stokes + 极值问题
- 例：力 $\vec{F}$ 沿曲线 $L$ 做功，$L$ 是某曲面边界 → 换曲面 → 最值

**题型4：无源场（旋度场）改曲面**
- $\nabla \times \vec{F} = 0$ → 环流与曲面无关
- 选择最简曲面计算

### 五、旋度场与无源场

**旋度场**：$\nabla \times \vec{F} = \vec{G}$（$\vec{G}$ 是某向量场的旋度）
- 性质：$\nabla \cdot \vec{G} = 0$（无散）
- 应用：可改换曲面（同边界）

**无源场**：$\nabla \cdot \vec{F} = 0$
- 性质：通量与曲面无关（同边界）
- 应用：Gauss 公式改曲面

**竞赛应用**：
- 判断 $\vec{F}$ 是否可改曲面：
  - 线积分 → 看 $\nabla \times \vec{F}$ 是否无散
  - 面积分 → 看 $\nabla \cdot \vec{F}$ 是否为零

## 方法要点

| 问题类型 | 方法 | 关键步骤 |
|---------|------|---------|
| 曲线积分计算 | Stokes + 换曲面 | 求旋度 → 选简曲面 → 投影计算 |
| 闭路积分为零 | 旋度为零/对称性 | 验证 $\nabla \times \vec{F}=0$ |
| 变力做功最值 | Stokes + Lagrange | 换曲面 → 极值问题 |
| 无源场改曲面 | 判断无散/无源 | $\nabla \cdot \vec{G}=0$ 或 $\nabla \times \vec{F}=0$ |

## 典型例题

**例16**（球面柱面交线）：$L$ 是 $x^2+y^2+z^2=a^2$ 与 $x^2+y^2=ax$ 的交线
- 旋度计算
- 换曲面：柱面与球面交线 → 用平面截线
- 对称性简化

**例17**（对称性应用）：$\oint_L P\,dx+Q\,dy+R\,dz$，$L$ 关于坐标面对称
- 奇偶性判断：$P$ 关于 $x$ 奇 → $P\,dx$ 项积分为零
- 只计算非零项

**例18**（变力做功最值）：力 $\vec{F}$ 沿 $L$ 做功，$L$ 是椭圆
- Stokes → 面积分
- 椭圆面积最大 → 做功最大

**综合题6-5**（旋转曲面积分）：
- Stokes + 旋转曲面参数化
- Taylor 估计积分值

## 竞赛关联

- 全国赛 2010 预赛：Green 公式（常数条件定函数）
- 全国赛 2012 决赛：Green + ODE
- 模拟题 C-4 第6题：Stokes 公式应用
- 综合题 6：曲线积分含参讨论

## 关联卡片
- M6-01（Green 公式）：Stokes 是 Green 的推广
- M6-02（Gauss 公式）：三大公式对比
- M7-01（ODE）：旋度场 → ODE

# Benchmark 统计学基础

> Benchmark 结果不稳定？先搞懂统计学原理。

---

## 一、为什么单次测量毫无意义

### 1.1 测量误差来源

```
测量值 = 真实值 + 系统误差 + 随机误差

系统误差（固定偏移）：
  - CPU 频率调节（Intel SpeedStep / AMD PowerNow）
  - 操作系统调度延迟
  - Python 解释器启动开销

随机误差（每次不同）：
  - CPU 缓存命中/未命中
  - 内存分配碎片
  - 进程调度噪声
  - GC 触发时机
  - 硬件中断（网络/磁盘）
```

### 1.2 随机误差的概率分布

Python Benchmark 多次测量结果近似**正态分布**（中心极限定理）：

```
        *
       * *
      *   *
     *     *
    *       *
---*---------*---
  μ-2σ    μ+2σ
   95.4% 的测量值落在此区间
```

---

## 二、核心统计量

### 2.1 均值（Mean）

```python
import statistics

times = [1.23, 1.25, 1.24, 1.26, 1.22]
mean = statistics.mean(times)
# 1.24
```

**问题**：均值对异常值敏感，少数极端值会大幅拉偏结果。

### 2.2 中位数（Median）

```python
median = statistics.median(times)
# 1.24 ← 不受极端值影响
```

**Benchmark 推荐用中位数**，因为：
- 随机噪声分布近似正态，中位数 = 均值
- 硬件噪声产生极端值时，中位数更稳健

### 2.3 标准差（Standard Deviation）

```python
stdev = statistics.stdev(times)  # 样本标准差（n-1）
# 0.01414

cv = stdev / mean   # 变异系数
print(f"CV = {cv*100:.2f}%")
# CV = 1.14% ← 非常稳定
```

**CV（变异系数）判断标准**：
- CV < 1% → 极稳定
- CV < 5% → 稳定
- CV 5-10% → 一般
- CV > 10% → 不稳定，结果不可靠

### 2.4 最小值（Min / Best）

```python
best = min(times)
```

**为什么 pyperf 报 median 而不是 mean？**

```
median 抗噪声能力强：
  噪声分布通常右偏（极少情况特别慢）
  median < mean 时，说明存在右偏噪声

pyperf 输出示例：
  mean: 269 us   ← 受右偏噪声影响，偏大
  median: 268 us ← 更接近真实值
  mode: 267 us   ← 最可能出现的值
```

---

## 三、置信区间（Confidence Interval）

### 3.1 什么是置信区间

```
95% 置信区间 [a, b] 的含义：
  如果重复实验 100 次
  有 95 次的测量均值会落在 [a, b] 内

注意：不是说"真实值有95%概率落在区间内"
      而是说"这个构建区间的方法有95%概率包含真实值"
```

### 3.2 pyperf 的 CI 报告

```bash
$ python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" -r 20

mean: 269 us
median: 268 us
stddev: 2 us
min: 266 us
max: 275 us
CI: 268.7 us +/- 1.6 us    ← pyperf 自动计算的 95% CI
mode: 267 us
```

**解读**：`268.7 ± 1.6 us` 意味着真实均值以 95% 概率落在 `[267.1, 270.3] us`。

---

## 四、异常值（Outlier）处理

### 4.1 IQR 方法

异常值 = 距离中位数超过 1.5 × IQR（四分位距）的测量值

```
    |----|----|----|----|
   Q1   Q2   Q3   Q4
         IQR = Q3 - Q1
    lower_fence = Q1 - 1.5*IQR
    upper_fence = Q3 + 1.5*IQR
```

### 4.2 pyperf 自动过滤

```bash
# --trim-outliers 自动剔除异常值
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" --trim-outliers
```

---

## 五、统计显著性检验

### 5.1 pyperf compare

```bash
# 版本 A
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" --append vA.json

# 版本 B
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" --append vB.json

# 比对（自动 Welch's t-test）
python -m pyperf compare vA.json vB.json
```

输出：

```
vA.json: mean=269 us, median=268 us
vB.json: mean=245 us, median=244 us

B has a speedup of 1.10x (p=0.0003)
B is 9.4% faster (排除噪声影响后有 99.97% 把握）
```

**p 值含义**：如果两个版本实际上性能相同，我们有 0.03% 的概率观测到现在这么大的差异。p < 0.05 通常被认为差异"统计显著"。

### 5.2 手动 Welch's t-test

```python
from scipy import stats

times_a = [269, 270, 268, 271, 267]
times_b = [245, 246, 244, 247, 243]

t_stat, p_value = stats.ttest_ind(times_a, times_b, equal_var=False)
print(f"p-value = {p_value:.6f}")  # p < 0.05 → 显著
```

---

## Related

- [benchmark-core-principles.md](benchmark-core-principles.md) — Benchmark 设计原则
- [pyperf.md](../tools/pyperf.md) — pyperf 统计推断

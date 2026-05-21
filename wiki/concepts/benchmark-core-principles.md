# Benchmark 核心原则

> **Benchmark（基准测试）和 Profiling（性能分析）是两个不同的东西。Benchmark 测量速度，Profiling 定位瓶颈。混用会导致错误结论。**

---

## 一、Benchmark vs Profiling

| 维度 | Benchmark | Profiling |
|------|-----------|-----------|
| **目的** | 测量代码执行速度 | 找出性能瓶颈在哪里 |
| **典型问题** | "A 比 B 快多少？" | "为什么我的代码慢？" |
| **工具** | `timeit`, `pyperf`, `pytest-benchmark` | `cProfile`, `line_profiler`, `py-spy` |
| **官方定位** | 适合基准测试 | **不适合做基准测试**（官方明确警告） |

> ⚠️ **Python 官方文档明确指出**：`cProfile` 等 profiler 由于引入了额外的测量开销，**不适合用来做基准测试**。

---

## 二、Benchmark 六大原则

### 原则 1：控制变量（Control Variables）

```python
# ❌ 错误：每次数据不同
for i in range(10):
    arr = random_list()  # 每次数据都变化
    result = sorted(arr)  # 结果当然不同

# ✅ 正确：固定数据
arr = random_list(10000)  # 只生成一次
for i in range(10):
    result = sorted(arr)  # 同一份数据测10次
```

**必须固定的变量**：
- 输入数据（内容 + 规模 + 分布）
- Python 版本
- 操作系统 / 硬件
- 解释器参数（`-O` / `-S` 等）

### 原则 2：避免 IO 干扰

```python
# ❌ 错误：IO 比计算慢几个数量级
def benchmark_slow():
    result = sorted(arr)
    print(f"结果: {result}")  # IO！影响测量！

# ✅ 正确：纯计算
def benchmark_fast():
    result = sorted(arr)
    return result  # 不产生任何 IO
```

**禁止在 benchmark 中使用的**：
- `print()` / `logging`
- 文件读写
- 网络请求
- 任何 syscalls

### 原则 3：防止数据污染（Data Contamination）

会修改输入的算法（排序、就地操作）**必须用深拷贝**：

```python
import copy

# ❌ 错误：sorted 是纯函数，但为了安全也要拷贝
result = sorted(arr)   # 如果 arr 会被修改，这个测试就被污染了

# ✅ 正确：每次用深拷贝
result = sorted(copy.deepcopy(arr))

# 验证 arr 未被修改
original_id = id(arr)
sorted(copy.deepcopy(arr))
assert id(arr) == original_id  # 确认 arr 没变
```

### 原则 4：Warmup 预热

第一次运行通常更慢，原因：
- CPU 缓存冷启动
- Python 解释器 JIT 优化（3.11+ 的 specialization）
- 内存分配器尚未缓存
- CPU 频率尚未提升到最大（热启动）

```python
import timeit

# ❌ 错误：不预热
timeit.timeit("sorted(arr)", globals={"arr": list(range(10000))}, number=1000)

# ✅ 正确：预热后再测
exec("sorted(arr)", {"arr": list(range(10000))})
timeit.timeit("sorted(arr)", globals={"arr": list(range(10000))}, number=1000)
```

### 原则 5：多轮测试取统计（No Single Measurement）

```python
import timeit

# ❌ 错误：单次测量
single = timeit.timeit("sorted(arr)", globals={"arr": list(range(10000))}, number=1000)
print(f"单次: {single:.4f}s")  # 完全不可信

# ✅ 正确：多次测量取统计
times = timeit.repeat("sorted(arr)", globals={"arr": list(range(10000))}, repeat=5, number=1000)
print(f"best: {min(times):.4f}s")    # 最好情况（系统噪声最小）
print(f"avg:  {sum(times)/len(times):.4f}s")  # 平均
print(f"median: {sorted(times)[len(times)//2]:.4f}s")  # 中位数（推荐）
```

**为什么 best 比 avg 更可信？**

```
系统噪声只会让测量值**变慢**，不会变快
所以 min(times) 最接近"纯净"执行时间
但 pyperf 默认报告中位数，因为它对噪声更稳健

最佳实践：
  - 用 min() 作为"理论最优"的参考
  - 用 median() 作为最终报告值
  - 用 stddev 检查稳定性（CV < 5%）
```

### 原则 6：正确选择测量工具

```python
# 测速度（benchmark）→ timeit / pyperf
import timeit
timeit.timeit("sorted(arr)", globals={"arr": list(range(10000))}, number=100)

# 找热点（profiling）→ cProfile / line_profiler
import cProfile
cProfile.run("sorted(arr)", sort='cumtime')

# 测内存 → memory_profiler
from memory_profiler import profile

@profile
def my_func():
    data = [1] * 10**6
    return data
```

---

## 三、常见错误与后果

| 错误 | 后果 | 严重程度 |
|------|------|---------|
| 在 benchmark 中 print | 测量的是 IO 速度，结论完全错误 | 🔴 致命 |
| 不预热 | 第一次测量偏慢 10-30% | 🔴 致命 |
| 单次测量 | 结果完全随机，无统计意义 | 🔴 致命 |
| 不深拷贝数据 | 第二次运行已排序数组，快得离谱 | 🔴 致命 |
| 数据规模每次不同 | 结果无法比较 | 🟠 严重 |
| 不控制 Python 版本 | 版本间性能差异可达 2x | 🟠 严重 |
| 用 cProfile 做 benchmark | profiler 开销导致 2-10x 测量误差 | 🟠 严重 |
| 在虚拟机中测 | CPU 调度噪声，结果波动大 | 🟡 中等 |

---

## 四、timeit 字符串 vs lambda（重要 bug）

⚠️ **很多人不知道的坑：用 lambda 包装 timeit 会慢 40 倍！**

```python
import timeit

arr = list(range(5000))

# ✅ 正确：字符串形式
timeit.timeit("sorted(arr)", globals={"arr": arr}, number=100)
# ~0.055ms per call

# ❌ 错误：lambda 包装（实测慢 40 倍！）
timeit.timeit(lambda: sorted(arr), number=100)
# ~2.2ms per call
```

原因：`lambda` 本身有调用开销，且阻止了 timeit 的内部优化。

本项目的 `scripts/benchmark_core.py` 已修复此问题，始终使用字符串形式传参。

---

## Related

- [benchmark-statistics.md](benchmark-statistics.md) — 统计学基础
- [timeit.md](../tools/timeit.md) — timeit 标准库工具
- [cprofile.md](../tools/cprofile.md) — cProfile 性能分析

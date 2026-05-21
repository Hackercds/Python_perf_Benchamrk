# line_profiler 与 memory_profiler

## line_profiler - 行级性能分析

### 安装

```bash
pip install line_profiler
```

### 基本用法

```python
# my_module.py
from line_profiler import profile

@profile
def slow_function():
    data = list(range(100000))
    result = [x * 2 for x in data if x % 2 == 0]
    return sorted(result)
```

```bash
kernprof -l -v my_module.py
```

### 输出解读

```
Timer unit: 1e-06 s

Line #  Hits         Time  Per Hit   % Time  Line Contents
==============================================================================
     3                           0                            @profile
     4      1        12345.0    12345.0     45.1  def slow_function():
     5      1         5000.0     5000.0     18.3      data = list(range(100000))
     6      1        10000.0    10000.0     36.6      result = [x*2 for x in data if x % 2 == 0]
     7      1            0.0        0.0      0.0      return sorted(result)
```

**字段含义**：
- `Hits`: 该行被执行了多少次
- `Time`: 该行总耗时（微秒）
- `Per Hit`: 平均每次执行耗时
- `% Time`: 该行耗时占总时间的百分比

---

## memory_profiler - 内存分析

### 安装

```bash
pip install memory_profiler psutil
```

### 基本用法

```python
from memory_profiler import profile

@profile
def memory_intensive():
    arr = [list(range(100000)) for _ in range(10)]
    return arr
```

```bash
python -m memory_profiler my_module.py
```

### 输出解读

```
Line #  Mem usage  Increment  Line Contents
==============================================================================
     4      45.2 MiB    0.0 MiB   @profile
     5      48.1 MiB    2.9 MiB   def memory_intensive():
     6     123.4 MiB   75.3 MiB       arr = [list(range(100000)) for _ in range(10)]
     7     123.4 MiB    0.0 MiB   return arr
```

---

## line_profiler vs cProfile

| 维度 | cProfile | line_profiler |
|------|----------|---------------|
| 粒度 | 函数级 | **行级** |
| 开销 | 较小 | 较大 |
| 输出 | 函数调用树 | 每行执行次数+耗时 |

> 💡 **推荐工作流**：先用 cProfile 找到最慢的函数，再用 line_profiler 分析那个函数里哪一行最慢。

---

## Related

- [cprofile.md](cprofile.md) — cProfile 函数级分析
- [py-spy-flamegraph.md](py-spy-flamegraph.md) — 火焰图

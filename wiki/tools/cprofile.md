# cProfile - 函数级性能分析

> Python 内置的 C 扩展性能分析器，用于**定位性能瓶颈热点**，不适合做基准测试。

## ⚠️ 重要警告

> Python 官方明确指出：`cProfile` 等 profiler **不适合用来做基准测试**，profiler 本身会引入 2-10x 的性能开销。

---

## 一、基本用法

### 1.1 命令行

```bash
# 分析整个脚本
python -m cProfile -s cumtime myscript.py

# -s 排序字段：cumtime / tottime / name / ncalls 等
python -m cProfile -s tottime myscript.py

# 输出到文件
python -m cProfile -o output.prof myscript.py
```

### 1.2 Python API

```python
import cProfile
import pstats
from pstats import SortKey

# 运行并打印
cProfile.run("sorted(arr)", sort='cumtime')

# 运行并保存
cProfile.run("sorted(arr)", 'output.prof')

# 加载分析
p = pstats.Stats('output.prof')
```

---

## 二、输出字段解析

```
ncalls     调用次数（包含递归）
tottime    函数内部执行时间（不含子调用）
cumtime    累计时间（含所有子调用）
percall    cumtime / ncalls
filename   文件名 + 行号
```

**示例输出**：

```
         200000 function calls in 0.532 seconds

  Ordered by: cumulative time

  ncalls  tottime  percall  cumtime  percall  filename:lineno(function)
       1    0.000    0.000    0.532    0.532  quicksort.py:1(<module>)
  200000    0.231    0.000    0.461    0.000  quicksort.py:20(partition)
  200000    0.230    0.000    0.230    0.000  quicksort.py:30(swap)
       1    0.070    0.070    0.070    0.070  quicksort.py:60(quick_sort)
```

**如何阅读**：
1. `tottime` 高 → 这个函数本身计算量大
2. `cumtime` 高但 `tottime` 低 → 这个函数调用了大量子函数
3. `ncalls` 极高 → 调用次数太多，可能是循环内的重复计算

---

## 三、pstats 格式化输出

```python
import pstats
from pstats import SortKey

p = pstats.Stats('output.prof')

# 按累计时间排序
p.sort_stats(SortKey.CUMULATIVE).print_stats(20)

# 按函数内部时间排序
p.sort_stats(SortKey.TIME).print_stats(20)

# 只看特定模块
p.sort_stats(SortKey.CUMULATIVE).print_stats('mymodule')

# 看调用者
p.sort_stats(SortKey.CUMULATIVE).print_callers(20)

# 看被调用者
p.sort_stats(SortKey.CUMULATIVE).print_callees(20)

# 链式调用
(p
    .strip_dirs()
    .sort_stats(SortKey.CUMULATIVE)
    .print_stats(20))
```

---

## 四、与 Benchmark 的区别

| 维度 | cProfile | timeit |
|------|----------|--------|
| 用途 | 找热点 | 测速度 |
| 测量方式 | 注入钩子，统计调用 | 执行计时 |
| 开销 | 2-10x 慢 | 几乎无额外开销 |
| 输出 | 函数调用关系 | 毫秒数 |
| 适合场景 | "哪个函数最慢？" | "A 比 B 快多少？" |

---

## Related

- [benchmark-core-principles.md](../concepts/benchmark-core-principles.md) — Benchmark 六大原则
- [line-profiler.md](line-profiler.md) — 行级性能分析
- [py-spy-flamegraph.md](py-spy-flamegraph.md) — 火焰图

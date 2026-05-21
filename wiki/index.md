# Python Benchmark Wiki

> 本 Wiki 是 python-benchmark 项目的完整知识体系，可独立阅读。

---

## 知识索引

### 核心原理

| 页面 | 说明 | 重要程度 |
|------|------|----------|
| [benchmark-core-principles.md](concepts/benchmark-core-principles.md) | Benchmark 六大原则 | ⭐⭐⭐⭐⭐ |
| [benchmark-statistics.md](concepts/benchmark-statistics.md) | 统计学基础（均值/CV/置信区间/t-test） | ⭐⭐⭐⭐⭐ |
| [benchmark-datasets.md](concepts/benchmark-datasets.md) | 标准数据集生成器 | ⭐⭐⭐⭐ |

### Benchmark 工具

| 页面 | 说明 | 重要程度 |
|------|------|----------|
| [timeit.md](tools/timeit.md) | timeit 标准库详解 | ⭐⭐⭐⭐ |
| [pyperf.md](tools/pyperf.md) | pyperf 统计推断/结果比对 | ⭐⭐⭐⭐ |
| [pytest-benchmark.md](tools/pytest-benchmark.md) | pytest-benchmark CI 集成 | ⭐⭐⭐ |

### Profiling 工具

| 页面 | 说明 | 重要程度 |
|------|------|----------|
| [cprofile.md](tools/cprofile.md) | cProfile 函数级分析 | ⭐⭐⭐⭐ |
| [tools/line-profiler.md](tools/line-profiler.md) | line_profiler + memory_profiler |
| [tools/py-spy-flamegraph.md](tools/py-spy-flamegraph.md) | py-spy + 火焰图 |
| [tools/profiler-comparison.md](tools/profiler-comparison.md) | 🆕 Scalene / Memray / py-spy 全对比（2026 更新） |

---

## 快速导航

### 最常用工作流

**1. 对比算法速度**
```python
from scripts.benchmark_core import compare
from scripts.datasets import generate_all

results = compare([sorted, quick_sort, merge_sort], generate_all(10000), repeat=5)
```

**2. 定位性能热点**
```bash
python -m cProfile -s cumtime your_script.py
```

**3. 行级火焰图**
```bash
py-spy record -o profile.svg -- python your_script.py
```

---

## 常见问题

- [为什么 timeit 字符串比 lambda 快 40 倍？](concepts/benchmark-core-principles.md#timeit-lambda-bug)
- [如何选择正确的数据集？](concepts/benchmark-datasets.md)
- [Benchmark 和 Profiling 有什么区别？](concepts/benchmark-core-principles.md#benchmark-vs-profiling)

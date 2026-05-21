---
name: python-benchmark
description: Python 性能测试与分析技能。当用户提到「性能测试」「基准测试」「benchmark」「profiling」「cProfile」「timeit」「pyperf」「算法速度对比」「优化」时使用。
---

# Python 性能测试技能

> **核心原则**：Benchmark（测速度）≠ Profiling（找热点），混用会导致错误结论。

---

## 触发条件

以下任一情况加载本 skill：
- 用户要求对比算法/函数的执行速度
- 用户说「性能测试」「基准测试」「benchmark」
- 用户提到 `timeit` / `pyperf` / `pytest-benchmark` / `cProfile`
- 用户说「为什么我的代码慢」「哪里有性能瓶颈」

---

## 工具选择决策树

```
需要测速度（回答"谁更快"）
  → timeit（标准库，快速验证）
  → pyperf（统计推断 + CI，比 timeit 更专业）
  → pytest-benchmark（pytest 集成，CI 回归测试）

| 需要找热点（回答"哪里慢"）
| → cProfile（函数级，标准库）
| → Scalene（CPU+内存一体化，行级，2026推荐）
| → py-spy（火焰图，生产环境安全）

| 需要深度内存分析
| → Memray（Benchmark 出品，跟踪 native 扩展）
| → memory_profiler（行级内存分析）
```

---

## 快速用法

### Benchmark 框架（项目自带，修复了 lambda bug）

```python
import sys
sys.path.insert(0, '/home/hackercd/data/python-benchmark')
from scripts.benchmark_core import compare
from scripts.datasets import generate_all

results = compare(
    algorithms=[sorted, quick_sort, merge_sort],
    datasets=generate_all(n=5000),
    repeat=5,
    number=3
)
```

### timeit（标准库）

```python
import timeit

# ✅ 正确：字符串形式
timeit.timeit("sorted(arr)", globals={"arr": list(range(5000))}, number=1000)

# ❌ 错误：lambda 包装（慢 40 倍！）
timeit.timeit(lambda: sorted(arr), number=1000)
```

### pyperf（更专业）

```bash
pip install pyperf

# 基本测量
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" -r 20

# 版本比对（自动 t-test）
python -m pyperf timeit ... --append v1.json
python -m pyperf timeit ... --append v2.json
python -m pyperf compare v1.json v2.json
```

### cProfile（找热点）

```python
import cProfile, pstats
from pstats import SortKey

cProfile.run('quick_sort(arr)', 'output.prof')
p = pstats.Stats('output.prof')
p.strip_dirs().sort_stats(SortKey.CUMULATIVE).print_stats(20)
```

---

## Wiki 索引（按需加载）

本 SKILL 只做入口。需要深度知识时再读对应 wiki 页面：

| 需要了解 | 读 |
|---------|-----|
| Benchmark vs Profiling 区别 / 六大原则 | `wiki/concepts/benchmark-core-principles.md` |
| 统计学基础（均值/CV/置信区间/t-test） | `wiki/concepts/benchmark-statistics.md` |
| 数据集生成器（哨兵布局/最坏情况） | `wiki/concepts/benchmark-datasets.md` |
| timeit 详解 + 常见错误表格 | `wiki/tools/timeit.md` |
| pyperf 2.10 进阶用法 | `wiki/tools/pyperf.md` |
| pytest-benchmark CI 集成 | `wiki/tools/pytest-benchmark.md` |
| cProfile 详解 | `wiki/tools/cprofile.md` |
| line_profiler + memory_profiler | `wiki/tools/line-profiler.md` |
| py-spy + 火焰图制作 | `wiki/tools/py-spy-flamegraph.md` |
| **Scalene / Memray / py-spy 全对比** | `wiki/tools/profiler-comparison.md` |

---

## ⚠️ 常见错误速查

| 错误 | 后果 |
|------|------|
| `lambda` 包装 timeit | 慢 40 倍，必须用字符串形式 |
| benchmark 里 `print()` | IO 污染，结论完全错误 |
| 不预热 / 只跑一次 | 结果随机波动，无统计意义 |
| 用 cProfile 做 benchmark | profiler 开销导致 2-10x 误差 |
| 测破坏性函数不 deepcopy | 数据污染，后续结果失真 |

---

## 项目文件索引

```
/home/hackercd/data/python-benchmark/
├── SKILL.md                     ← 本入口（AI 加载此文件）
├── README.md                    ← 项目说明
├── scripts/
│   ├── benchmark_core.py        ← Benchmark / compare 类（修复了 lambda bug）
│   └── datasets.py             ← DataSets 数据集生成器
├── wiki/
│   ├── index.md               ← Wiki 总索引
│   ├── concepts/              ← 核心原理（3篇）
│   └── tools/                 ← 工具详解（6篇）
├── examples/sort_benchmark.py  ← 运行示例
└── tests/                     ← 单元测试
```

---

## 运行示例

```bash
# 对比排序算法
cd /home/hackercd/data/python-benchmark
python examples/sort_benchmark.py

# 运行测试
python -m pytest tests/ -v
```

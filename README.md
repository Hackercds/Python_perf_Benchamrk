# Python Benchmark

> Python 性能测试与分析开源项目。用于算法性能对比、数据结构性能分析、代码优化验证。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)

---

## 功能特性

- 🧪 **Benchmark 框架**：对算法/函数进行科学基准测试，支持多轮测试 + 统计分析
- 📊 **数据集生成器**：随机、已排序、逆序、近似有序、重复值等标准测试数据集
- 📈 **Profiling 工具**：cProfile / line_profiler / py-spy 性能分析
- 🔬 **统计学基础**：置信区间、异常值过滤、显著性检验（t-test）
- 🤖 **Hermes Agent Skill**：集成 AI Agent，可自动执行性能测试工作流

---

## 快速开始

### 安装依赖

```bash
pip install pyperf line_profiler memory_profiler pytest pytest-benchmark
```

### 5 分钟上手

```python
import sys
sys.path.insert(0, '/home/hackercd/data/python-benchmark')

from scripts.benchmark_core import Benchmark, compare
from scripts.datasets import generate_all

# 对比算法
results = compare(
    algorithms=[sorted, lambda x: sorted(x, reverse=True)],
    datasets=generate_all(n=5000),
    repeat=5,
    number=3
)

for ds, algos in results.items():
    for algo, r in algos.items():
        print(f"{ds}/{algo}: best={r['best']:.6f}s")
```

### 命令行工具

```bash
# pyperf 基准测试
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" -r 20

# cProfile 函数级分析
python -m cProfile -s cumtime your_script.py

# line_profiler 行级分析
kernprof -l -v examples/your_script.py
```

---

## 项目结构

```
python-benchmark/
├── README.md              ← 项目入口
├── LICENSE                ← MIT License
├── SKILL.md               ← 🤖 Hermes Agent Skill（AI Agent 调用入口）
│
├── scripts/
│   ├── __init__.py
│   ├── benchmark_core.py   ← Benchmark / BenchmarkResult / compare
│   └── datasets.py        ← DataSets 标准数据集生成器
│
├── wiki/                  ← 📖 完整知识体系（Markdown，可直接阅读）
│   ├── index.md           ← Wiki 索引
│   ├── concepts/
│   │   ├── benchmark-statistics.md     ← 统计学基础
│   │   ├── benchmark-core-principles.md ← Benchmark 六大原则
│   │   └── benchmark-datasets.md       ← 数据集生成器详解
│   └── tools/
│       ├── timeit.md                ← timeit 详解
│       ├── pyperf.md                 ← pyperf 进阶
│       ├── pytest-benchmark.md       ← pytest-benchmark CI 集成
│       ├── cprofile.md               ← cProfile 详解
│       ├── line-profiler.md          ← line_profiler 详解
│       └── py-spy-flamegraph.md      ← 火焰图制作
│
├── examples/              ← 示例代码
│   └── sort_benchmark.py ← 排序算法对比示例
│
└── tests/                 ← 单元测试
    ├── test_benchmark_core.py
    └── test_datasets.py
```

---

## 知识体系（Wiki 索引）

### 核心原理

| 页面 | 说明 |
|------|------|
| [wiki/concepts/benchmark-core-principles.md](wiki/concepts/benchmark-core-principles.md) | Benchmark 六大原则 |
| [wiki/concepts/benchmark-statistics.md](wiki/concepts/benchmark-statistics.md) | 统计学基础（均值/标准差/CV/置信区间/t-test） |

### Benchmark 工具

| 页面 | 说明 |
|------|------|
| [wiki/tools/timeit.md](wiki/tools/timeit.md) | timeit 标准库 |
| [wiki/tools/pyperf.md](wiki/tools/pyperf.md) | pyperf 专业基准测试 |
| [wiki/tools/pytest-benchmark.md](wiki/tools/pytest-benchmark.md) | pytest-benchmark CI 集成 |

### Profiling 工具

| 页面 | 说明 |
|------|------|
| [wiki/tools/cprofile.md](wiki/tools/cprofile.md) | cProfile 函数级分析 |
| [wiki/tools/line-profiler.md](wiki/tools/line-profiler.md) | line_profiler 行级分析 |
| [wiki/tools/py-spy-flamegraph.md](wiki/tools/py-spy-flamegraph.md) | py-spy + 火焰图 |

---

## 工具选择决策树

```
需要测速度（Benchmark）
  → timeit（标准库，快速验证）
  → pyperf（统计推断、结果比对、CI集成）
  → pytest-benchmark（pytest集成，回归测试）

需要找热点（Profiling）
  → cProfile（函数级，标准库）
  → line_profiler（行级）
  → py-spy（火焰图，精准定位）

需要内存分析
  → memory_profiler
```

---

## Benchmark 六大原则

> ⚠️ **核心原则**：Benchmark 和 Profiling 是两个不同的东西，混用会导致错误结论。

| 原则 | 说明 |
|------|------|
| 控制变量 | 输入数据、规模、Python 版本、运行环境必须一致 |
| 防止数据污染 | 破坏性操作（如排序）必须 deepcopy |
| 禁止 IO | print/logging/文件写入会严重干扰结果 |
| 多轮测试 | 单次测量无意义，必须 repeat 取 best/avg/median |
| Warmup 预热 | 第一次运行可能更慢（cache/解释器初始化） |
| 选对工具 | 测速度用 timeit/pyperf，找热点用 cProfile/line_profiler |

---

## Hermes Agent Skill

本项目的 `SKILL.md` 是为 [Hermes Agent](https://github.com/nousresearch/hermes-agent) 设计的 AI Agent 技能定义文件。

当用户提到以下关键词时，Agent 会自动加载此 Skill：
- `benchmark` / `基准测试` / `性能测试`
- `cProfile` / `timeit` / `pyperf`
- `profiling` / `性能分析` / `优化`

Skill 会引导 Agent：
1. 根据场景选择正确的工具
2. 执行 Benchmark 或 Profiling
3. 提供统计分析结果
4. 给出优化建议

---

## License

MIT License

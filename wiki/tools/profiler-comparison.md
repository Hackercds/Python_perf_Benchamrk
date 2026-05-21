# Python Profiler 全家桶对比

> 2025-2026 年 Python 性能分析工具最新格局

---

## 2025-2026 新动态

- **pyperf** 更新到 2.10.0，支持自动校准和多 worker
- **Scalene** 更新到 v2.2.1（2026-03），CPU + GPU + 内存一体化分析
- **Memray**（Bloomberg 出品）成为内存分析新标杆，支持跟踪 native 扩展
- **py-spy** 依然是轻量采样分析的首选

---

## 工具选择决策树（更新版）

```
需要测速度（Benchmark）
  → timeit（标准库，快速验证）
  → pyperf 2.10（统计推断 + CI，比 timeit 更专业）
  → pytest-benchmark（pytest 集成，CI 回归测试）

需要找热点（Profiling）
  → Scalene（一体化：CPU + 内存 + GPU，行级，开销小）
  → py-spy（火焰图，生产环境安全）
  → cProfile（函数级，标准库，插桩式）

需要内存深度分析
  → Memray（Bloomberg 出品，跟踪 native 扩展，比 py-spy 更精确）
  → memory_profiler（行级内存分析）
```

---

## 五款 Profiler 对比

| 工具 | 类型 | 粒度 | 内存分析 | 开销 | 适合场景 |
|------|------|------|---------|------|---------|
| **cProfile** | 插桩 | 函数级 | ❌ | 2-10x | 快速定位函数级热点 |
| **line_profiler** | 插桩 | 行级 | ❌ | 较大 | 精确定位函数内哪一行慢 |
| **py-spy** | 采样 | 函数/行级 | ⚠️ 采样估计 | < 5% | 生产环境，火焰图 |
| **Scalene** | 采样 | 行级 | ✅ 追踪 | < 10% | CPU+内存一体化分析 |
| **Memray** | 追踪 | 函数/行级 | ✅ 完全跟踪 | 中等 | 深度内存分析（native 扩展） |

---

## Scalene — 新一代一体化分析器

```bash
pip install scalene
```

### 核心特点

- **CPU + 内存 + GPU** 一体化
- **行级** 分析（比 cProfile 更细粒度）
- 生成可视化 HTML 报告
- 支持 compare 模式（对比两次运行的差异）

### 基本用法

```bash
# 完整分析
scalene your_script.py

# 只分析 CPU
scalene --cpu-only your_script.py

# 只分析内存
scalene --memory-only your_script.py

# 输出 HTML 报告
scalene --html your_script.py

# 对比两次运行
scalene --compare baseline.json after.json your_script.py
```

### 输出示例

```
Scalene: profiling... (press Ctrl+C to stop)

Memory: ████████████░░░░░░░░░░░░░░░░░░░░░ 45.0 MiB
CPU:    ████████████████████░░░░░░░░░░░░░░ 68.2%

Line-level memory and CPU profiling:
  %CPU  %mem   lineno  code
  45.2  23.1    15     result = sorted(data)
  12.3   0.0    18     return result
```

---

## Memray — Bloomberg 出品深度内存分析

```bash
pip install memray
```

### 核心特点

- **完全跟踪** 所有内存分配（包括 native C/C++ 扩展）
- 多种输出模式：flamegraph / table / tree / live
- 比 py-spy 的采样方式**更精确**
- 支持线程级分析

### 基本用法

```bash
# 运行并生成火焰图
memray run --output result.bin your_script.py
memray flamegraph result.bin

# 表格视图
memray table result.bin

# 实时查看（终端）
memray live your_script.py

# 树状视图（调用栈）
memray tree result.bin
```

### vs py-spy 内存分析

| 对比项 | py-spy | Memray |
|--------|--------|--------|
| 原理 | 采样估计 | 完全追踪 |
| native 扩展 | 无法跟踪 | ✅ 完整跟踪 |
| 精度 | 近似值 | 精确值 |
| 开销 | 较小 | 中等 |

---

## py-spy（经典之选）

```bash
pip install py-spy
```

### 三种模式

```bash
# record — 生成火焰图（最常用）
py-spy record -o profile.svg -- python your_script.py

# top — 实时终端视图
py-spy top -- python your_script.py

# dump — 打印当前调用栈
py-spy dump --pid 12345
```

---

## 推荐工作流

### 日常开发
```
cProfile（函数级）→ line_profiler（行级）→ py-spy 火焰图
```

### 深度内存问题
```
Memray（追踪）→ memray flamegraph（可视化）
```

### 一体化分析（新推荐）
```
Scalene（CPU + 内存 + GPU 一体）
```

---

## Related

- [cprofile.md](cprofile.md) — cProfile 详解
- [line-profiler.md](line-profiler.md) — line_profiler + memory_profiler
- [py-spy-flamegraph.md](py-spy-flamegraph.md) — py-spy + 火焰图

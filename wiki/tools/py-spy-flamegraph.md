# py-spy 与火焰图

> py-spy 是 Python 的采样分析器，通过**操作系统级采样**（不侵入被测程序）生成火焰图，开销极小（< 5%）。

## 安装

```bash
pip install py-spy
```

---

## 一、采样原理

```
cProfile/line_profiler（插桩）：
  → 在每个函数入口/出口插入代码
  → 测量开销大（2-10x 变慢）
  → 精确但侵入性强

py-spy（采样）：
  → 每隔一段时间（如 10ms）向进程发信号
  → 采样时只读取调用栈，不修改任何状态
  → 开销极小（< 5%），可生产环境使用
```

---

## 二、基本用法

```bash
# 记录模式（最常用）
py-spy record -o profile.svg -- python my_script.py

# 实时查看（类似 top）
py-spy top -- python my_script.py

# 高频采样（更精确）
py-spy record -F 1000 -o profile.svg -- python my_script.py

# 采样时长
py-spy record -d 60 -o profile.svg -- python my_script.py
```

---

## 三、火焰图阅读指南

```
        [main]                              ← 栈顶（根调用）
           |
        [process]                           ← 第二层
           |
        [quick_sort]──[partition]──[...]   ← 第三层（多个子调用）
           |
        [swap]                              ← 第四层
```

- **Y 轴** = 调用栈深度（从下到上是调用链路）
- **X 轴** = 采样时间（越长 = 该函数累计耗时越多）
- **顶层方框** = 栈顶函数，最宽 = 最热（采样最多）

---

## 四、Linux perf

```bash
# 安装
sudo apt install linux-tools-common

# 采样 Python 程序
perf record -g -- python my_script.py
perf script | stackcollapse-perf.pl | flamegraph.pl > profile.svg
```

---

## 五、常见火焰图形态

**"悬崖"形态（有瓶颈）**：

```
        [main]
           |
        [worker]
           |
        [SLOW_FUNC]                    ← 这一层特别宽
           |
        [helper]
```

→ 说明 `SLOW_FUNC` 是瓶颈

**"波浪"形态（周期性任务）**：

```
  [*]    [*]    [*]    [*]    [*]    [*]
  | |    | |    | |    | |    | |    | |
[main] [main] [main] [main] [main] [main]
```

→ 说明有周期性操作（如定时任务）

---

## Related

- [cprofile.md](cprofile.md) — cProfile 函数级分析
- [line-profiler.md](line-profiler.md) — line_profiler 行级分析
- [benchmark-core-principles.md](../concepts/benchmark-core-principles.md) — Benchmark 六大原则

# timeit - 标准库基准测试

> Python 内置的基准测试工具，适合快速验证算法速度。

---

## 一、基本用法

### 1.1 timeit.timeit

```python
import timeit

# ✅ 正确：字符串 + globals
timeit.timeit("sorted(arr)", globals={"arr": list(range(5000))}, number=1000)

# ❌ 错误：用 lambda（实测慢 40 倍！）
timeit.timeit(lambda: sorted(arr), globals={"arr": list(range(5000))}, number=1000)
```

### 1.2 timeit.repeat（多轮测试）

```python
times = timeit.repeat(
    "sorted(arr)",
    globals={"arr": list(range(5000))},
    repeat=5,    # 跑 5 轮
    number=100   # 每轮执行 100 次
)

best, avg, median = min(times), sum(times)/len(times), sorted(times)[len(times)//2]
print(f"best={best:.4f}s, avg={avg:.4f}s, median={median:.4f}s")
```

### 1.3 命令行

```bash
python -m timeit -n 1000 -r 5 "sorted(range(5000))"
# -n: 每轮执行次数
# -r: 重复轮数
```

---

## 二、常见错误

| 错误 | 后果 |
|------|------|
| `print()` 在 stmt 里 | IO 污染，结果慢 100 倍 |
| 用 lambda 包装 | 引入额外调用开销，慢 40 倍 |
| 不 repeat | 单次结果随机波动 |
| 不 deepcopy | 数据污染，结果失真 |

---

## 三、命令行参数

```bash
python -m timeit [options]

-n 1000     # 每轮执行 1000 次
-r 5        # 重复 5 轮
-s '...'    # setup 代码（只执行一次）
-p         # 显示更精确的计时器
-v         # 显示完整统计信息
```

---

## Related

- [benchmark-core-principles.md](../concepts/benchmark-core-principles.md) — Benchmark 六大原则
- [pyperf.md](pyperf.md) — 更专业的基准测试工具

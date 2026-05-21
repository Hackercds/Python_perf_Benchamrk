# pytest-benchmark - CI 集成

> 将基准测试集成到 pytest，适合 CI/CD 回归测试。

## 安装

```bash
pip install pytest pytest-benchmark
```

---

## 一、基本用法

```python
# test_sort.py
import pytest

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def test_sorting(benchmark, pytestconfig):
    # pytest-benchmark 会自动处理 warmup、repeat 等
    result = benchmark(quick_sort, list(range(1000)))
    assert result == sorted(result)
```

运行：

```bash
pytest test_sort.py -v
# 输出：
# test_sorting    1000      12.34 us     12.45 us    12.38 us
```

---

## 二、保存基准（回归测试）

```bash
# 第一次运行，保存基准
pytest test_sort.py --benchmark-only

# 后续运行，自动对比基准
pytest test_sort.py --benchmark-compare

# 如果性能下降，测试失败
# FAILED - 1% slower than before (threshold: 2%)
```

---

## 三、配置

```ini
# pytest.ini 或 pyproject.toml
[tool.pytest.ini_options]
addopts = [
    "--benchmark-only",       # 只运行 benchmark，不自动比较
    "--benchmark-autosave",   # 每次自动保存
    "--benchmark-compare",    # 自动对比上次基准
    "--benchmark-min-rounds=5", # 最少 5 轮
]
```

---

## 四、常见问题

| 问题 | 解决 |
|------|------|
| 基准每次都变 | 使用 `--benchmark-autosave` 保存到文件 |
| CI 结果不稳定 | 增加 `--benchmark-min-rounds=10` |
| 想禁用 benchmark | `pytest --benchmark-skip` |

---

## Related

- [timeit.md](timeit.md) — timeit 标准库
- [pyperf.md](pyperf.md) — pyperf 统计推断

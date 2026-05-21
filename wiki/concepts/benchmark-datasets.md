# Benchmark 数据集生成器

## 一、数据集类型与 Benchmark 场景

| 数据集类型 | 生成方式 | 适合测试的场景 |
|-----------|---------|--------------|
| 随机 | `random.shuffle` | 通用情况 |
| 已排序 | `range(n)` | 最优情况 |
| 逆序 | `range(n)[::-1]` | 最坏情况（哨兵布局） |
| 几乎有序 | 部分排序 | 真实场景 |
| 重复元素多 | `random.choice` | 边界情况 |

---

## 二、项目数据集生成器

项目自带 `scripts/datasets.py`，可直接使用：

```python
import sys
sys.path.insert(0, '/home/hackercd/data/python-benchmark')
from scripts.datasets import DataSets, generate_all

# 生成全部标准数据集
datasets = generate_all(n=5000)
# {'random': [...], 'sorted': [...], 'reverse': [...], 'duplicate': [...], 'nearly_sorted': [...]}

# 单独生成
arr_random = DataSets.random_data(5000)
arr_sorted = DataSets.sorted_data(5000)           # 最好情况
arr_reverse = DataSets.reverse_data(5000)          # 最坏情况
arr_nearly_sorted = DataSets.nearly_sorted_data(5000, swap_ratio=0.05)
arr_duplicate = DataSets.duplicate_data(5000, kinds=10)
```

---

## 三、哨兵布局（最坏情况）

### 3.1 什么是哨兵布局

```python
def sentinel_layout(n: int) -> list:
    """对快速排序极不友好的数据"""
    return list(range(n))  # [0, 1, 2, 3, ..., n-1]
```

### 3.2 为什么最坏

```
sentinel arr = [0, 1, 2, 3, 4, 5]
pivot = arr[0] = 0

left  = []          ← 没有比 0 小的
middle = [0]        ← pivot 本身
right = [1, 2, 3, 4, 5] ← 5 个元素

→ 分区极度不均衡：O(n) + O(n-1) + O(1) = O(n²)
```

### 3.3 逆序哨兵

```python
def reverse_sentinel(n: int) -> list:
    return list(range(n, -1, -1))  # [n, n-1, ..., 1, 0]
```

---

## 四、几乎有序（真实场景）

### 4.1 随机交换方式

```python
def nearly_sorted_data(n: int, swap_ratio: float = 0.05) -> list:
    arr = list(range(n))
    swap_times = int(n * swap_ratio)
    for _ in range(swap_times):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        arr[i], arr[j] = arr[j], arr[i]
    return arr
```

### 4.2 窗口局部乱序（更真实）

```python
def almost_sorted(n: int, k: int = 10) -> list:
    """
    每次把距离它最终位置 k 个位置内的元素交换
    场景：银行账单（日期排序后只有少量新交易）
    """
    arr = list(range(n))
    for i in range(0, n, k):
        end = min(i + k, n)
        window = arr[i:end]
        random.shuffle(window)
        arr[i:end] = window
    return arr
```

---

## 五、数据集与算法场景对照

| 数据集 | 适用算法 | 目的 |
|--------|----------|------|
| `random` | 通用排序/搜索 | 一般情况 |
| `sorted` | 二分搜索 | 验证最好情况 |
| `reverse` | 冒泡/插入/快排 | 验证最坏情况（哨兵布局） |
| `nearly_sorted` | 插入排序 | 真实场景模拟 |
| `duplicate` | 去重/哈希 | 重复值影响 |

---

## Related

- [benchmark-core-principles.md](benchmark-core-principles.md) — Benchmark 六大原则（控制变量）
- [benchmark-statistics.md](benchmark-statistics.md) — 统计学基础

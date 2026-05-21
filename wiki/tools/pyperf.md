# pyperf - 专业基准测试（v2.10）

> Python 官方开发的性能基准测试工具，比 timeit 更专业，支持统计分析和结果比对。

## 安装

```bash
pip install pyperf
```

---

## 一、基础用法

```bash
# 基本测量
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)"

# 多次运行取统计（推荐）
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" -r 20

# 输出示例
# mean: 269 us
# median: 268 us
# stddev: 2 us
# min: 266 us
# max: 275 us
# CI: 268.7 us +/- 1.6 us
# mode: 267 us
```

---

## 二、结果比对（版本 A vs 版本 B）

```bash
# 记录版本 A
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" --append v1.json

# 记录版本 B
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" --append v2.json

# 比对（自动 Welch's t-test）
python -m pyperf compare v1.json v2.json
```

输出：

```
v1.json: mean=269 us
v2.json: mean=245 us

v2.json has a speedup of 1.09x
B is 9.4% faster (p=0.0003, 99.97% confidence)
```

---

## 三、高级参数

```bash
# Warmup 控制
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" -w 3

# 异常值过滤
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" --trim-outliers

# 置信区间
python -m pyperf timeit -s "arr=list(range(10000))" "sorted(arr)" --confidence-level 0.99
```

---

## 四、结果管理

```bash
# 查看统计
python -m pyperf stats result.json

# 合并结果
python -m pyperf merge result1.json result2.json -o merged.json

# 导出 CSV
python -m pyperf format --format csv result.json > result.csv
```

---

## Related

- [timeit.md](timeit.md) — timeit 标准库
- [benchmark-statistics.md](../concepts/benchmark-statistics.md) — 统计学基础

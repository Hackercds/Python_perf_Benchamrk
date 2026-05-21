"""
测试 benchmark_core.py
"""
import sys
sys.path.insert(0, '/home/hackercd/data/python-benchmark')

from scripts.benchmark_core import Benchmark, BenchmarkResult, compare
from scripts.datasets import generate_all


def test_benchmark_result():
    result = BenchmarkResult("test", [1.0, 1.1, 0.9, 1.05, 0.95])
    assert result.best == 0.9
    assert abs(result.avg - 1.0) < 0.01
    d = result.to_dict()
    assert "best" in d
    assert "avg" in d
    print("BenchmarkResult: OK")


def test_benchmark_run():
    bm = Benchmark(repeat=3, number=5, warmup=1)
    result = bm.run(sorted, list(range(1000)))
    assert isinstance(result, BenchmarkResult)
    assert result.best > 0
    print(f"Benchmark.run: best={result.best:.6f}s")


def test_compare():
    results = compare(
        [sorted, lambda x: sorted(x)],
        {"small": list(range(100)), "large": list(range(1000))},
        repeat=2,
        number=3
    )
    assert "small" in results
    assert "large" in results
    assert "sorted" in results["small"]
    print("compare: OK")


if __name__ == "__main__":
    test_benchmark_result()
    test_benchmark_run()
    test_compare()
    print("\n✅ benchmark_core 测试通过")

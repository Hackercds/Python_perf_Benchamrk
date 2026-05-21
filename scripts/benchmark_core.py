"""
Python Benchmark Core Module
专业级基准测试框架
"""
import timeit
import copy
from statistics import mean, median
from typing import Callable, Any, List


class BenchmarkResult:
    """基准测试结果"""

    def __init__(self, name: str, times: List[float]):
        self.name = name
        self.times = times
        self.best = min(times)
        self.avg = mean(times)
        self.median = median(times)
        self.variance = (sum((t - self.avg) ** 2 for t in times) / len(times)) if len(times) > 1 else 0

    def show(self):
        """打印结果"""
        print("=" * 60)
        print(f"Algorithm : {self.name}")
        print(f"Best Time : {self.best:.6f}s")
        print(f"Avg Time  : {self.avg:.6f}s")
        print(f"Median   : {self.median:.6f}s")
        print(f"Variance : {self.variance:.6f}")
        print("=" * 60)
        print()

    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            "name": self.name,
            "best": self.best,
            "avg": self.avg,
            "median": self.median,
            "variance": self.variance
        }


class Benchmark:
    """基准测试运行器"""

    def __init__(self, repeat: int = 5, number: int = 3, warmup: int = 1):
        """
        初始化基准测试

        Args:
            repeat: 测试轮数
            number: 每轮执行次数
            warmup: 预热次数
        """
        self.repeat = repeat
        self.number = number
        self.warmup = warmup

    def run(self, func: Callable, data: Any, *, copy_data: bool = True) -> BenchmarkResult:
        """
        运行基准测试

        Args:
            func: 待测函数
            data: 测试数据
            copy_data: 是否 deepcopy（破坏性函数如 list.sort() 应设为 False）

        Returns:
            BenchmarkResult 对象
        """
        # Warmup（单独运行，不用 timeit）
        warmup_data = copy.deepcopy(data) if copy_data else data
        for _ in range(self.warmup):
            func(warmup_data)

        # 执行基准测试
        # ⚠️ 必须用字符串形式传给 timeit，用 lambda 包装会慢 40 倍！
        if copy_data:
            times = timeit.repeat(
                stmt="func(data)",
                globals={"func": func, "data": copy.deepcopy(data)},
                repeat=self.repeat,
                number=self.number
            )
        else:
            times = timeit.repeat(
                stmt="func(data)",
                globals={"func": func, "data": data},
                repeat=self.repeat,
                number=self.number
            )

        return BenchmarkResult(func.__name__, times)


def compare(algorithms: List[Callable], datasets: dict, repeat: int = 5, number: int = 3, warmup: int = 1, *, copy_data: bool = True) -> dict:
    """
    对比多个算法在多个数据集上的表现

    Args:
        algorithms: 算法列表
        datasets: 数据集字典 {name: data}
        repeat: 测试轮数
        number: 每轮执行次数
        warmup: 预热次数
        copy_data: 是否 deepcopy（破坏性函数如 list.sort() 应设为 False）

    Returns:
        结果字典
    """
    benchmark = Benchmark(repeat=repeat, number=number, warmup=warmup)
    results = {}

    for dataset_name, data in datasets.items():
        results[dataset_name] = {}
        for algo in algorithms:
            result = benchmark.run(algo, data, copy_data=copy_data)
            results[dataset_name][algo.__name__] = result.to_dict()

    return results

"""
标准测试数据集生成器
"""
import random
from typing import List, Optional


class DataSets:
    """标准测试数据集"""

    @staticmethod
    def random_data(n: int, low: int = 1, high: int = 1000000) -> List[int]:
        """
        随机数据

        Args:
            n: 数据规模
            low: 最小值
            high: 最大值

        Returns:
            随机整数列表
        """
        return [random.randint(low, high) for _ in range(n)]

    @staticmethod
    def sorted_data(n: int) -> List[int]:
        """
        已排序数据（最好情况）

        Args:
            n: 数据规模

        Returns:
            有序整数列表
        """
        return list(range(n))

    @staticmethod
    def reverse_data(n: int) -> List[int]:
        """
        逆序数据（最坏情况）

        Args:
            n: 数据规模

        Returns:
            逆序整数列表
        """
        return list(range(n, 0, -1))

    @staticmethod
    def duplicate_data(n: int, kinds: int = 10) -> List[int]:
        """
        重复数据

        Args:
            n: 数据规模
            kinds: 重复种类数

        Returns:
            含重复值的列表
        """
        return [random.randint(1, kinds) for _ in range(n)]

    @staticmethod
    def nearly_sorted_data(n: int, swap_ratio: float = 0.05) -> List[int]:
        """
        近有序数据（真实场景）

        Args:
            n: 数据规模
            swap_ratio: 交换比例

        Returns:
            近似有序的列表
        """
        arr = list(range(n))
        swap_times = int(n * swap_ratio)

        for _ in range(swap_times):
            i = random.randint(0, n - 1)
            j = random.randint(0, n - 1)
            arr[i], arr[j] = arr[j], arr[i]

        return arr

    @staticmethod
    def float_data(n: int, low: float = 0.0, high: float = 1.0) -> List[float]:
        """
        浮点数据

        Args:
            n: 数据规模
            low: 最小值
            high: 最大值

        Returns:
            随机浮点数列表
        """
        return [random.uniform(low, high) for _ in range(n)]

    @staticmethod
    def string_data(n: int, length: int = 10) -> List[str]:
        """
        字符串数据

        Args:
            n: 数据规模
            length: 字符串长度

        Returns:
            随机字符串列表
        """
        import string
        return [''.join(random.choices(string.ascii_letters, k=length)) for _ in range(n)]


def generate_all(n: int = 5000) -> dict:
    """
    生成所有标准测试数据集

    Args:
        n: 数据规模

    Returns:
        数据集字典
    """
    return {
        "random": DataSets.random_data(n),
        "sorted": DataSets.sorted_data(n),
        "reverse": DataSets.reverse_data(n),
        "duplicate": DataSets.duplicate_data(n),
        "nearly_sorted": DataSets.nearly_sorted_data(n)
    }

"""
测试 datasets.py 生成器
"""
import sys
sys.path.insert(0, '/home/hackercd/data/python-benchmark')

from scripts.datasets import DataSets, generate_all


def test_random():
    data = DataSets.random_data(100)
    assert len(data) == 100
    print(f"random_data: {data[:5]}...")


def test_sorted():
    data = DataSets.sorted_data(10)
    assert data == list(range(10))
    print(f"sorted_data: {data}")


def test_reverse():
    data = DataSets.reverse_data(10)
    assert data == list(range(10, 0, -1))
    print(f"reverse_data: {data}")


def test_nearly_sorted():
    data = DataSets.nearly_sorted_data(100, swap_ratio=0.1)
    assert len(data) == 100
    # 大部分应该有序
    sorted_data = sorted(data)
    diff_count = sum(1 for a, b in zip(data, sorted_data) if a != b)
    print(f"nearly_sorted_data: {diff_count}/100 元素乱序")


def test_duplicate():
    data = DataSets.duplicate_data(100, kinds=5)
    assert len(data) == 100
    unique = set(data)
    print(f"duplicate_data: {len(unique)} 个不同值")


def test_generate_all():
    datasets = generate_all(1000)
    assert "random" in datasets
    assert "sorted" in datasets
    assert "reverse" in datasets
    assert "duplicate" in datasets
    assert "nearly_sorted" in datasets
    print("generate_all: OK")


if __name__ == "__main__":
    test_random()
    test_sorted()
    test_reverse()
    test_nearly_sorted()
    test_duplicate()
    test_generate_all()
    print("\n✅ 所有测试通过")

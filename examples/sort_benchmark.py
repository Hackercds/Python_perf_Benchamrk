#!/usr/bin/env python3
"""
Quick Sort 示例 - 演示 Benchmark 框架用法
"""
import sys
sys.path.insert(0, '/home/hackercd/data/python-benchmark')

from scripts.benchmark_core import Benchmark, compare
from scripts.datasets import generate_all


def quick_sort(arr):
    """快速排序实现"""
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def merge_sort(arr):
    """归并排序实现"""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    """合并两个有序数组"""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    n = 5000
    datasets = generate_all(n)
    algorithms = [sorted, quick_sort, merge_sort]

    print(f"Benchmark: 对比三种排序算法，N={n}")
    print("=" * 70)

    results = compare(
        algorithms=algorithms,
        datasets=datasets,
        repeat=5,
        number=3
    )

    for ds, algos in results.items():
        print(f"\nDataset: {ds}")
        for algo_name, r in algos.items():
            print(f"  {algo_name:12s}  best={r['best']:.6f}s  avg={r['avg']:.6f}s  median={r['median']:.6f}s")

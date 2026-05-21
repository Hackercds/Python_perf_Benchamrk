"""
Python Benchmark Skill
专业级性能基准测试框架
"""
from .benchmark_core import Benchmark, BenchmarkResult, compare
from .datasets import DataSets, generate_all

__all__ = ['Benchmark', 'BenchmarkResult', 'compare', 'DataSets', 'generate_all']

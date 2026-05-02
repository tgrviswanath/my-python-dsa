"""
01_big_o.py — Big-O Complexity Demonstrations
Each function shows a different complexity class with timing.
"""
import time
import sys
from typing import List


# ── O(1) — Constant ──────────────────────────────────────────
def get_first(arr: List[int]) -> int:
    """O(1) time, O(1) space."""
    return arr[0] if arr else -1


# ── O(log n) — Logarithmic ───────────────────────────────────
def binary_search(arr: List[int], target: int) -> int:
    """O(log n) time, O(1) space."""
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# ── O(n) — Linear ────────────────────────────────────────────
def linear_search(arr: List[int], target: int) -> int:
    """O(n) time, O(1) space."""
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1


# ── O(n log n) — Linearithmic ────────────────────────────────
def merge_sort(arr: List[int]) -> List[int]:
    """O(n log n) time, O(n) space."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left: List[int], right: List[int]) -> List[int]:
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]


# ── O(n²) — Quadratic ────────────────────────────────────────
def bubble_sort(arr: List[int]) -> List[int]:
    """O(n²) time, O(1) space."""
    arr = arr[:]
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# ── O(2ⁿ) — Exponential ──────────────────────────────────────
def fib_naive(n: int) -> int:
    """O(2^n) time, O(n) space (call stack)."""
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


# ── O(n) with memoization ────────────────────────────────────
def fib_memo(n: int, memo: dict = None) -> int:
    """O(n) time, O(n) space."""
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


# ── Space complexity demos ────────────────────────────────────
def sum_array(arr: List[int]) -> int:
    """O(1) space — no extra allocation."""
    return sum(arr)

def prefix_sums(arr: List[int]) -> List[int]:
    """O(n) space — new array of same size."""
    result = [0] * len(arr)
    result[0] = arr[0]
    for i in range(1, len(arr)):
        result[i] = result[i - 1] + arr[i]
    return result


# ── Timing utility ────────────────────────────────────────────
def time_it(func, *args):
    start = time.perf_counter()
    result = func(*args)
    elapsed = time.perf_counter() - start
    return result, elapsed


# ── Tests ─────────────────────────────────────────────────────
def test_complexities():
    arr = list(range(1000))

    # O(1)
    assert get_first([5, 3, 1]) == 5
    assert get_first([]) == -1

    # O(log n)
    assert binary_search(arr, 500) == 500
    assert binary_search(arr, 1001) == -1

    # O(n)
    assert linear_search([3, 1, 4, 1, 5], 4) == 2

    # O(n log n)
    assert merge_sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]

    # O(n²)
    assert bubble_sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]

    # O(2^n) vs O(n) fibonacci
    assert fib_naive(10) == 55
    assert fib_memo(10) == 55
    assert fib_memo(50) == 12586269025  # fast with memo

    # Space complexity
    assert prefix_sums([1, 2, 3, 4]) == [1, 3, 6, 10]

    print("✅ All complexity tests passed!")

    # Timing comparison: fib_naive vs fib_memo
    _, t1 = time_it(fib_naive, 30)
    _, t2 = time_it(fib_memo, 30)
    print(f"fib_naive(30): {t1:.4f}s  |  fib_memo(30): {t2:.6f}s")
    print(f"Speedup: {t1/t2:.0f}x")


if __name__ == "__main__":
    test_complexities()

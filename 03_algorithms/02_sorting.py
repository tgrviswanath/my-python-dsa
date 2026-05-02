"""
02_sorting.py — Sorting Algorithms: Merge, Quick, Heap, Counting, Radix
All with complexity analysis and interview-ready implementations
"""
from typing import List
import random


# ════════════════════════════════════════════════════════════
# MERGE SORT — O(n log n) time, O(n) space
# ════════════════════════════════════════════════════════════

def merge_sort(arr: List[int]) -> List[int]:
    """
    Stable sort. Divide & conquer.
    Best/Avg/Worst: O(n log n). Space: O(n).
    """
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)

def _merge(left: List[int], right: List[int]) -> List[int]:
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]


def count_inversions(arr: List[int]) -> int:
    """
    Count pairs (i,j) where i<j and arr[i]>arr[j].
    O(n log n) using modified merge sort.
    """
    count = [0]

    def merge_count(arr):
        if len(arr) <= 1: return arr
        mid = len(arr) // 2
        left = merge_count(arr[:mid])
        right = merge_count(arr[mid:])
        merged, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i]); i += 1
            else:
                count[0] += len(left) - i   # all remaining left elements > right[j]
                merged.append(right[j]); j += 1
        return merged + left[i:] + right[j:]

    merge_count(arr[:])
    return count[0]


# ════════════════════════════════════════════════════════════
# QUICK SORT — O(n log n) avg, O(n²) worst
# ════════════════════════════════════════════════════════════

def quick_sort(arr: List[int], lo: int = 0, hi: int = None) -> List[int]:
    """
    In-place. Unstable. O(n log n) avg, O(n²) worst.
    Randomized pivot avoids worst case.
    """
    if hi is None:
        arr = arr[:]
        hi = len(arr) - 1
    if lo < hi:
        pivot_idx = _partition(arr, lo, hi)
        quick_sort(arr, lo, pivot_idx - 1)
        quick_sort(arr, pivot_idx + 1, hi)
    return arr

def _partition(arr: List[int], lo: int, hi: int) -> int:
    """Lomuto partition scheme."""
    # Randomize pivot to avoid O(n²) on sorted input
    rand_idx = random.randint(lo, hi)
    arr[rand_idx], arr[hi] = arr[hi], arr[rand_idx]
    pivot = arr[hi]
    i = lo - 1
    for j in range(lo, hi):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[hi] = arr[hi], arr[i + 1]
    return i + 1


def dutch_national_flag(nums: List[int]) -> List[int]:
    """
    Sort array of 0s, 1s, 2s in one pass.
    O(n) time, O(1) space — 3-way partition.
    """
    lo, mid, hi = 0, 0, len(nums) - 1
    while mid <= hi:
        if nums[mid] == 0:
            nums[lo], nums[mid] = nums[mid], nums[lo]
            lo += 1; mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[hi] = nums[hi], nums[mid]
            hi -= 1
    return nums


# ════════════════════════════════════════════════════════════
# HEAP SORT — O(n log n) time, O(1) space
# ════════════════════════════════════════════════════════════

def heap_sort(arr: List[int]) -> List[int]:
    """
    In-place. Unstable. O(n log n) all cases. O(1) space.
    Build max-heap, then extract max repeatedly.
    """
    arr = arr[:]
    n = len(arr)

    def sift_down(i, size):
        while True:
            largest = i
            for child in [2*i+1, 2*i+2]:
                if child < size and arr[child] > arr[largest]:
                    largest = child
            if largest == i: break
            arr[i], arr[largest] = arr[largest], arr[i]
            i = largest

    # Build max-heap: O(n)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(i, n)

    # Extract elements: O(n log n)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        sift_down(0, i)

    return arr


# ════════════════════════════════════════════════════════════
# COUNTING / RADIX SORT — O(n+k) / O(d*(n+k))
# ════════════════════════════════════════════════════════════

def counting_sort(arr: List[int]) -> List[int]:
    """
    O(n + k) time where k = range of values.
    Only for non-negative integers.
    """
    if not arr: return arr
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1
    result = []
    for val, freq in enumerate(count):
        result.extend([val] * freq)
    return result


def radix_sort(arr: List[int]) -> List[int]:
    """
    O(d * (n + 10)) where d = number of digits.
    Stable sort using counting sort on each digit.
    """
    if not arr: return arr
    max_val = max(arr)
    exp = 1
    while max_val // exp > 0:
        arr = _counting_by_digit(arr, exp)
        exp *= 10
    return arr

def _counting_by_digit(arr: List[int], exp: int) -> List[int]:
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    for num in arr:
        count[(num // exp) % 10] += 1
    for i in range(1, 10):
        count[i] += count[i - 1]
    for i in range(n - 1, -1, -1):
        digit = (arr[i] // exp) % 10
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1
    return output


# ════════════════════════════════════════════════════════════
# BINARY SEARCH VARIATIONS
# ════════════════════════════════════════════════════════════

def binary_search(arr: List[int], target: int) -> int:
    """Standard binary search. O(log n)."""
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target: return mid
        elif arr[mid] < target: lo = mid + 1
        else: hi = mid - 1
    return -1

def search_rotated(arr: List[int], target: int) -> int:
    """
    Binary search in rotated sorted array.
    O(log n) time. Key: one half is always sorted.
    """
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target: return mid
        if arr[lo] <= arr[mid]:   # left half sorted
            if arr[lo] <= target < arr[mid]: hi = mid - 1
            else: lo = mid + 1
        else:                     # right half sorted
            if arr[mid] < target <= arr[hi]: lo = mid + 1
            else: hi = mid - 1
    return -1

def find_min_rotated(arr: List[int]) -> int:
    """Find minimum in rotated sorted array. O(log n)."""
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] > arr[hi]: lo = mid + 1
        else: hi = mid
    return arr[lo]

def search_range(arr: List[int], target: int) -> List[int]:
    """Find first and last position of target. O(log n)."""
    def find_bound(left_bias):
        lo, hi, bound = 0, len(arr) - 1, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if arr[mid] == target:
                bound = mid
                if left_bias: hi = mid - 1
                else: lo = mid + 1
            elif arr[mid] < target: lo = mid + 1
            else: hi = mid - 1
        return bound
    return [find_bound(True), find_bound(False)]

def binary_search_on_answer(arr: List[int], threshold: int) -> int:
    """
    Binary search on answer space (not array).
    Example: find minimum divisor such that sum of ceil(num/d) <= threshold.
    O(n log max_val) time.
    """
    lo, hi = 1, max(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum((num + mid - 1) // mid for num in arr) <= threshold:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_sorting():
    arr = [5, 3, 8, 1, 9, 2, 7, 4, 6]
    expected = sorted(arr)

    assert merge_sort(arr) == expected
    assert quick_sort(arr) == expected
    assert heap_sort(arr) == expected
    assert counting_sort(arr) == expected
    assert radix_sort(arr) == expected
    assert dutch_national_flag([2,0,2,1,1,0]) == [0,0,1,1,2,2]
    assert count_inversions([3,1,2]) == 2

    # Binary search
    sorted_arr = list(range(0, 20, 2))
    assert binary_search(sorted_arr, 8) == 4
    assert binary_search(sorted_arr, 7) == -1
    assert search_rotated([4,5,6,7,0,1,2], 0) == 4
    assert search_rotated([4,5,6,7,0,1,2], 3) == -1
    assert find_min_rotated([3,4,5,1,2]) == 1
    assert search_range([5,7,7,8,8,10], 8) == [3, 4]
    assert search_range([5,7,7,8,8,10], 6) == [-1, -1]
    assert binary_search_on_answer([1,2,5,9], 6) == 5

    print("✅ All sorting & searching tests passed!")


if __name__ == "__main__":
    test_sorting()

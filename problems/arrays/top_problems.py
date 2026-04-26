"""
arrays/top_problems.py — Top Array Interview Problems
Each problem: brute force → optimal, with complexity analysis
"""
from typing import List
from collections import defaultdict
import heapq


# ── P1: Two Sum ───────────────────────────────────────────────
def two_sum(nums: List[int], target: int) -> List[int]:
    """
    O(n) time, O(n) space.
    Hash map: for each num, check if (target - num) seen.
    """
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


# ── P2: Product of Array Except Self ─────────────────────────
def product_except_self(nums: List[int]) -> List[int]:
    """
    O(n) time, O(1) extra space (output array doesn't count).
    Left pass: result[i] = product of all elements left of i
    Right pass: multiply by product of all elements right of i
    """
    n = len(nums)
    result = [1] * n
    # Left products
    for i in range(1, n):
        result[i] = result[i-1] * nums[i-1]
    # Right products
    right = 1
    for i in range(n-1, -1, -1):
        result[i] *= right
        right *= nums[i]
    return result


# ── P3: Maximum Product Subarray ──────────────────────────────
def max_product_subarray(nums: List[int]) -> int:
    """
    O(n) time, O(1) space.
    Track both max and min (negative * negative = positive).
    """
    max_prod = min_prod = result = nums[0]
    for num in nums[1:]:
        candidates = (num, max_prod * num, min_prod * num)
        max_prod = max(candidates)
        min_prod = min(candidates)
        result = max(result, max_prod)
    return result


# ── P4: Find All Duplicates ───────────────────────────────────
def find_all_duplicates(nums: List[int]) -> List[int]:
    """
    O(n) time, O(1) space.
    Use index as hash: negate nums[abs(num)-1].
    If already negative → duplicate.
    """
    result = []
    for num in nums:
        idx = abs(num) - 1
        if nums[idx] < 0:
            result.append(abs(num))
        else:
            nums[idx] = -nums[idx]
    return result


# ── P5: Rotate Array ─────────────────────────────────────────
def rotate_array(nums: List[int], k: int) -> None:
    """
    O(n) time, O(1) space.
    Reverse trick: reverse all → reverse first k → reverse rest.
    """
    n = len(nums)
    k %= n
    def reverse(lo, hi):
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1; hi -= 1
    reverse(0, n-1)
    reverse(0, k-1)
    reverse(k, n-1)


# ── P6: Spiral Matrix ────────────────────────────────────────
def spiral_order(matrix: List[List[int]]) -> List[int]:
    """O(m*n) time, O(1) extra space."""
    result = []
    top, bottom, left, right = 0, len(matrix)-1, 0, len(matrix[0])-1
    while top <= bottom and left <= right:
        for c in range(left, right+1): result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom+1): result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left-1, -1): result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top-1, -1): result.append(matrix[r][left])
            left += 1
    return result


# ── P7: Set Matrix Zeroes ────────────────────────────────────
def set_zeroes(matrix: List[List[int]]) -> None:
    """
    O(m*n) time, O(1) space.
    Use first row/col as markers.
    """
    m, n = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][j] == 0 for j in range(n))
    first_col_zero = any(matrix[i][0] == 0 for i in range(m))

    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][j] == 0:
                matrix[i][0] = matrix[0][j] = 0

    for i in range(1, m):
        for j in range(1, n):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0

    if first_row_zero:
        for j in range(n): matrix[0][j] = 0
    if first_col_zero:
        for i in range(m): matrix[i][0] = 0


# ── P8: Subarray Sum Divisible by K ──────────────────────────
def subarray_sum_divisible_k(nums: List[int], k: int) -> int:
    """
    O(n) time. Count subarrays with sum divisible by k.
    Key: (prefix[j] - prefix[i]) % k == 0 ↔ prefix[j] % k == prefix[i] % k
    """
    count = 0
    prefix_mod = defaultdict(int)
    prefix_mod[0] = 1
    running = 0
    for num in nums:
        running = (running + num) % k
        count += prefix_mod[running]
        prefix_mod[running] += 1
    return count


# ── P9: Longest Consecutive Sequence ─────────────────────────
def longest_consecutive(nums: List[int]) -> int:
    """
    O(n) time, O(n) space.
    Only start counting from sequence start (num-1 not in set).
    """
    num_set = set(nums)
    max_len = 0
    for num in num_set:
        if num - 1 not in num_set:   # start of sequence
            length = 1
            while num + length in num_set:
                length += 1
            max_len = max(max_len, length)
    return max_len


# ── P10: 4Sum ────────────────────────────────────────────────
def four_sum(nums: List[int], target: int) -> List[List[int]]:
    """O(n³) time. Extend 3Sum with outer loop."""
    nums.sort()
    result = []
    n = len(nums)
    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i-1]: continue
        for j in range(i+1, n-2):
            if j > i+1 and nums[j] == nums[j-1]: continue
            lo, hi = j+1, n-1
            while lo < hi:
                s = nums[i] + nums[j] + nums[lo] + nums[hi]
                if s == target:
                    result.append([nums[i], nums[j], nums[lo], nums[hi]])
                    while lo < hi and nums[lo] == nums[lo+1]: lo += 1
                    while lo < hi and nums[hi] == nums[hi-1]: hi -= 1
                    lo += 1; hi -= 1
                elif s < target: lo += 1
                else: hi -= 1
    return result


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_array_problems():
    assert two_sum([2,7,11,15], 9) == [0,1]
    assert product_except_self([1,2,3,4]) == [24,12,8,6]
    assert max_product_subarray([2,3,-2,4]) == 6
    assert max_product_subarray([-2,0,-1]) == 0
    assert sorted(find_all_duplicates([4,3,2,7,8,2,3,1])) == [2,3]
    nums = [1,2,3,4,5,6,7]
    rotate_array(nums, 3)
    assert nums == [5,6,7,1,2,3,4]
    assert spiral_order([[1,2,3],[4,5,6],[7,8,9]]) == [1,2,3,6,9,8,7,4,5]
    assert longest_consecutive([100,4,200,1,3,2]) == 4
    assert subarray_sum_divisible_k([4,5,0,-2,-3,1], 5) == 7
    assert sorted([sorted(q) for q in four_sum([1,0,-1,0,-2,2], 0)]) == [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]

    print("✅ All array problem tests passed!")


if __name__ == "__main__":
    test_array_problems()

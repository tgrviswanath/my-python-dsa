"""
01_patterns.py — All Major Interview Patterns
Sliding Window, Two Pointers, Fast/Slow, Merge Intervals,
Binary Search on Answer, Backtracking, DP Patterns
"""
from typing import List
from collections import defaultdict
import bisect


# ════════════════════════════════════════════════════════════
# PATTERN 1: SLIDING WINDOW
# ════════════════════════════════════════════════════════════
# Fixed window: maintain sum/count as window slides
# Variable window: expand right, shrink left when invalid

def max_vowels_in_k_chars(s: str, k: int) -> int:
    """Fixed window: max vowels in any k-length substring."""
    vowels = set('aeiou')
    count = sum(1 for c in s[:k] if c in vowels)
    max_count = count
    for i in range(k, len(s)):
        count += (s[i] in vowels) - (s[i-k] in vowels)
        max_count = max(max_count, count)
    return max_count

def fruits_into_baskets(fruits: List[int]) -> int:
    """Variable window: longest subarray with at most 2 distinct values."""
    basket = defaultdict(int)
    left = max_len = 0
    for right, fruit in enumerate(fruits):
        basket[fruit] += 1
        while len(basket) > 2:
            basket[fruits[left]] -= 1
            if basket[fruits[left]] == 0:
                del basket[fruits[left]]
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len

def permutation_in_string(s1: str, s2: str) -> bool:
    """Check if any permutation of s1 is substring of s2."""
    if len(s1) > len(s2): return False
    need = defaultdict(int)
    for c in s1: need[c] += 1
    window = defaultdict(int)
    have = 0
    required = len(need)
    for i, c in enumerate(s2):
        window[c] += 1
        if c in need and window[c] == need[c]: have += 1
        if i >= len(s1):
            left_c = s2[i - len(s1)]
            if left_c in need and window[left_c] == need[left_c]: have -= 1
            window[left_c] -= 1
        if have == required: return True
    return False


# ════════════════════════════════════════════════════════════
# PATTERN 2: TWO POINTERS
# ════════════════════════════════════════════════════════════

def remove_duplicates_sorted(nums: List[int]) -> int:
    """Remove duplicates in-place. Return new length."""
    if not nums: return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1

def move_zeroes(nums: List[int]) -> None:
    """Move all zeros to end, maintain relative order."""
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1

def valid_palindrome_ii(s: str) -> bool:
    """Can become palindrome by removing at most one char."""
    def is_pal(lo, hi):
        while lo < hi:
            if s[lo] != s[hi]: return False
            lo += 1; hi -= 1
        return True
    lo, hi = 0, len(s) - 1
    while lo < hi:
        if s[lo] != s[hi]:
            return is_pal(lo+1, hi) or is_pal(lo, hi-1)
        lo += 1; hi -= 1
    return True


# ════════════════════════════════════════════════════════════
# PATTERN 3: FAST & SLOW POINTERS
# ════════════════════════════════════════════════════════════

def happy_number(n: int) -> bool:
    """Detect cycle in digit-square sequence."""
    def digit_square_sum(x):
        total = 0
        while x:
            x, d = divmod(x, 10)
            total += d * d
        return total
    slow = fast = n
    while True:
        slow = digit_square_sum(slow)
        fast = digit_square_sum(digit_square_sum(fast))
        if fast == 1: return True
        if slow == fast: return False

def find_duplicate(nums: List[int]) -> int:
    """
    Find duplicate in array [1..n] without modifying array.
    O(n) time, O(1) space — Floyd's cycle detection.
    Treat array as linked list: index → nums[index].
    """
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast: break
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


# ════════════════════════════════════════════════════════════
# PATTERN 4: MERGE INTERVALS
# ════════════════════════════════════════════════════════════

def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """Merge overlapping intervals. O(n log n)."""
    intervals.sort()
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

def insert_interval(intervals: List[List[int]], new: List[int]) -> List[List[int]]:
    """Insert and merge new interval. O(n)."""
    result = []
    i = 0
    while i < len(intervals) and intervals[i][1] < new[0]:
        result.append(intervals[i]); i += 1
    while i < len(intervals) and intervals[i][0] <= new[1]:
        new[0] = min(new[0], intervals[i][0])
        new[1] = max(new[1], intervals[i][1])
        i += 1
    result.append(new)
    result.extend(intervals[i:])
    return result

def min_meeting_rooms(intervals: List[List[int]]) -> int:
    """Minimum meeting rooms needed. O(n log n)."""
    import heapq
    intervals.sort()
    heap = []   # end times
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heapreplace(heap, end)
        else:
            heapq.heappush(heap, end)
    return len(heap)

def non_overlapping_intervals(intervals: List[List[int]]) -> int:
    """Min intervals to remove to make non-overlapping. O(n log n)."""
    intervals.sort(key=lambda x: x[1])   # sort by end time
    count = 0
    prev_end = float('-inf')
    for start, end in intervals:
        if start >= prev_end:
            prev_end = end
        else:
            count += 1
    return count


# ════════════════════════════════════════════════════════════
# PATTERN 5: BINARY SEARCH ON ANSWER
# ════════════════════════════════════════════════════════════

def koko_eating_bananas(piles: List[int], h: int) -> int:
    """Min eating speed to finish all piles in h hours."""
    def can_finish(speed):
        return sum((p + speed - 1) // speed for p in piles) <= h
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if can_finish(mid): hi = mid
        else: lo = mid + 1
    return lo

def min_days_to_make_bouquets(bloom: List[int], m: int, k: int) -> int:
    """Min days to make m bouquets of k adjacent flowers."""
    if m * k > len(bloom): return -1
    def can_make(day):
        bouquets = consecutive = 0
        for b in bloom:
            if b <= day:
                consecutive += 1
                if consecutive == k:
                    bouquets += 1; consecutive = 0
            else:
                consecutive = 0
        return bouquets >= m
    lo, hi = min(bloom), max(bloom)
    while lo < hi:
        mid = (lo + hi) // 2
        if can_make(mid): hi = mid
        else: lo = mid + 1
    return lo


# ════════════════════════════════════════════════════════════
# PATTERN 6: DP PATTERNS
# ════════════════════════════════════════════════════════════

def max_subarray(nums: List[int]) -> int:
    """Kadane's algorithm. O(n) time, O(1) space."""
    max_sum = cur_sum = nums[0]
    for num in nums[1:]:
        cur_sum = max(num, cur_sum + num)
        max_sum = max(max_sum, cur_sum)
    return max_sum

def buy_sell_stock(prices: List[int]) -> int:
    """Max profit from one transaction. O(n)."""
    min_price = float('inf')
    max_profit = 0
    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)
    return max_profit

def buy_sell_stock_ii(prices: List[int]) -> int:
    """Max profit from unlimited transactions. O(n)."""
    return sum(max(0, prices[i] - prices[i-1]) for i in range(1, len(prices)))

def buy_sell_stock_cooldown(prices: List[int]) -> int:
    """Max profit with 1-day cooldown after sell. O(n)."""
    hold = float('-inf')
    sold = rest = 0
    for price in prices:
        prev_sold = sold
        sold = hold + price
        hold = max(hold, rest - price)
        rest = max(rest, prev_sold)
    return max(sold, rest)

def jump_game(nums: List[int]) -> bool:
    """Can reach last index? Greedy O(n)."""
    max_reach = 0
    for i, jump in enumerate(nums):
        if i > max_reach: return False
        max_reach = max(max_reach, i + jump)
    return True

def jump_game_ii(nums: List[int]) -> int:
    """Min jumps to reach last index. Greedy O(n)."""
    jumps = cur_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == cur_end:
            jumps += 1
            cur_end = farthest
    return jumps


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_patterns():
    # Sliding window
    assert max_vowels_in_k_chars("abciiidef", 3) == 3
    assert fruits_into_baskets([1,2,1,2,3]) == 4
    assert permutation_in_string("ab", "eidbaooo") == True

    # Two pointers
    nums = [1,1,2,3,3,4]
    assert remove_duplicates_sorted(nums) == 4
    assert valid_palindrome_ii("abca") == True

    # Fast & slow
    assert happy_number(19) == True
    assert happy_number(2) == False
    assert find_duplicate([1,3,4,2,2]) == 2

    # Merge intervals
    assert merge_intervals([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    assert insert_interval([[1,3],[6,9]], [2,5]) == [[1,5],[6,9]]
    assert min_meeting_rooms([[0,30],[5,10],[15,20]]) == 2
    assert non_overlapping_intervals([[1,2],[2,3],[3,4],[1,3]]) == 1

    # Binary search on answer
    assert koko_eating_bananas([3,6,7,11], 8) == 4
    assert min_days_to_make_bouquets([1,10,3,10,2], 3, 1) == 3

    # DP patterns
    assert max_subarray([-2,1,-3,4,-1,2,1,-5,4]) == 6
    assert buy_sell_stock([7,1,5,3,6,4]) == 5
    assert buy_sell_stock_ii([7,1,5,3,6,4]) == 7
    assert jump_game([2,3,1,1,4]) == True
    assert jump_game([3,2,1,0,4]) == False
    assert jump_game_ii([2,3,1,1,4]) == 2

    print("✅ All pattern tests passed!")


if __name__ == "__main__":
    test_patterns()

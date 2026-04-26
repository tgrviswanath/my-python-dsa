"""
06_heaps.py — Heaps, Priority Queues, Top-K Problems
Covers: min/max heap, k largest, merge k sorted, median stream
"""
import heapq
from typing import List, Optional
from collections import defaultdict


# ════════════════════════════════════════════════════════════
# HEAP FUNDAMENTALS
# ════════════════════════════════════════════════════════════
# Python's heapq is a MIN-heap.
# For MAX-heap: negate values (-val).
# heappush: O(log n), heappop: O(log n), heapify: O(n)

def kth_largest(nums: List[int], k: int) -> int:
    """
    Kth largest element.
    Approach 1: Sort — O(n log n)
    Approach 2: Min-heap of size k — O(n log k) ← optimal
    Approach 3: QuickSelect — O(n) average
    """
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def kth_largest_quickselect(nums: List[int], k: int) -> int:
    """
    QuickSelect: O(n) average, O(n²) worst.
    Partition around pivot, recurse on relevant side.
    """
    k = len(nums) - k   # kth largest = (n-k)th smallest

    def quickselect(lo, hi):
        pivot = nums[hi]
        p = lo
        for i in range(lo, hi):
            if nums[i] <= pivot:
                nums[i], nums[p] = nums[p], nums[i]
                p += 1
        nums[p], nums[hi] = nums[hi], nums[p]
        if p == k: return nums[p]
        elif p < k: return quickselect(p + 1, hi)
        else: return quickselect(lo, p - 1)

    return quickselect(0, len(nums) - 1)


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """
    Top k frequent elements.
    O(n log k) time using min-heap.
    """
    freq = defaultdict(int)
    for num in nums:
        freq[num] += 1
    return [num for num, _ in heapq.nlargest(k, freq.items(), key=lambda x: x[1])]


def merge_k_sorted_lists(lists: List[List[int]]) -> List[int]:
    """
    Merge k sorted arrays. O(n log k) time.
    Push (val, list_idx, element_idx) into min-heap.
    """
    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))
    result = []
    while heap:
        val, i, j = heapq.heappop(heap)
        result.append(val)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return result


def k_closest_points(points: List[List[int]], k: int) -> List[List[int]]:
    """
    K closest points to origin. O(n log k) time.
    Use max-heap of size k (negate distance).
    """
    heap = []
    for x, y in points:
        dist = -(x*x + y*y)
        heapq.heappush(heap, (dist, x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]


def task_scheduler(tasks: List[str], n: int) -> int:
    """
    Minimum intervals to finish tasks with cooldown n.
    O(t log t) time. Greedy: always pick most frequent available task.
    """
    freq = defaultdict(int)
    for t in tasks:
        freq[t] += 1
    heap = [-f for f in freq.values()]
    heapq.heapify(heap)
    time = 0
    while heap:
        cycle = []
        for _ in range(n + 1):
            if heap:
                cycle.append(heapq.heappop(heap))
        for f in cycle:
            if f + 1 < 0:
                heapq.heappush(heap, f + 1)
        time += n + 1 if heap else len(cycle)
    return time


# ════════════════════════════════════════════════════════════
# MEDIAN FROM DATA STREAM
# ════════════════════════════════════════════════════════════

class MedianFinder:
    """
    Find median from a stream of numbers.
    O(log n) add, O(1) find_median.
    Two heaps: max-heap (lower half) + min-heap (upper half).
    Invariant: len(lower) == len(upper) or len(lower) == len(upper) + 1
    """
    def __init__(self):
        self.lower = []   # max-heap (negated)
        self.upper = []   # min-heap

    def add_num(self, num: int) -> None:
        heapq.heappush(self.lower, -num)
        # Balance: lower's max must be <= upper's min
        if self.upper and -self.lower[0] > self.upper[0]:
            heapq.heappush(self.upper, -heapq.heappop(self.lower))
        # Size balance
        if len(self.lower) > len(self.upper) + 1:
            heapq.heappush(self.upper, -heapq.heappop(self.lower))
        elif len(self.upper) > len(self.lower):
            heapq.heappush(self.lower, -heapq.heappop(self.upper))

    def find_median(self) -> float:
        if len(self.lower) > len(self.upper):
            return float(-self.lower[0])
        return (-self.lower[0] + self.upper[0]) / 2.0


# ════════════════════════════════════════════════════════════
# CUSTOM HEAP IMPLEMENTATION
# ════════════════════════════════════════════════════════════

class MinHeap:
    """
    Manual min-heap implementation for interview understanding.
    """
    def __init__(self):
        self.heap = []

    def push(self, val: int):
        self.heap.append(val)
        self._sift_up(len(self.heap) - 1)

    def pop(self) -> int:
        if len(self.heap) == 1:
            return self.heap.pop()
        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return root

    def peek(self) -> int:
        return self.heap[0]

    def _sift_up(self, i: int):
        while i > 0:
            parent = (i - 1) // 2
            if self.heap[parent] > self.heap[i]:
                self.heap[parent], self.heap[i] = self.heap[i], self.heap[parent]
                i = parent
            else:
                break

    def _sift_down(self, i: int):
        n = len(self.heap)
        while True:
            smallest = i
            for child in [2*i+1, 2*i+2]:
                if child < n and self.heap[child] < self.heap[smallest]:
                    smallest = child
            if smallest == i: break
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            i = smallest


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_heaps():
    assert kth_largest([3,2,1,5,6,4], 2) == 5
    assert kth_largest([3,2,3,1,2,4,5,5,6], 4) == 4
    assert kth_largest_quickselect([3,2,1,5,6,4], 2) == 5

    assert sorted(top_k_frequent([1,1,1,2,2,3], 2)) == [1, 2]

    assert merge_k_sorted_lists([[1,4,5],[1,3,4],[2,6]]) == [1,1,2,3,4,4,5,6]

    assert task_scheduler(["A","A","A","B","B","B"], 2) == 8

    mf = MedianFinder()
    mf.add_num(1); mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0

    mh = MinHeap()
    for v in [5, 3, 1, 4, 2]:
        mh.push(v)
    assert [mh.pop() for _ in range(5)] == [1, 2, 3, 4, 5]

    print("✅ All heap tests passed!")


if __name__ == "__main__":
    test_heaps()

"""
04_greedy.py — Greedy Algorithms
Covers: activity selection, interval scheduling, Huffman, task scheduler,
        gas station, candy, partition labels
"""
from typing import List
import heapq
from collections import Counter


# ════════════════════════════════════════════════════════════
# GREEDY FUNDAMENTALS
# ════════════════════════════════════════════════════════════
# Greedy: make the locally optimal choice at each step.
# Works when: greedy choice property + optimal substructure.
# Proof technique: exchange argument (show swapping any choice
# with the greedy choice doesn't improve the solution).


# ── Activity Selection / Interval Scheduling ─────────────────
def max_non_overlapping_activities(intervals: List[List[int]]) -> int:
    """
    Maximum number of non-overlapping intervals.
    Greedy: always pick the activity that ends earliest.
    O(n log n) time.
    """
    intervals.sort(key=lambda x: x[1])   # sort by end time
    count = 0
    last_end = float('-inf')
    for start, end in intervals:
        if start >= last_end:
            count += 1
            last_end = end
    return count


def min_arrows_burst_balloons(points: List[List[int]]) -> int:
    """
    Minimum arrows to burst all balloons (overlapping intervals).
    Greedy: shoot at the end of the first balloon, bursts all overlapping.
    O(n log n) time.
    """
    points.sort(key=lambda x: x[1])
    arrows = 0
    arrow_pos = float('-inf')
    for start, end in points:
        if start > arrow_pos:
            arrows += 1
            arrow_pos = end
    return arrows


# ── Gas Station ───────────────────────────────────────────────
def can_complete_circuit(gas: List[int], cost: List[int]) -> int:
    """
    Find starting gas station to complete circular route.
    O(n) time, O(1) space.
    Key insight: if total gas >= total cost, a solution exists.
    Start from the station after the last deficit.
    """
    if sum(gas) < sum(cost):
        return -1
    tank = start = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start


# ── Candy Distribution ────────────────────────────────────────
def candy(ratings: List[int]) -> int:
    """
    Minimum candies: each child gets ≥1, higher rating than neighbor → more candy.
    O(n) time, O(n) space. Two-pass greedy.
    """
    n = len(ratings)
    candies = [1] * n
    # Left to right: if rating[i] > rating[i-1], give one more
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1
    # Right to left: if rating[i] > rating[i+1], ensure more candies
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)
    return sum(candies)


# ── Partition Labels ──────────────────────────────────────────
def partition_labels(s: str) -> List[int]:
    """
    Partition string so each letter appears in at most one part.
    Greedy: extend current partition to last occurrence of each char seen.
    O(n) time, O(1) space (26 chars).
    """
    last = {ch: i for i, ch in enumerate(s)}
    result = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            result.append(end - start + 1)
            start = i + 1
    return result


# ── Task Scheduler ────────────────────────────────────────────
def task_scheduler(tasks: List[str], n: int) -> int:
    """
    Minimum intervals to finish tasks with cooldown n.
    O(t) time. Greedy: always execute most frequent available task.
    """
    freq = Counter(tasks)
    max_freq = max(freq.values())
    max_count = sum(1 for f in freq.values() if f == max_freq)
    # Minimum slots = (max_freq - 1) * (n + 1) + max_count
    # But if tasks fill all slots, answer = len(tasks)
    return max(len(tasks), (max_freq - 1) * (n + 1) + max_count)


# ── Jump Game (Greedy) ────────────────────────────────────────
def jump_game(nums: List[int]) -> bool:
    """O(n) time, O(1) space. Track max reachable index."""
    max_reach = 0
    for i, jump in enumerate(nums):
        if i > max_reach: return False
        max_reach = max(max_reach, i + jump)
    return True


def min_jumps(nums: List[int]) -> int:
    """
    Minimum jumps to reach last index.
    O(n) time. Greedy: at each step, jump to the position
    that allows reaching farthest next.
    """
    jumps = cur_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == cur_end:
            jumps += 1
            cur_end = farthest
    return jumps


# ── Assign Cookies ────────────────────────────────────────────
def find_content_children(greed: List[int], size: List[int]) -> int:
    """
    Max children satisfied. Greedy: match smallest sufficient cookie to least greedy child.
    O(n log n) time.
    """
    greed.sort()
    size.sort()
    child = cookie = 0
    while child < len(greed) and cookie < len(size):
        if size[cookie] >= greed[child]:
            child += 1
        cookie += 1
    return child


# ── Reorganize String ─────────────────────────────────────────
def reorganize_string(s: str) -> str:
    """
    Rearrange so no two adjacent chars are same.
    Greedy: always place most frequent remaining char.
    O(n log k) time where k = distinct chars.
    """
    freq = Counter(s)
    heap = [(-count, char) for char, count in freq.items()]
    heapq.heapify(heap)
    result = []
    prev_count, prev_char = 0, ''
    while heap:
        count, char = heapq.heappop(heap)
        result.append(char)
        if prev_count < 0:
            heapq.heappush(heap, (prev_count, prev_char))
        prev_count, prev_char = count + 1, char
    result = ''.join(result)
    return result if len(result) == len(s) else ""


# ── Minimum Number of Platforms ──────────────────────────────
def min_platforms(arrivals: List[int], departures: List[int]) -> int:
    """
    Minimum train platforms needed.
    O(n log n). Sort both arrays, use two pointers.
    """
    arrivals.sort()
    departures.sort()
    platforms = max_platforms = 0
    i = j = 0
    while i < len(arrivals):
        if arrivals[i] <= departures[j]:
            platforms += 1
            i += 1
        else:
            platforms -= 1
            j += 1
        max_platforms = max(max_platforms, platforms)
    return max_platforms


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_greedy():
    assert max_non_overlapping_activities([[1,2],[2,3],[3,4],[1,3]]) == 3
    assert min_arrows_burst_balloons([[10,16],[2,8],[1,6],[7,12]]) == 2
    assert can_complete_circuit([1,2,3,4,5],[3,4,5,1,2]) == 3
    assert can_complete_circuit([2,3,4],[3,4,3]) == -1
    assert candy([1,0,2]) == 5
    assert candy([1,2,2]) == 4
    assert partition_labels("ababcbacadefegdehijhklij") == [9,7,8]
    assert task_scheduler(["A","A","A","B","B","B"], 2) == 8
    assert task_scheduler(["A","A","A","B","B","B"], 0) == 6
    assert jump_game([2,3,1,1,4]) == True
    assert jump_game([3,2,1,0,4]) == False
    assert min_jumps([2,3,1,1,4]) == 2
    assert find_content_children([1,2,3],[1,1]) == 1
    assert reorganize_string("aab") == "aba"
    assert reorganize_string("aaab") == ""

    print("✅ All greedy tests passed!")


if __name__ == "__main__":
    test_greedy()

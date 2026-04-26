"""
mock_interviews/session_01.py — FAANG-Style Mock Interview Session 1
Time: 45 minutes | Difficulty: Medium-Hard | Focus: Arrays + DP

Instructions:
- Read problem carefully (2 min)
- Clarify constraints (1 min)
- Plan approach out loud (3 min)
- Code solution (15-20 min)
- Test with examples (3 min)
- Analyze complexity (2 min)
"""
from typing import List
from collections import defaultdict
import heapq


# ════════════════════════════════════════════════════════════
# PROBLEM 1 (15 min) — Medium
# ════════════════════════════════════════════════════════════
"""
PROBLEM: Minimum Size Subarray Sum
Given array of positive integers and target s,
find minimum length subarray with sum >= s.
Return 0 if no such subarray exists.

Example: nums=[2,3,1,2,4,3], s=7 → 2 (subarray [4,3])

CLARIFICATIONS TO ASK:
- Are all numbers positive? (yes, simplifies sliding window)
- Can array be empty? (return 0)
- Integer overflow? (use Python, no issue)

APPROACH:
1. Brute: O(n²) — check all subarrays
2. Optimal: O(n) — sliding window (works because all positive)
"""

def min_subarray_len(target: int, nums: List[int]) -> int:
    left = window_sum = 0
    min_len = float('inf')
    for right in range(len(nums)):
        window_sum += nums[right]
        while window_sum >= target:
            min_len = min(min_len, right - left + 1)
            window_sum -= nums[left]
            left += 1
    return min_len if min_len != float('inf') else 0


# ════════════════════════════════════════════════════════════
# PROBLEM 2 (20 min) — Hard
# ════════════════════════════════════════════════════════════
"""
PROBLEM: Largest Rectangle in Histogram
Given array of bar heights, find largest rectangle area.

Example: heights=[2,1,5,6,2,3] → 10

CLARIFICATIONS:
- Can heights be 0? (yes)
- All non-negative? (yes)

APPROACH:
1. Brute: O(n²) — for each bar, expand left/right
2. Optimal: O(n) — monotonic increasing stack
   For each bar, when we see a shorter bar, pop and calculate area.
   Width = current_index - stack_top - 1
"""

def largest_rectangle(heights: List[int]) -> int:
    stack = []
    max_area = 0
    heights = heights + [0]
    for i, h in enumerate(heights):
        start = i
        while stack and heights[stack[-1]] > h:
            idx = stack.pop()
            width = i - (stack[-1] + 1 if stack else 0)
            max_area = max(max_area, heights[idx] * width)
            start = idx
        stack.append(start)
    return max_area


# ════════════════════════════════════════════════════════════
# PROBLEM 3 (10 min) — Medium
# ════════════════════════════════════════════════════════════
"""
PROBLEM: Jump Game III
Given array, start at index 'start'. Can jump to i+arr[i] or i-arr[i].
Can you reach any index with value 0?

Example: arr=[4,2,3,0,3,1,2], start=5 → True

APPROACH: BFS/DFS from start, track visited
"""

def can_reach_zero(arr: List[int], start: int) -> bool:
    visited = set()
    stack = [start]
    while stack:
        i = stack.pop()
        if i < 0 or i >= len(arr) or i in visited:
            continue
        if arr[i] == 0:
            return True
        visited.add(i)
        stack.append(i + arr[i])
        stack.append(i - arr[i])
    return False


# ════════════════════════════════════════════════════════════
# MOCK SESSION 2 — Graph + Tree Focus
# ════════════════════════════════════════════════════════════
"""
PROBLEM: Pacific Atlantic Water Flow
m×n grid of heights. Water flows to adjacent cells with <= height.
Find cells that can flow to BOTH Pacific (top/left) and Atlantic (bottom/right).

APPROACH:
- BFS from Pacific borders inward
- BFS from Atlantic borders inward
- Return intersection
"""

def pacific_atlantic(heights: List[List[int]]) -> List[List[int]]:
    from collections import deque
    if not heights: return []
    m, n = len(heights), len(heights[0])

    def bfs(starts):
        visited = set(starts)
        queue = deque(starts)
        while queue:
            r, c = queue.popleft()
            for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                nr, nc = r+dr, c+dc
                if 0<=nr<m and 0<=nc<n and (nr,nc) not in visited and heights[nr][nc] >= heights[r][c]:
                    visited.add((nr,nc))
                    queue.append((nr,nc))
        return visited

    pacific_starts = [(0,c) for c in range(n)] + [(r,0) for r in range(m)]
    atlantic_starts = [(m-1,c) for c in range(n)] + [(r,n-1) for r in range(m)]

    pacific = bfs(pacific_starts)
    atlantic = bfs(atlantic_starts)
    return [[r,c] for r,c in pacific & atlantic]


# ════════════════════════════════════════════════════════════
# COMMUNICATION TIPS (Read before each session)
# ════════════════════════════════════════════════════════════
COMMUNICATION_TIPS = """
🗣️ INTERVIEW COMMUNICATION FRAMEWORK (UMPIRE)

U — Understand
  - Restate the problem in your own words
  - Ask about edge cases: empty input, single element, negatives, duplicates
  - Confirm input/output types and constraints

M — Match
  - Identify the pattern: sliding window? DP? graph traversal?
  - "This looks like a [pattern] problem because..."

P — Plan
  - Describe your approach BEFORE coding
  - State time/space complexity upfront
  - "I'll use a hash map to get O(n) instead of O(n²)"

I — Implement
  - Write clean, readable code
  - Name variables meaningfully
  - Talk through what you're doing

R — Review
  - Trace through your example manually
  - Check edge cases: empty, single element, all same values

E — Evaluate
  - State final time and space complexity
  - Mention possible optimizations
  - "This could be improved by..."

⚠️ COMMON MISTAKES TO AVOID:
  - Jumping to code without planning
  - Silent coding (always narrate)
  - Forgetting edge cases
  - Not testing your solution
  - Giving up without asking for hints
"""


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_mock_session():
    assert min_subarray_len(7, [2,3,1,2,4,3]) == 2
    assert min_subarray_len(4, [1,4,4]) == 1
    assert min_subarray_len(11, [1,1,1,1,1,1,1,1]) == 0

    assert largest_rectangle([2,1,5,6,2,3]) == 10
    assert largest_rectangle([2,4]) == 4

    assert can_reach_zero([4,2,3,0,3,1,2], 5) == True
    assert can_reach_zero([3,0,2,1,2], 2) == False

    result = pacific_atlantic([[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]])
    assert [0,4] in result and [1,3] in result

    print("✅ All mock interview tests passed!")
    print(COMMUNICATION_TIPS)


if __name__ == "__main__":
    test_mock_session()

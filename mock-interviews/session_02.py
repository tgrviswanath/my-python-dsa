"""
mock_interviews/session_02.py — FAANG-Style Mock Interview Session 2
Time: 45 minutes | Difficulty: Medium-Hard | Focus: Trees + DP
"""
from typing import Optional, List
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right


# ════════════════════════════════════════════════════════════
# PROBLEM 1 (15 min) — Medium
# ════════════════════════════════════════════════════════════
"""
PROBLEM: Kth Smallest Element in a BST
Given BST root and integer k, return the kth smallest value.

Example: root=[3,1,4,null,2], k=1 → 1

CLARIFICATIONS:
- Is k always valid (1 <= k <= n)? Yes
- Can tree be empty? No, k is valid

APPROACH:
1. Inorder traversal gives sorted order → return kth element
2. Iterative inorder with early exit → O(k) time, O(h) space
"""
def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    stack, cur, count = [], root, 0
    while cur or stack:
        while cur: stack.append(cur); cur = cur.left
        cur = stack.pop(); count += 1
        if count == k: return cur.val
        cur = cur.right
    return -1


# ════════════════════════════════════════════════════════════
# PROBLEM 2 (20 min) — Hard
# ════════════════════════════════════════════════════════════
"""
PROBLEM: House Robber III (Tree DP)
Rob houses on a binary tree. Cannot rob directly connected nodes.
Return maximum amount you can rob.

Example: root=[3,2,3,null,3,null,1] → 7 (rob 3+3+1)

CLARIFICATIONS:
- Can values be negative? Assume non-negative
- What if tree is empty? Return 0

APPROACH:
DP on tree: for each node, return (rob_this, skip_this)
  rob_this  = node.val + skip_left + skip_right
  skip_this = max(rob_left, skip_left) + max(rob_right, skip_right)
O(n) time, O(h) space
"""
def rob_tree(root: Optional[TreeNode]) -> int:
    def dp(node):
        if not node: return (0, 0)   # (rob, skip)
        l_rob, l_skip = dp(node.left)
        r_rob, r_skip = dp(node.right)
        rob = node.val + l_skip + r_skip
        skip = max(l_rob, l_skip) + max(r_rob, r_skip)
        return (rob, skip)
    return max(dp(root))


# ════════════════════════════════════════════════════════════
# PROBLEM 3 (10 min) — Medium
# ════════════════════════════════════════════════════════════
"""
PROBLEM: Unique Paths II (with obstacles)
m×n grid with obstacles (1=obstacle, 0=free). Count paths top-left to bottom-right.

Example: [[0,0,0],[0,1,0],[0,0,0]] → 2

APPROACH: DP — dp[i][j] = paths to reach (i,j), 0 if obstacle
"""
def unique_paths_with_obstacles(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    if grid[0][0] == 1 or grid[m-1][n-1] == 1: return 0
    dp = [0] * n
    dp[0] = 1
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                dp[j] = 0
            elif j > 0:
                dp[j] += dp[j-1]
    return dp[n-1]


# ════════════════════════════════════════════════════════════
# BONUS: Behavioral Questions
# ════════════════════════════════════════════════════════════
BEHAVIORAL_TIPS = """
🎯 BEHAVIORAL INTERVIEW FRAMEWORK (STAR)

S — Situation: Set the context briefly
T — Task: What was your responsibility?
A — Action: What did YOU specifically do? (use "I", not "we")
R — Result: Quantify the outcome

COMMON QUESTIONS & ANGLES:
1. "Tell me about a challenging technical problem"
   → Pick a real problem, explain your debugging process, show growth

2. "Describe a time you disagreed with your team"
   → Show you can advocate for your view AND accept others' decisions

3. "How do you handle tight deadlines?"
   → Prioritization, communication, trade-offs

4. "Tell me about a failure"
   → Own it, explain what you learned, show you applied the lesson

5. "Why do you want to work here?"
   → Research the company, connect to your career goals

⚠️ AVOID:
- Vague answers ("we did X") — be specific about YOUR contribution
- Negative talk about previous employers
- Answers without a clear result/outcome
"""


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def make(vals):
    if not vals: return None
    root = TreeNode(vals[0]); q = deque([root]); i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i]); q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i]); q.append(node.right)
        i += 1
    return root

def test_session_02():
    assert kth_smallest(make([3,1,4,None,2]), 1) == 1
    assert kth_smallest(make([5,3,6,2,4,None,None,1]), 3) == 3
    assert rob_tree(make([3,2,3,None,3,None,1])) == 7
    assert rob_tree(make([3,4,5,1,3,None,1])) == 9
    assert unique_paths_with_obstacles([[0,0,0],[0,1,0],[0,0,0]]) == 2
    assert unique_paths_with_obstacles([[0,1],[0,0]]) == 1

    print("✅ Session 02 tests passed!")
    print(BEHAVIORAL_TIPS)


if __name__ == "__main__":
    test_session_02()

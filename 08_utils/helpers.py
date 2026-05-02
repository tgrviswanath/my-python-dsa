"""
utils/helpers.py — Common DSA Helper Functions & Templates
Input/output helpers, timing, debugging, test utilities
"""
from typing import List, Optional, Any
import time
import sys
from collections import deque


# ════════════════════════════════════════════════════════════
# TREE UTILITIES
# ════════════════════════════════════════════════════════════

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

def list_to_tree(vals: list) -> Optional[TreeNode]:
    """Build tree from level-order list."""
    if not vals or vals[0] is None: return None
    root = TreeNode(vals[0])
    queue = deque([root])
    i = 1
    while queue and i < len(vals):
        node = queue.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i]); queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i]); queue.append(node.right)
        i += 1
    return root

def tree_to_list(root: Optional[TreeNode]) -> list:
    """Convert tree to level-order list."""
    if not root: return []
    result, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left); queue.append(node.right)
        else:
            result.append(None)
    while result and result[-1] is None:
        result.pop()
    return result

def print_tree(root: Optional[TreeNode], level=0, prefix="Root: "):
    """Pretty print binary tree."""
    if root:
        print(" " * (level * 4) + prefix + str(root.val))
        if root.left or root.right:
            if root.left: print_tree(root.left, level+1, "L--- ")
            else: print(" " * ((level+1)*4) + "L--- None")
            if root.right: print_tree(root.right, level+1, "R--- ")
            else: print(" " * ((level+1)*4) + "R--- None")


# ════════════════════════════════════════════════════════════
# LINKED LIST UTILITIES
# ════════════════════════════════════════════════════════════

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val; self.next = next

def list_to_linked(vals: list) -> Optional[ListNode]:
    dummy = ListNode(0)
    cur = dummy
    for v in vals:
        cur.next = ListNode(v); cur = cur.next
    return dummy.next

def linked_to_list(head: Optional[ListNode]) -> list:
    result = []
    while head:
        result.append(head.val); head = head.next
    return result


# ════════════════════════════════════════════════════════════
# TIMING & BENCHMARKING
# ════════════════════════════════════════════════════════════

def benchmark(func, *args, runs=5):
    """Run function multiple times and report avg time."""
    times = []
    for _ in range(runs):
        start = time.perf_counter()
        result = func(*args)
        times.append(time.perf_counter() - start)
    avg = sum(times) / runs
    print(f"{func.__name__}: avg={avg*1000:.3f}ms over {runs} runs")
    return result

def compare_solutions(solutions: list, *args):
    """Compare multiple solutions for correctness and speed."""
    results = []
    for func in solutions:
        start = time.perf_counter()
        result = func(*args)
        elapsed = time.perf_counter() - start
        results.append((func.__name__, result, elapsed))
        print(f"{func.__name__:30s} → {result!r:20} ({elapsed*1000:.3f}ms)")
    # Verify all give same result
    if len({str(r[1]) for r in results}) == 1:
        print("✅ All solutions agree")
    else:
        print("❌ Solutions disagree!")
    return results


# ════════════════════════════════════════════════════════════
# DEBUGGING UTILITIES
# ════════════════════════════════════════════════════════════

def trace(func):
    """Decorator to trace recursive calls."""
    depth = [0]
    def wrapper(*args, **kwargs):
        indent = "  " * depth[0]
        print(f"{indent}→ {func.__name__}({', '.join(map(str, args))})")
        depth[0] += 1
        result = func(*args, **kwargs)
        depth[0] -= 1
        print(f"{indent}← {func.__name__} = {result}")
        return result
    return wrapper

def memoize(func):
    """Simple memoization decorator."""
    cache = {}
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper


# ════════════════════════════════════════════════════════════
# GRAPH UTILITIES
# ════════════════════════════════════════════════════════════

def build_graph(n: int, edges: list, directed=False) -> dict:
    from collections import defaultdict
    g = defaultdict(list)
    for u, v in edges:
        g[u].append(v)
        if not directed: g[v].append(u)
    return g

def print_graph(graph: dict):
    for node in sorted(graph):
        print(f"{node}: {sorted(graph[node])}")


# ════════════════════════════════════════════════════════════
# SOLUTION TEMPLATE
# ════════════════════════════════════════════════════════════

SOLUTION_TEMPLATE = '''
"""
Problem: [PROBLEM NAME]
Difficulty: Easy / Medium / Hard
Topics: [Array, DP, Graph, etc.]
Link: [LeetCode URL]

Example:
  Input:  
  Output: 
  
Constraints:
  - 
  
Approach:
  Brute Force: O(?) time, O(?) space
  Optimal:     O(?) time, O(?) space
  
Key Insight:
  
"""
from typing import List


class Solution:
    def solve(self, ...) -> ...:
        # Step 1: 
        # Step 2: 
        # Step 3: 
        pass


# ── Tests ─────────────────────────────────────────────────────
def test():
    s = Solution()
    # Basic case
    assert s.solve(...) == ...
    # Edge cases
    assert s.solve([]) == ...
    assert s.solve([1]) == ...
    print("✅ All tests passed!")


if __name__ == "__main__":
    test()
'''


# ════════════════════════════════════════════════════════════
# COMPLEXITY CHEAT SHEET
# ════════════════════════════════════════════════════════════

COMPLEXITY_CHEATSHEET = """
╔══════════════════════════════════════════════════════════╗
║              COMPLEXITY CHEAT SHEET                      ║
╠══════════════════════════════════════════════════════════╣
║ Data Structure    │ Access │ Search │ Insert │ Delete    ║
║ Array             │  O(1)  │  O(n)  │  O(n)  │  O(n)    ║
║ Linked List       │  O(n)  │  O(n)  │  O(1)  │  O(1)    ║
║ Hash Map          │  O(1)  │  O(1)  │  O(1)  │  O(1)    ║
║ BST (balanced)    │  O(lgn)│  O(lgn)│  O(lgn)│  O(lgn)  ║
║ Heap              │  O(1)  │  O(n)  │  O(lgn)│  O(lgn)  ║
╠══════════════════════════════════════════════════════════╣
║ Algorithm         │  Best  │  Avg   │  Worst │  Space   ║
║ Merge Sort        │ O(nlgn)│ O(nlgn)│ O(nlgn)│  O(n)    ║
║ Quick Sort        │ O(nlgn)│ O(nlgn)│  O(n²) │  O(lgn)  ║
║ Heap Sort         │ O(nlgn)│ O(nlgn)│ O(nlgn)│  O(1)    ║
║ Binary Search     │  O(1)  │ O(lgn) │ O(lgn) │  O(1)    ║
║ BFS/DFS           │        │ O(V+E) │ O(V+E) │  O(V)    ║
║ Dijkstra          │        │O((V+E)lgV)      │  O(V)    ║
╚══════════════════════════════════════════════════════════╝
"""

if __name__ == "__main__":
    print(COMPLEXITY_CHEATSHEET)
    print(SOLUTION_TEMPLATE)

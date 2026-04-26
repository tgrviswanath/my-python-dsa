"""
problems/trees/top_problems.py
Difficulty-labeled tree interview problems
"""
from typing import Optional, List
from collections import deque, defaultdict


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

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


# ── EASY ──────────────────────────────────────────────────────

# E1: Maximum Depth of Binary Tree
def max_depth(root: Optional[TreeNode]) -> int:
    """O(n) time, O(h) space."""
    if not root: return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

# E2: Symmetric Tree
def is_symmetric(root: Optional[TreeNode]) -> bool:
    """O(n) time. Mirror check."""
    def mirror(l, r):
        if not l and not r: return True
        if not l or not r: return False
        return l.val == r.val and mirror(l.left, r.right) and mirror(l.right, r.left)
    return mirror(root.left, root.right) if root else True

# E3: Path Sum (root to leaf)
def has_path_sum(root: Optional[TreeNode], target: int) -> bool:
    """O(n) time."""
    if not root: return False
    if not root.left and not root.right: return root.val == target
    return has_path_sum(root.left, target - root.val) or \
           has_path_sum(root.right, target - root.val)

# E4: Invert Binary Tree
def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """O(n) time."""
    if not root: return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root

# E5: Same Tree
def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """O(n) time."""
    if not p and not q: return True
    if not p or not q or p.val != q.val: return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


# ── MEDIUM ────────────────────────────────────────────────────

# M1: Binary Tree Level Order Traversal
def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """O(n) time, O(n) space."""
    if not root: return []
    result, queue = [], deque([root])
    while queue:
        level = [queue.popleft() for _ in range(len(queue))]
        result.append([n.val for n in level])
        for node in level:
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
    return result

# M2: Construct Binary Tree from Preorder and Inorder
def build_tree(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    """O(n) time with hash map."""
    idx_map = {val: i for i, val in enumerate(inorder)}
    def build(pre_start, in_start, in_end):
        if pre_start >= len(preorder) or in_start > in_end: return None
        root_val = preorder[pre_start]
        root = TreeNode(root_val)
        mid = idx_map[root_val]
        left_size = mid - in_start
        root.left = build(pre_start + 1, in_start, mid - 1)
        root.right = build(pre_start + left_size + 1, mid + 1, in_end)
        return root
    return build(0, 0, len(inorder) - 1)

# M3: Path Sum II (all root-to-leaf paths)
def path_sum_ii(root: Optional[TreeNode], target: int) -> List[List[int]]:
    """O(n²) time (copying paths)."""
    result = []
    def dfs(node, remaining, path):
        if not node: return
        path.append(node.val)
        if not node.left and not node.right and remaining == node.val:
            result.append(path[:])
        dfs(node.left, remaining - node.val, path)
        dfs(node.right, remaining - node.val, path)
        path.pop()
    dfs(root, target, [])
    return result

# M4: Flatten Binary Tree to Linked List
def flatten(root: Optional[TreeNode]) -> None:
    """O(n) time, O(1) space. Morris traversal approach."""
    cur = root
    while cur:
        if cur.left:
            rightmost = cur.left
            while rightmost.right: rightmost = rightmost.right
            rightmost.right = cur.right
            cur.right = cur.left
            cur.left = None
        cur = cur.right

# M5: Count Good Nodes in Binary Tree
def good_nodes(root: TreeNode) -> int:
    """O(n) time. Node is good if no larger value on path from root."""
    def dfs(node, max_so_far):
        if not node: return 0
        good = 1 if node.val >= max_so_far else 0
        max_so_far = max(max_so_far, node.val)
        return good + dfs(node.left, max_so_far) + dfs(node.right, max_so_far)
    return dfs(root, float('-inf'))

# M6: Binary Tree Zigzag Level Order
def zigzag_level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """O(n) time. Alternate direction each level."""
    if not root: return []
    result, queue, left_to_right = [], deque([root]), True
    while queue:
        level = [queue.popleft() for _ in range(len(queue))]
        vals = [n.val for n in level]
        result.append(vals if left_to_right else vals[::-1])
        for node in level:
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        left_to_right = not left_to_right
    return result


# ── HARD ──────────────────────────────────────────────────────

# H1: Binary Tree Maximum Path Sum
def max_path_sum(root: Optional[TreeNode]) -> int:
    """O(n) time. Path can start/end at any node."""
    max_sum = [float('-inf')]
    def gain(node):
        if not node: return 0
        l, r = max(0, gain(node.left)), max(0, gain(node.right))
        max_sum[0] = max(max_sum[0], l + r + node.val)
        return node.val + max(l, r)
    gain(root)
    return max_sum[0]

# H2: Serialize and Deserialize Binary Tree
def serialize(root: Optional[TreeNode]) -> str:
    """BFS serialization."""
    if not root: return ""
    result, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(str(node.val))
            queue.append(node.left); queue.append(node.right)
        else:
            result.append("null")
    return ",".join(result)

def deserialize(data: str) -> Optional[TreeNode]:
    """BFS deserialization."""
    if not data: return None
    vals = data.split(",")
    root = TreeNode(int(vals[0])); queue = deque([root]); i = 1
    while queue and i < len(vals):
        node = queue.popleft()
        if vals[i] != "null":
            node.left = TreeNode(int(vals[i])); queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] != "null":
            node.right = TreeNode(int(vals[i])); queue.append(node.right)
        i += 1
    return root

# H3: Vertical Order Traversal
def vertical_order(root: Optional[TreeNode]) -> List[List[int]]:
    """O(n log n) time. Group by (col, row, val)."""
    if not root: return []
    nodes = []
    queue = deque([(root, 0, 0)])
    while queue:
        node, row, col = queue.popleft()
        nodes.append((col, row, node.val))
        if node.left: queue.append((node.left, row+1, col-1))
        if node.right: queue.append((node.right, row+1, col+1))
    nodes.sort()
    result, groups = [], defaultdict(list)
    for col, row, val in nodes:
        groups[col].append(val)
    for col in sorted(groups):
        result.append(groups[col])
    return result


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_tree_problems():
    root = make([3,9,20,None,None,15,7])

    # Easy
    assert max_depth(root) == 3
    assert is_symmetric(make([1,2,2,3,4,4,3])) == True
    assert is_symmetric(make([1,2,2,None,3,None,3])) == False
    assert has_path_sum(make([5,4,8,11,None,13,4,7,2,None,None,None,1]), 22) == True
    assert is_same_tree(make([1,2,3]), make([1,2,3])) == True

    # Medium
    assert level_order(root) == [[3],[9,20],[15,7]]
    assert good_nodes(make([3,1,4,3,None,1,5])) == 4
    assert zigzag_level_order(make([3,9,20,None,None,15,7])) == [[3],[20,9],[15,7]]

    # Hard
    assert max_path_sum(make([-10,9,20,None,None,15,7])) == 42
    s = serialize(root)
    assert max_depth(deserialize(s)) == 3

    print("✅ All tree problem tests passed!")


if __name__ == "__main__":
    test_tree_problems()

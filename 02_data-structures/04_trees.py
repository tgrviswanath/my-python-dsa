"""
04_trees.py — Binary Trees, BST, DFS/BFS Traversals
Covers: all traversals, height, diameter, LCA, serialize/deserialize
"""
from typing import Optional, List
from collections import deque


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


def make_tree(vals: list) -> Optional[TreeNode]:
    """Build tree from level-order list (None = missing node)."""
    if not vals:
        return None
    root = TreeNode(vals[0])
    queue = deque([root])
    i = 1
    while queue and i < len(vals):
        node = queue.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            queue.append(node.right)
        i += 1
    return root


# ════════════════════════════════════════════════════════════
# DFS TRAVERSALS
# ════════════════════════════════════════════════════════════

def inorder(root: Optional[TreeNode]) -> List[int]:
    """Left → Root → Right. BST inorder = sorted."""
    result = []
    def dfs(node):
        if not node: return
        dfs(node.left)
        result.append(node.val)
        dfs(node.right)
    dfs(root)
    return result

def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    """Iterative inorder using explicit stack."""
    result, stack, cur = [], [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        result.append(cur.val)
        cur = cur.right
    return result

def preorder(root: Optional[TreeNode]) -> List[int]:
    """Root → Left → Right."""
    result = []
    def dfs(node):
        if not node: return
        result.append(node.val)
        dfs(node.left)
        dfs(node.right)
    dfs(root)
    return result

def postorder(root: Optional[TreeNode]) -> List[int]:
    """Left → Right → Root."""
    result = []
    def dfs(node):
        if not node: return
        dfs(node.left)
        dfs(node.right)
        result.append(node.val)
    dfs(root)
    return result


# ════════════════════════════════════════════════════════════
# BFS TRAVERSAL
# ════════════════════════════════════════════════════════════

def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """BFS level-by-level. O(n) time, O(n) space."""
    if not root: return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result

def right_side_view(root: Optional[TreeNode]) -> List[int]:
    """Last node at each level (BFS)."""
    if not root: return []
    result, queue = [], deque([root])
    while queue:
        for i in range(len(queue)):
            node = queue.popleft()
            if i == len(queue):   # last in level (after popleft, len decreases)
                result.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(node.val)   # node is last processed in level
    return list(dict.fromkeys(result))   # deduplicate (fix above logic)


def right_side_view_v2(root: Optional[TreeNode]) -> List[int]:
    """Clean version."""
    result, queue = [], deque([root]) if root else deque()
    while queue:
        for i in range(len(queue)):
            node = queue.popleft()
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(node.val)
    return result


# ════════════════════════════════════════════════════════════
# TREE PROPERTIES
# ════════════════════════════════════════════════════════════

def max_depth(root: Optional[TreeNode]) -> int:
    """O(n) time, O(h) space where h = height."""
    if not root: return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

def is_balanced(root: Optional[TreeNode]) -> bool:
    """
    Check if height-balanced (|left_h - right_h| <= 1 for all nodes).
    O(n) time — bottom-up, return -1 if unbalanced.
    """
    def height(node):
        if not node: return 0
        lh = height(node.left)
        rh = height(node.right)
        if lh == -1 or rh == -1 or abs(lh - rh) > 1:
            return -1
        return 1 + max(lh, rh)
    return height(root) != -1

def diameter(root: Optional[TreeNode]) -> int:
    """
    Longest path between any two nodes.
    O(n) time — at each node, diameter = left_depth + right_depth.
    """
    max_d = [0]
    def depth(node):
        if not node: return 0
        l, r = depth(node.left), depth(node.right)
        max_d[0] = max(max_d[0], l + r)
        return 1 + max(l, r)
    depth(root)
    return max_d[0]

def max_path_sum(root: Optional[TreeNode]) -> int:
    """
    Maximum path sum (path can start/end anywhere).
    O(n) time. At each node: gain = max(0, left_gain) + max(0, right_gain) + val
    """
    max_sum = [float('-inf')]
    def gain(node):
        if not node: return 0
        l = max(0, gain(node.left))
        r = max(0, gain(node.right))
        max_sum[0] = max(max_sum[0], l + r + node.val)
        return node.val + max(l, r)
    gain(root)
    return max_sum[0]


# ════════════════════════════════════════════════════════════
# BST OPERATIONS
# ════════════════════════════════════════════════════════════

def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """
    Validate BST using min/max bounds.
    O(n) time, O(h) space.
    """
    def validate(node, lo, hi):
        if not node: return True
        if not (lo < node.val < hi): return False
        return validate(node.left, lo, node.val) and validate(node.right, node.val, hi)
    return validate(root, float('-inf'), float('inf'))

def kth_smallest_bst(root: Optional[TreeNode], k: int) -> int:
    """Inorder traversal gives sorted order. O(k) time."""
    stack, cur = [], root
    count = 0
    while cur or stack:
        while cur:
            stack.append(cur); cur = cur.left
        cur = stack.pop()
        count += 1
        if count == k: return cur.val
        cur = cur.right
    return -1

def lowest_common_ancestor(root: Optional[TreeNode], p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
    """
    LCA of BST: use BST property.
    O(h) time, O(1) space.
    """
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left
        elif p.val > root.val and q.val > root.val:
            root = root.right
        else:
            return root
    return None

def lca_binary_tree(root: Optional[TreeNode], p: TreeNode, q: TreeNode) -> Optional[TreeNode]:
    """
    LCA of general binary tree.
    O(n) time. If both p and q found in subtree, current node is LCA.
    """
    if not root or root is p or root is q:
        return root
    left = lca_binary_tree(root.left, p, q)
    right = lca_binary_tree(root.right, p, q)
    return root if left and right else left or right


# ════════════════════════════════════════════════════════════
# SERIALIZE / DESERIALIZE
# ════════════════════════════════════════════════════════════

def serialize(root: Optional[TreeNode]) -> str:
    """BFS serialization. O(n) time."""
    if not root: return ""
    result, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append("null")
    return ",".join(result)

def deserialize(data: str) -> Optional[TreeNode]:
    """BFS deserialization. O(n) time."""
    if not data: return None
    vals = data.split(",")
    root = TreeNode(int(vals[0]))
    queue = deque([root])
    i = 1
    while queue and i < len(vals):
        node = queue.popleft()
        if vals[i] != "null":
            node.left = TreeNode(int(vals[i]))
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] != "null":
            node.right = TreeNode(int(vals[i]))
            queue.append(node.right)
        i += 1
    return root


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_trees():
    #       4
    #      / \
    #     2   7
    #    / \ / \
    #   1  3 6  9
    root = make_tree([4, 2, 7, 1, 3, 6, 9])

    assert inorder(root) == [1, 2, 3, 4, 6, 7, 9]
    assert inorder_iterative(root) == [1, 2, 3, 4, 6, 7, 9]
    assert preorder(root) == [4, 2, 1, 3, 7, 6, 9]
    assert postorder(root) == [1, 3, 2, 6, 9, 7, 4]
    assert level_order(root) == [[4], [2, 7], [1, 3, 6, 9]]

    assert max_depth(root) == 3
    assert is_balanced(root) == True
    assert diameter(make_tree([1, 2, 3, 4, 5])) == 3

    # BST validation
    assert is_valid_bst(root) == True
    invalid = make_tree([5, 1, 4, None, None, 3, 6])
    assert is_valid_bst(invalid) == False

    # Kth smallest
    assert kth_smallest_bst(root, 3) == 3

    # LCA
    p, q = TreeNode(2), TreeNode(4)
    p.val, q.val = 2, 4
    assert lowest_common_ancestor(root, TreeNode(2), TreeNode(4)).val == 4

    # Max path sum
    assert max_path_sum(make_tree([-3])) == -3
    assert max_path_sum(make_tree([1, 2, 3])) == 6

    # Serialize/Deserialize
    s = serialize(root)
    restored = deserialize(s)
    assert inorder(restored) == [1, 2, 3, 4, 6, 7, 9]

    print("✅ All tree tests passed!")


if __name__ == "__main__":
    test_trees()

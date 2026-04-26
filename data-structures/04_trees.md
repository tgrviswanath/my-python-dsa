# 04 — Trees

## Tree Terminology

```
        1          ← root (depth 0)
       / \
      2   3        ← internal nodes (depth 1)
     / \   \
    4   5   6      ← leaves (depth 2)

Height = 2 (longest path from root to leaf)
Depth of node 5 = 2
```

---

## DFS Traversals

```
Tree:     1
         / \
        2   3
       / \
      4   5

Preorder  (Root→L→R): 1, 2, 4, 5, 3
Inorder   (L→Root→R): 4, 2, 5, 1, 3   ← BST inorder = sorted!
Postorder (L→R→Root): 4, 5, 2, 3, 1
```

**Memory trick**: Pre/In/Post refers to when the ROOT is visited.

---

## BFS (Level Order)

```
Level 0: [1]
Level 1: [2, 3]
Level 2: [4, 5]
```

Use a queue. Process all nodes at current level before moving to next.

---

## BST Property

For every node: `left subtree values < node.val < right subtree values`

```
Valid BST:        Invalid BST:
    4                 5
   / \               / \
  2   6             1   4
 / \ / \               / \
1  3 5  7             3   6
                     ↑
                  3 < 5 but in right subtree of 5 → INVALID
```

**Validation trick**: pass min/max bounds down the tree, not just compare with parent.

---

## Complexity

| Operation | BST (balanced) | BST (skewed) | Notes |
|-----------|---------------|--------------|-------|
| Search | O(log n) | O(n) | Depends on height |
| Insert | O(log n) | O(n) | |
| Delete | O(log n) | O(n) | |
| Inorder traversal | O(n) | O(n) | Always visits all nodes |
| Height | O(log n) | O(n) | |

---

## Common Patterns

- **Path problems**: use DFS, pass running sum/path down
- **Level problems**: use BFS with queue
- **Diameter/max path**: use post-order DFS, return height, update global max
- **LCA**: if both nodes in left → go left; both in right → go right; else current is LCA
- **Serialize/Deserialize**: BFS with null markers

---

## Common Mistakes

- Confusing height (edges) vs depth (nodes) — be consistent
- Forgetting null checks before accessing `.left` or `.right`
- Using `==` to compare nodes instead of `.val ==`
- BST validation: comparing only with parent (wrong) vs passing bounds (correct)
- Modifying tree structure during traversal

---

## Interview Q&A

**Q: What is the difference between BFS and DFS for trees?**
A: BFS uses a queue and visits nodes level by level — good for shortest path, level-order problems. DFS uses recursion (or explicit stack) and goes deep before backtracking — good for path problems, subtree problems. BFS uses O(w) space (w=max width), DFS uses O(h) space (h=height).

**Q: How do you validate a BST?**
A: Pass min and max bounds down the tree. For each node, check `min < node.val < max`. For left child, update max to node.val. For right child, update min to node.val. This correctly handles cases where a node violates the BST property with an ancestor, not just its parent.

**Q: What is the time complexity of finding the LCA in a binary tree?**
A: O(n) — in the worst case we visit all nodes. For a BST, it's O(h) = O(log n) for balanced trees since we can use the BST property to navigate directly.

**Q: How does serialize/deserialize work for a binary tree?**
A: BFS serialization: use a queue, append node values and "null" for missing children. Deserialization: rebuild level by level using a queue of parent nodes, assigning left and right children from the serialized list.

**Q: What is the diameter of a binary tree?**
A: The longest path between any two nodes (may not pass through root). At each node, the diameter through that node = left_height + right_height. Use post-order DFS, compute height at each node, update a global maximum with left_height + right_height.

# 05 — Graphs

## Representations

### Adjacency List (preferred)
```python
graph = {0: [1, 2], 1: [3], 2: [4], 3: [], 4: []}
# Space: O(V + E)
# Edge lookup: O(degree)
```

### Adjacency Matrix
```python
matrix[i][j] = 1  # edge from i to j
# Space: O(V²)
# Edge lookup: O(1)
# Use when: dense graph, frequent edge lookups
```

---

## BFS vs DFS

| Aspect | BFS | DFS |
|--------|-----|-----|
| Data structure | Queue | Stack / Recursion |
| Space | O(V) — stores level | O(V) — call stack |
| Shortest path | ✅ Unweighted graphs | ❌ |
| Cycle detection | ✅ | ✅ |
| Topological sort | ✅ Kahn's | ✅ DFS-based |
| Connected components | ✅ | ✅ |

---

## Topological Sort

Only for **Directed Acyclic Graphs (DAGs)**.

**Kahn's Algorithm (BFS)**:
```
1. Compute in-degree for all nodes
2. Add all nodes with in-degree=0 to queue
3. Process queue: add node to result, decrement neighbors' in-degree
4. If neighbor's in-degree becomes 0, add to queue
5. If result length < V → cycle exists
```

**DFS-based**:
```
1. DFS from each unvisited node
2. After visiting all neighbors, push node to stack
3. Reverse stack = topological order
```

---

## Union-Find (Disjoint Set Union)

```
parent = [0, 1, 2, 3, 4]   # each node is its own parent

union(0, 1): parent[1] = 0  → [0, 0, 2, 3, 4]
union(1, 2): find(1)=0, parent[2] = 0 → [0, 0, 0, 3, 4]
find(2): 2→0 (path compression: parent[2]=0 directly)

connected(0, 2): find(0)==find(2) → True ✅
```

**Path compression** + **union by rank** → nearly O(1) amortized (inverse Ackermann).

---

## Complexity

| Algorithm | Time | Space |
|-----------|------|-------|
| BFS/DFS | O(V+E) | O(V) |
| Topological Sort | O(V+E) | O(V) |
| Union-Find (with optimizations) | O(α(n)) ≈ O(1) | O(V) |
| Dijkstra | O((V+E) log V) | O(V) |
| Bellman-Ford | O(V×E) | O(V) |
| Floyd-Warshall | O(V³) | O(V²) |

---

## Common Mistakes

- Not marking nodes as visited before adding to queue (causes duplicates in BFS)
- Using recursion for DFS on large graphs (stack overflow) — use iterative
- Forgetting to handle disconnected graphs (loop over all nodes, not just node 0)
- Directed vs undirected: adding edge in both directions for undirected
- Cycle detection: using `visited` set alone is insufficient for directed graphs — need `visiting` state

---

## Interview Q&A

**Q: How do you detect a cycle in a directed graph?**
A: Use DFS with three states: unvisited (0), visiting (1), visited (2). If during DFS you reach a node in state "visiting", you've found a back edge → cycle. If you finish all neighbors and mark as "visited", no cycle through this node.

**Q: What is the difference between Dijkstra and Bellman-Ford?**
A: Dijkstra uses a min-heap and works only with non-negative weights — O((V+E) log V). Bellman-Ford relaxes all edges V-1 times and handles negative weights — O(V×E). Bellman-Ford also detects negative cycles (if Vth relaxation still improves, cycle exists).

**Q: When would you use Union-Find over BFS/DFS for connected components?**
A: Union-Find is better for dynamic connectivity — when edges are added incrementally and you need to check connectivity after each addition. BFS/DFS requires re-traversal for each query. Union-Find answers each query in nearly O(1) after O(α(n)) per union.

**Q: What is topological sort and when is it used?**
A: Topological sort orders nodes of a DAG such that for every directed edge u→v, u comes before v. Used for: task scheduling with dependencies, course prerequisites, build systems, package dependency resolution.

**Q: How does word ladder work as a graph problem?**
A: Each word is a node. Two words are connected if they differ by exactly one character. The problem becomes: find shortest path from start word to end word in this graph. BFS gives the shortest path. Generating neighbors by replacing each character with a-z gives O(m²×26) per node where m=word length.

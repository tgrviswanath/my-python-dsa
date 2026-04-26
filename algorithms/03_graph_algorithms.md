# 03 — Graph Algorithms

## Shortest Path Algorithms

| Algorithm | Weights | Time | Space | Use Case |
|-----------|---------|------|-------|----------|
| BFS | Unweighted | O(V+E) | O(V) | Unweighted shortest path |
| Dijkstra | Non-negative | O((V+E) log V) | O(V) | GPS, network routing |
| Bellman-Ford | Any (neg ok) | O(V×E) | O(V) | Negative weights, detect neg cycles |
| Floyd-Warshall | Any | O(V³) | O(V²) | All-pairs shortest path |

---

## Dijkstra Dry Run

```
Graph: 0→1(4), 0→2(1), 2→1(2), 1→3(1), 2→3(5)
Start: 0

dist = [0, ∞, ∞, ∞]
heap = [(0,0)]

Pop (0,0): relax 0→1: dist[1]=4, 0→2: dist[2]=1
heap = [(1,2),(4,1)]

Pop (1,2): relax 2→1: dist[1]=min(4,3)=3, 2→3: dist[3]=6
heap = [(3,1),(4,1),(6,3)]

Pop (3,1): relax 1→3: dist[3]=min(6,4)=4
heap = [(4,1),(4,3),(6,3)]

Pop (4,1): stale (dist[1]=3 < 4), skip
Pop (4,3): dist[3]=4, no neighbors

Final: dist = [0, 3, 1, 4] ✅
```

---

## Bellman-Ford

Relax ALL edges V-1 times. After V-1 relaxations, all shortest paths are found (a path can have at most V-1 edges).

```
If Vth relaxation still improves → negative cycle exists
```

---

## Floyd-Warshall

```python
# dp[i][j] = shortest path from i to j
for k in range(V):          # intermediate node
    for i in range(V):
        for j in range(V):
            dp[i][j] = min(dp[i][j], dp[i][k] + dp[k][j])
```

Key insight: for each intermediate node k, check if going through k improves i→j.

---

## Minimum Spanning Tree

**Kruskal's**: Sort edges by weight, add edge if it doesn't create cycle (Union-Find). O(E log E).

**Prim's**: Start from any node, greedily add cheapest edge connecting visited to unvisited. O((V+E) log V) with heap.

Both produce the same MST weight (may differ in structure for equal-weight edges).

---

## Tarjan's Bridge Finding

A bridge is an edge whose removal disconnects the graph.

```
disc[u] = discovery time of u
low[u]  = minimum discovery time reachable from subtree of u

Edge (u,v) is a bridge if: low[v] > disc[u]
(v cannot reach u or earlier nodes without going through edge u-v)
```

---

## Common Mistakes

- Dijkstra with negative weights → wrong answer (use Bellman-Ford)
- Not handling stale entries in Dijkstra's heap (check `if d > dist[u]: continue`)
- Floyd-Warshall: forgetting to initialize `dist[i][i] = 0`
- Kruskal's: not sorting edges first
- Prim's: not skipping already-visited nodes when popping from heap

---

## Interview Q&A

**Q: Why can't Dijkstra handle negative weights?**
A: Dijkstra assumes once a node is popped from the heap with distance d, d is final. With negative weights, a later path through a negative edge could give a shorter distance, but the node is already "settled". Bellman-Ford handles this by relaxing all edges V-1 times without this assumption.

**Q: What is the difference between Kruskal's and Prim's MST?**
A: Kruskal's processes edges globally sorted by weight and uses Union-Find to avoid cycles — better for sparse graphs. Prim's grows the MST from a starting node using a priority queue — better for dense graphs. Both produce the same MST weight.

**Q: When would you use Floyd-Warshall over running Dijkstra from each node?**
A: Floyd-Warshall is O(V³) and handles negative weights (but not negative cycles). Running Dijkstra from each node is O(V(V+E) log V). For dense graphs (E ≈ V²), Floyd-Warshall can be simpler. For sparse graphs with non-negative weights, repeated Dijkstra is faster.

**Q: What is a bridge in a graph and how do you find it?**
A: A bridge is an edge whose removal increases the number of connected components. Found using Tarjan's algorithm: DFS tracking discovery time and low values. Edge (u,v) is a bridge if low[v] > disc[u] — meaning v's subtree cannot reach u or earlier nodes without this edge. O(V+E).

**Q: How does the cheapest flights with k stops problem differ from standard Dijkstra?**
A: Standard Dijkstra minimizes distance. Here we have an additional constraint: at most k stops. We use a modified Bellman-Ford with exactly k+1 relaxation rounds, or a modified Dijkstra tracking (cost, stops) state. The key is that a node can be visited multiple times with different stop counts.

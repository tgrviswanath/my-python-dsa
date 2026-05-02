"""
03_graph_algorithms.py — Dijkstra, Bellman-Ford, Floyd-Warshall, Prim, Kruskal
All shortest path and MST algorithms with complexity analysis
"""
from typing import List, Dict, Tuple
from collections import defaultdict, deque
import heapq


# ════════════════════════════════════════════════════════════
# DIJKSTRA'S ALGORITHM
# ════════════════════════════════════════════════════════════

def dijkstra(n: int, edges: List[List[int]], src: int) -> List[int]:
    """
    Single-source shortest path (non-negative weights).
    O((V + E) log V) time with min-heap.
    edges: [[u, v, weight], ...]
    Returns dist[] where dist[i] = shortest path from src to i.
    """
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))

    dist = [float('inf')] * n
    dist[src] = 0
    heap = [(0, src)]   # (distance, node)

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]: continue   # stale entry
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))

    return dist


def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    """
    Time for signal to reach all nodes from k.
    O((V+E) log V). Returns -1 if not all reachable.
    """
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    dist = [float('inf')] * (n + 1)
    dist[k] = 0
    heap = [(0, k)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]: continue
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))

    max_dist = max(dist[1:])
    return max_dist if max_dist != float('inf') else -1


def cheapest_flights_k_stops(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
    """
    Cheapest flight with at most k stops.
    Modified Dijkstra / Bellman-Ford with k+1 relaxations.
    O(k * E) time.
    """
    prices = [float('inf')] * n
    prices[src] = 0

    for _ in range(k + 1):
        temp = prices[:]
        for u, v, w in flights:
            if prices[u] != float('inf') and prices[u] + w < temp[v]:
                temp[v] = prices[u] + w
        prices = temp

    return prices[dst] if prices[dst] != float('inf') else -1


# ════════════════════════════════════════════════════════════
# BELLMAN-FORD
# ════════════════════════════════════════════════════════════

def bellman_ford(n: int, edges: List[List[int]], src: int) -> List[float]:
    """
    Single-source shortest path (handles negative weights).
    O(V * E) time. Detects negative cycles.
    Relax all edges V-1 times.
    """
    dist = [float('inf')] * n
    dist[src] = 0

    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # Check for negative cycles (Vth relaxation still improves)
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            return []   # negative cycle detected

    return dist


# ════════════════════════════════════════════════════════════
# FLOYD-WARSHALL
# ════════════════════════════════════════════════════════════

def floyd_warshall(n: int, edges: List[List[int]]) -> List[List[float]]:
    """
    All-pairs shortest path.
    O(V³) time, O(V²) space.
    dp[i][j][k] = shortest path from i to j using nodes 0..k
    """
    INF = float('inf')
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        dist[u][v] = w

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


# ════════════════════════════════════════════════════════════
# MINIMUM SPANNING TREE
# ════════════════════════════════════════════════════════════

def kruskal_mst(n: int, edges: List[List[int]]) -> Tuple[int, List[List[int]]]:
    """
    Kruskal's MST using Union-Find.
    O(E log E) time (dominated by sorting).
    edges: [[u, v, weight], ...]
    """
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        px, py = find(x), find(y)
        if px == py: return False
        if rank[px] < rank[py]: px, py = py, px
        parent[py] = px
        if rank[px] == rank[py]: rank[px] += 1
        return True

    edges.sort(key=lambda e: e[2])
    mst_cost = 0
    mst_edges = []
    for u, v, w in edges:
        if union(u, v):
            mst_cost += w
            mst_edges.append([u, v, w])
            if len(mst_edges) == n - 1:
                break

    return mst_cost, mst_edges


def prim_mst(n: int, edges: List[List[int]]) -> int:
    """
    Prim's MST using min-heap.
    O((V + E) log V) time.
    """
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((w, v))
        graph[v].append((w, u))

    visited = set([0])
    heap = graph[0][:]
    heapq.heapify(heap)
    total = 0

    while heap and len(visited) < n:
        w, u = heapq.heappop(heap)
        if u in visited: continue
        visited.add(u)
        total += w
        for edge in graph[u]:
            if edge[1] not in visited:
                heapq.heappush(heap, edge)

    return total if len(visited) == n else -1


# ════════════════════════════════════════════════════════════
# ADVANCED GRAPH PROBLEMS
# ════════════════════════════════════════════════════════════

def find_all_paths(graph: Dict, src: int, dst: int) -> List[List[int]]:
    """All paths from src to dst in DAG. O(2^V * V)."""
    result = []
    def dfs(node, path):
        if node == dst:
            result.append(path[:])
            return
        for neighbor in graph.get(node, []):
            path.append(neighbor)
            dfs(neighbor, path)
            path.pop()
    dfs(src, [src])
    return result


def critical_connections(n: int, connections: List[List[int]]) -> List[List[int]]:
    """
    Find bridges in graph (Tarjan's algorithm).
    O(V+E) time. A bridge is an edge whose removal disconnects the graph.
    """
    graph = defaultdict(list)
    for u, v in connections:
        graph[u].append(v)
        graph[v].append(u)

    disc = [-1] * n
    low = [0] * n
    timer = [0]
    bridges = []

    def dfs(u, parent):
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        for v in graph[u]:
            if disc[v] == -1:
                dfs(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:
                    bridges.append([u, v])
            elif v != parent:
                low[u] = min(low[u], disc[v])

    for i in range(n):
        if disc[i] == -1:
            dfs(i, -1)

    return bridges


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_graph_algorithms():
    # Dijkstra
    edges = [[0,1,4],[0,2,1],[2,1,2],[1,3,1],[2,3,5]]
    dist = dijkstra(4, edges, 0)
    assert dist == [0, 3, 1, 4]

    # Network delay
    assert network_delay_time([[2,1,1],[2,3,1],[3,4,1]], 4, 2) == 2

    # Cheapest flights
    assert cheapest_flights_k_stops(3, [[0,1,100],[1,2,100],[0,2,500]], 0, 2, 1) == 200

    # Bellman-Ford
    bf_edges = [[0,1,4],[0,2,5],[1,2,-3],[2,3,4]]
    dist = bellman_ford(4, bf_edges, 0)
    assert dist[3] == 6

    # Floyd-Warshall
    fw_edges = [[0,1,3],[0,3,7],[1,0,8],[1,2,2],[2,0,5],[2,3,1],[3,0,2]]
    dist = floyd_warshall(4, fw_edges)
    assert dist[0][2] == 5

    # Kruskal MST
    mst_edges = [[0,1,10],[0,2,6],[0,3,5],[1,3,15],[2,3,4]]
    cost, _ = kruskal_mst(4, mst_edges)
    assert cost == 19

    # Critical connections
    assert sorted(critical_connections(4, [[0,1],[1,2],[2,0],[1,3]])) == [[1,3]]

    print("✅ All graph algorithm tests passed!")


if __name__ == "__main__":
    test_graph_algorithms()

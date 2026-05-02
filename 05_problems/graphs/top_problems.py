"""
problems/graphs/top_problems.py
Difficulty-labeled graph interview problems
"""
from typing import List, Optional
from collections import deque, defaultdict
import heapq


# ── EASY ──────────────────────────────────────────────────────

# E1: Find if Path Exists in Graph
def valid_path(n: int, edges: List[List[int]], src: int, dst: int) -> bool:
    """O(V+E) time. BFS/DFS."""
    if src == dst: return True
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v); graph[v].append(u)
    visited = {src}
    queue = deque([src])
    while queue:
        node = queue.popleft()
        for nb in graph[node]:
            if nb == dst: return True
            if nb not in visited:
                visited.add(nb); queue.append(nb)
    return False

# E2: Number of Connected Components
def count_components(n: int, edges: List[List[int]]) -> int:
    """O(V+E) time. Union-Find."""
    parent = list(range(n))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(x, y):
        px, py = find(x), find(y)
        if px == py: return False
        parent[px] = py; return True
    return n - sum(union(u, v) for u, v in edges)

# E3: Find Center of Star Graph
def find_center(edges: List[List[int]]) -> int:
    """O(1). Center appears in first two edges."""
    return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]


# ── MEDIUM ────────────────────────────────────────────────────

# M1: Number of Islands
def num_islands(grid: List[List[str]]) -> int:
    """O(m*n) time."""
    if not grid: return 0
    rows, cols, count = len(grid), len(grid[0]), 0
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1': return
        grid[r][c] = '#'
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]: dfs(r+dr, c+dc)
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1': dfs(r, c); count += 1
    return count

# M2: Clone Graph
def clone_graph(node):
    """O(V+E) time, O(V) space."""
    if not node: return None
    clones = {}
    def dfs(n):
        if n in clones: return clones[n]
        clone = type(n)(n.val)
        clones[n] = clone
        for nb in n.neighbors: clone.neighbors.append(dfs(nb))
        return clone
    return dfs(node)

# M3: Course Schedule (cycle detection)
def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """O(V+E) time. DFS cycle detection."""
    graph = defaultdict(list)
    for c, p in prerequisites: graph[p].append(c)
    state = [0] * num_courses
    def dfs(node):
        if state[node] == 1: return True
        if state[node] == 2: return False
        state[node] = 1
        if any(dfs(nb) for nb in graph[node]): return True
        state[node] = 2
        return False
    return not any(dfs(i) for i in range(num_courses))

# M4: Course Schedule II (topological sort)
def find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    """O(V+E) time. Kahn's algorithm."""
    graph = defaultdict(list)
    in_degree = [0] * num_courses
    for c, p in prerequisites:
        graph[p].append(c); in_degree[c] += 1
    queue = deque(i for i in range(num_courses) if in_degree[i] == 0)
    order = []
    while queue:
        node = queue.popleft(); order.append(node)
        for nb in graph[node]:
            in_degree[nb] -= 1
            if in_degree[nb] == 0: queue.append(nb)
    return order if len(order) == num_courses else []

# M5: Rotting Oranges (multi-source BFS)
def oranges_rotting(grid: List[List[int]]) -> int:
    """O(m*n) time. Multi-source BFS from all rotten oranges."""
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2: queue.append((r, c, 0))
            elif grid[r][c] == 1: fresh += 1
    time = 0
    while queue:
        r, c, t = queue.popleft()
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2; fresh -= 1
                queue.append((nr, nc, t+1)); time = t+1
    return time if fresh == 0 else -1

# M6: Network Delay Time (Dijkstra)
def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    """O((V+E) log V) time."""
    graph = defaultdict(list)
    for u, v, w in times: graph[u].append((v, w))
    dist = [float('inf')] * (n+1); dist[k] = 0
    heap = [(0, k)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]: continue
        for v, w in graph[u]:
            if dist[u]+w < dist[v]:
                dist[v] = dist[u]+w; heapq.heappush(heap, (dist[v], v))
    mx = max(dist[1:])
    return mx if mx != float('inf') else -1


# ── HARD ──────────────────────────────────────────────────────

# H1: Word Ladder
def word_ladder(begin: str, end: str, word_list: List[str]) -> int:
    """O(n*m²) time. BFS with character substitution."""
    word_set = set(word_list)
    if end not in word_set: return 0
    queue = deque([(begin, 1)]); visited = {begin}
    while queue:
        word, steps = queue.popleft()
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                nw = word[:i]+c+word[i+1:]
                if nw == end: return steps+1
                if nw in word_set and nw not in visited:
                    visited.add(nw); queue.append((nw, steps+1))
    return 0

# H2: Alien Dictionary (topological sort)
def alien_order(words: List[str]) -> str:
    """O(C) time where C = total characters. Build graph from adjacent words."""
    graph = {c: set() for w in words for c in w}
    for i in range(len(words)-1):
        w1, w2 = words[i], words[i+1]
        min_len = min(len(w1), len(w2))
        if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]: return ""
        for j in range(min_len):
            if w1[j] != w2[j]: graph[w1[j]].add(w2[j]); break
    visited = {}
    result = []
    def dfs(c):
        if c in visited: return visited[c]
        visited[c] = True
        for nb in graph[c]:
            if dfs(nb): return True
        visited[c] = False; result.append(c)
        return False
    for c in graph:
        if dfs(c): return ""
    return "".join(reversed(result))

# H3: Swim in Rising Water
def swim_in_water(grid: List[List[int]]) -> int:
    """O(n² log n) time. Dijkstra on grid."""
    n = len(grid)
    dist = [[float('inf')]*n for _ in range(n)]
    dist[0][0] = grid[0][0]
    heap = [(grid[0][0], 0, 0)]
    while heap:
        t, r, c = heapq.heappop(heap)
        if r == n-1 and c == n-1: return t
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<n and 0<=nc<n:
                new_t = max(t, grid[nr][nc])
                if new_t < dist[nr][nc]:
                    dist[nr][nc] = new_t; heapq.heappush(heap, (new_t, nr, nc))
    return -1


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_graph_problems():
    assert valid_path(3, [[0,1],[1,2],[2,0]], 0, 2) == True
    assert count_components(5, [[0,1],[1,2],[3,4]]) == 2
    assert find_center([[1,2],[2,3],[4,2]]) == 2
    grid = [["1","1","0"],["0","1","0"],["0","0","1"]]
    assert num_islands(grid) == 2
    assert can_finish(2, [[1,0]]) == True
    assert can_finish(2, [[1,0],[0,1]]) == False
    assert find_order(4, [[1,0],[2,0],[3,1],[3,2]]) in [[0,1,2,3],[0,2,1,3]]
    assert oranges_rotting([[2,1,1],[1,1,0],[0,1,1]]) == 4
    assert network_delay_time([[2,1,1],[2,3,1],[3,4,1]], 4, 2) == 2
    assert word_ladder("hit","cog",["hot","dot","dog","lot","log","cog"]) == 5
    assert swim_in_water([[0,2],[1,3]]) == 3

    print("✅ All graph problem tests passed!")


if __name__ == "__main__":
    test_graph_problems()

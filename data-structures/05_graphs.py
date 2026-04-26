"""
05_graphs.py — Graph Representations, BFS, DFS, Topological Sort, Union-Find
Covers: adjacency list/matrix, connected components, cycle detection, bipartite
"""
from typing import List, Dict, Set, Optional
from collections import deque, defaultdict


# ════════════════════════════════════════════════════════════
# GRAPH REPRESENTATIONS
# ════════════════════════════════════════════════════════════

def build_adj_list(n: int, edges: List[List[int]], directed=False) -> Dict[int, List[int]]:
    """Build adjacency list. O(V+E) space."""
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)
    return graph


# ════════════════════════════════════════════════════════════
# BFS
# ════════════════════════════════════════════════════════════

def bfs(graph: Dict, start: int) -> List[int]:
    """BFS traversal. O(V+E) time, O(V) space."""
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order

def shortest_path_bfs(graph: Dict, start: int, end: int) -> int:
    """Shortest path (unweighted). O(V+E) time."""
    if start == end: return 0
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        node, dist = queue.popleft()
        for neighbor in graph[node]:
            if neighbor == end: return dist + 1
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    return -1


# ════════════════════════════════════════════════════════════
# DFS
# ════════════════════════════════════════════════════════════

def dfs(graph: Dict, start: int) -> List[int]:
    """DFS traversal (iterative). O(V+E) time."""
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()
        if node in visited: continue
        visited.add(node)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                stack.append(neighbor)
    return order


# ════════════════════════════════════════════════════════════
# CLASSIC GRAPH PROBLEMS
# ════════════════════════════════════════════════════════════

def num_islands(grid: List[List[str]]) -> int:
    """
    Count connected components of '1's.
    O(m*n) time, O(m*n) space.
    """
    if not grid: return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '#'   # mark visited
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            dfs(r + dr, c + dc)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)
                count += 1
    return count


def clone_graph(node) -> 'Node':
    """
    Deep clone a graph. O(V+E) time, O(V) space.
    """
    if not node: return None
    clones = {}

    def dfs(n):
        if n in clones: return clones[n]
        clone = type(n)(n.val)
        clones[n] = clone
        for neighbor in n.neighbors:
            clone.neighbors.append(dfs(neighbor))
        return clone

    return dfs(node)


def course_schedule(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """
    Detect cycle in directed graph (can finish all courses?).
    O(V+E) time. States: 0=unvisited, 1=visiting, 2=visited.
    """
    graph = defaultdict(list)
    for course, pre in prerequisites:
        graph[pre].append(course)

    state = [0] * num_courses

    def has_cycle(node):
        if state[node] == 1: return True    # back edge = cycle
        if state[node] == 2: return False   # already processed
        state[node] = 1
        for neighbor in graph[node]:
            if has_cycle(neighbor): return True
        state[node] = 2
        return False

    return not any(has_cycle(i) for i in range(num_courses))


def topological_sort(n: int, edges: List[List[int]]) -> List[int]:
    """
    Kahn's algorithm (BFS-based topological sort).
    O(V+E) time. Returns [] if cycle exists.
    """
    graph = defaultdict(list)
    in_degree = [0] * n
    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1

    queue = deque(i for i in range(n) if in_degree[i] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    return order if len(order) == n else []


def is_bipartite(graph: List[List[int]]) -> bool:
    """
    Check if graph can be 2-colored (no odd cycles).
    O(V+E) time. BFS coloring.
    """
    color = {}
    for start in range(len(graph)):
        if start in color: continue
        queue = deque([start])
        color[start] = 0
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in color:
                    color[neighbor] = 1 - color[node]
                    queue.append(neighbor)
                elif color[neighbor] == color[node]:
                    return False
    return True


def word_ladder(begin: str, end: str, word_list: List[str]) -> int:
    """
    Shortest transformation sequence (BFS).
    O(n * m²) time where n=words, m=word length.
    """
    word_set = set(word_list)
    if end not in word_set: return 0
    queue = deque([(begin, 1)])
    visited = {begin}
    while queue:
        word, steps = queue.popleft()
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i+1:]
                if new_word == end: return steps + 1
                if new_word in word_set and new_word not in visited:
                    visited.add(new_word)
                    queue.append((new_word, steps + 1))
    return 0


# ════════════════════════════════════════════════════════════
# UNION-FIND (DISJOINT SET UNION)
# ════════════════════════════════════════════════════════════

class UnionFind:
    """
    Union-Find with path compression + union by rank.
    Nearly O(1) amortized per operation (inverse Ackermann).
    """
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])   # path compression
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        px, py = self.find(x), self.find(y)
        if px == py: return False   # already connected
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        self.components -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


def num_connected_components(n: int, edges: List[List[int]]) -> int:
    """Count connected components using Union-Find."""
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.components


def redundant_connection(edges: List[List[int]]) -> List[int]:
    """Find edge that creates a cycle (Union-Find)."""
    uf = UnionFind(len(edges) + 1)
    for u, v in edges:
        if not uf.union(u, v):
            return [u, v]
    return []


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_graphs():
    # BFS/DFS
    g = build_adj_list(5, [[0,1],[0,2],[1,3],[2,4]])
    assert set(bfs(g, 0)) == {0, 1, 2, 3, 4}
    assert shortest_path_bfs(g, 0, 4) == 2

    # Number of islands
    grid = [["1","1","0","0"],["1","1","0","0"],["0","0","1","0"],["0","0","0","1"]]
    assert num_islands(grid) == 3

    # Course schedule
    assert course_schedule(2, [[1,0]]) == True
    assert course_schedule(2, [[1,0],[0,1]]) == False

    # Topological sort
    order = topological_sort(4, [[1,0],[2,0],[3,1],[3,2]])
    assert order.index(0) < order.index(1) < order.index(3)

    # Bipartite
    assert is_bipartite([[1,3],[0,2],[1,3],[0,2]]) == True
    assert is_bipartite([[1,2,3],[0,2],[0,1,3],[0,2]]) == False

    # Word ladder
    assert word_ladder("hit", "cog", ["hot","dot","dog","lot","log","cog"]) == 5

    # Union-Find
    uf = UnionFind(5)
    uf.union(0, 1); uf.union(1, 2)
    assert uf.connected(0, 2) == True
    assert uf.connected(0, 3) == False
    assert num_connected_components(5, [[0,1],[1,2],[3,4]]) == 2
    assert redundant_connection([[1,2],[1,3],[2,3]]) == [2,3]

    print("✅ All graph tests passed!")


if __name__ == "__main__":
    test_graphs()

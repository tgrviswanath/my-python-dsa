"""
02_advanced_graphs.py — SCC (Kosaraju & Tarjan), Rabin-Karp, Euler Path
"""
from typing import List, Dict
from collections import defaultdict, deque


# ════════════════════════════════════════════════════════════
# STRONGLY CONNECTED COMPONENTS (SCC)
# ════════════════════════════════════════════════════════════
# SCC: maximal set of nodes where every node is reachable from every other.
# Applications: social network analysis, compiler optimization, deadlock detection.

def kosaraju_scc(n: int, edges: List[List[int]]) -> List[List[int]]:
    """
    Kosaraju's algorithm for SCC.
    O(V+E) time, O(V+E) space.

    Steps:
    1. DFS on original graph, push nodes to stack in finish order
    2. Transpose the graph (reverse all edges)
    3. DFS on transposed graph in reverse finish order → each DFS tree = one SCC
    """
    graph = defaultdict(list)
    rev_graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        rev_graph[v].append(u)

    # Step 1: DFS on original, record finish order
    visited = [False] * n
    finish_order = []

    def dfs1(u):
        stack = [(u, False)]
        while stack:
            node, processed = stack.pop()
            if processed:
                finish_order.append(node)
                continue
            if visited[node]:
                continue
            visited[node] = True
            stack.append((node, True))
            for v in graph[node]:
                if not visited[v]:
                    stack.append((v, False))

    for i in range(n):
        if not visited[i]:
            dfs1(i)

    # Step 2 & 3: DFS on reversed graph in reverse finish order
    visited = [False] * n
    sccs = []

    def dfs2(u):
        component = []
        stack = [u]
        while stack:
            node = stack.pop()
            if visited[node]:
                continue
            visited[node] = True
            component.append(node)
            for v in rev_graph[node]:
                if not visited[v]:
                    stack.append(v)
        return component

    for node in reversed(finish_order):
        if not visited[node]:
            sccs.append(dfs2(node))

    return sccs


def tarjan_scc(n: int, edges: List[List[int]]) -> List[List[int]]:
    """
    Tarjan's algorithm for SCC.
    O(V+E) time. Single DFS pass using a stack and low-link values.

    disc[u]: discovery time
    low[u]:  lowest disc reachable from subtree of u
    on_stack[u]: whether u is currently on the SCC stack

    Node u is SCC root if low[u] == disc[u]
    """
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)

    disc = [-1] * n
    low = [0] * n
    on_stack = [False] * n
    stack = []
    timer = [0]
    sccs = []

    def dfs(u):
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        stack.append(u)
        on_stack[u] = True

        for v in graph[u]:
            if disc[v] == -1:
                dfs(v)
                low[u] = min(low[u], low[v])
            elif on_stack[v]:
                low[u] = min(low[u], disc[v])

        # u is root of SCC
        if low[u] == disc[u]:
            scc = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                scc.append(w)
                if w == u:
                    break
            sccs.append(scc)

    for i in range(n):
        if disc[i] == -1:
            dfs(i)

    return sccs


# ════════════════════════════════════════════════════════════
# RABIN-KARP STRING MATCHING
# ════════════════════════════════════════════════════════════

def rabin_karp(text: str, pattern: str) -> List[int]:
    """
    Rolling hash string matching.
    O(n+m) average, O(n*m) worst case (hash collisions).
    Returns all starting indices of pattern in text.
    """
    if not pattern or len(pattern) > len(text):
        return []

    BASE = 31
    MOD = (1 << 61) - 1   # Mersenne prime for fewer collisions
    m = len(pattern)
    n = len(text)

    def char_val(c):
        return ord(c) - ord('a') + 1

    # Compute BASE^(m-1) % MOD
    power = 1
    for _ in range(m - 1):
        power = (power * BASE) % MOD

    # Compute hash of pattern and first window
    pat_hash = 0
    win_hash = 0
    for i in range(m):
        pat_hash = (pat_hash * BASE + char_val(pattern[i])) % MOD
        win_hash = (win_hash * BASE + char_val(text[i])) % MOD

    matches = []
    for i in range(n - m + 1):
        if win_hash == pat_hash:
            # Verify to handle hash collisions
            if text[i:i + m] == pattern:
                matches.append(i)
        if i < n - m:
            # Roll the hash: remove leftmost, add rightmost
            win_hash = (win_hash - char_val(text[i]) * power) % MOD
            win_hash = (win_hash * BASE + char_val(text[i + m])) % MOD
            win_hash = (win_hash + MOD) % MOD   # ensure positive

    return matches


def longest_duplicate_substring(s: str) -> str:
    """
    Longest substring that appears at least twice.
    O(n log n) using binary search + Rabin-Karp rolling hash.
    """
    BASE = 31
    MOD = (1 << 61) - 1
    n = len(s)

    def char_val(c):
        return ord(c) - ord('a') + 1

    def has_duplicate_of_length(length):
        if length == 0:
            return ""
        power = pow(BASE, length - 1, MOD)
        h = 0
        for i in range(length):
            h = (h * BASE + char_val(s[i])) % MOD
        seen = {h: [0]}
        for i in range(1, n - length + 1):
            h = (h - char_val(s[i - 1]) * power) % MOD
            h = (h * BASE + char_val(s[i + length - 1])) % MOD
            h = (h + MOD) % MOD
            if h in seen:
                for start in seen[h]:
                    if s[start:start + length] == s[i:i + length]:
                        return s[i:i + length]
                seen[h].append(i)
            else:
                seen[h] = [i]
        return ""

    lo, hi = 0, n - 1
    result = ""
    while lo <= hi:
        mid = (lo + hi) // 2
        dup = has_duplicate_of_length(mid)
        if dup:
            result = dup
            lo = mid + 1
        else:
            hi = mid - 1
    return result


# ════════════════════════════════════════════════════════════
# EULER PATH / CIRCUIT
# ════════════════════════════════════════════════════════════

def find_euler_path(n: int, edges: List[List[int]]) -> List[int]:
    """
    Hierholzer's algorithm for Euler path/circuit.
    O(V+E) time.
    Euler circuit: all nodes have even degree.
    Euler path: exactly 2 nodes have odd degree (start and end).
    """
    graph = defaultdict(list)
    degree = defaultdict(int)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
        degree[u] += 1
        degree[v] += 1

    # Find start node
    odd_nodes = [node for node in range(n) if degree[node] % 2 == 1]
    start = odd_nodes[0] if odd_nodes else 0

    path = []
    stack = [start]
    while stack:
        v = stack[-1]
        if graph[v]:
            u = graph[v].pop()
            graph[u].remove(v)
            stack.append(u)
        else:
            path.append(stack.pop())

    return path[::-1]


def reconstruct_itinerary(tickets: List[List[str]]) -> List[str]:
    """
    Reconstruct flight itinerary (Euler path on directed graph).
    O(E log E) time. Use sorted adjacency list + Hierholzer's.
    """
    graph = defaultdict(list)
    for src, dst in sorted(tickets, reverse=True):
        graph[src].append(dst)

    result = []
    stack = ["JFK"]
    while stack:
        while graph[stack[-1]]:
            stack.append(graph[stack[-1]].pop())
        result.append(stack.pop())

    return result[::-1]


# ════════════════════════════════════════════════════════════
# TESTS
# ════════════════════════════════════════════════════════════
def test_advanced_graphs():
    # Kosaraju SCC
    # Graph: 0→1→2→0 (SCC1), 3→4 (SCC2 and SCC3)
    edges = [[0,1],[1,2],[2,0],[1,3],[3,4]]
    sccs = kosaraju_scc(5, edges)
    scc_sets = [set(s) for s in sccs]
    assert {0,1,2} in scc_sets
    assert {3} in scc_sets
    assert {4} in scc_sets

    # Tarjan SCC
    sccs2 = tarjan_scc(5, edges)
    scc_sets2 = [set(s) for s in sccs2]
    assert {0,1,2} in scc_sets2

    # Rabin-Karp
    assert rabin_karp("abcabcabc", "abc") == [0, 3, 6]
    assert rabin_karp("hello", "ll") == [2]
    assert rabin_karp("aaa", "aaaa") == []

    # Reconstruct itinerary
    assert reconstruct_itinerary([["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]) == \
           ["JFK","MUC","LHR","SFO","SJC"]

    print("✅ All advanced graph tests passed!")


if __name__ == "__main__":
    test_advanced_graphs()

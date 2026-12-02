"""Activity 9 - Building and Traversing Graphs (DFS, BFS, components, bipartite)."""
from collections import deque


class Graph:
    def __init__(self, V):
        self._V = V
        # Fresh list per vertex (NOT [[]] * V, which would share one list)
        self._adj = [[] for _ in range(V)]

    def add_edge(self, u, v):
        self._adj[u].append(v)
        self._adj[v].append(u)   # remove this line for a directed graph

    def neighbors(self, u):
        return self._adj[u]

    def print_adjacency(self):
        for u in range(self._V):
            print(f"{u}: {self._adj[u]}")

    # ---------- Part 3: recursive DFS ----------
    def dfs_from(self, start):
        visited = [False] * self._V
        order = []
        self._dfs_helper(start, visited, order)
        return order

    def _dfs_helper(self, u, visited, order):
        visited[u] = True            # comment this out -> infinite recursion
        order.append(u)
        for v in self.neighbors(u):
            if not visited[v]:
                self._dfs_helper(v, visited, order)

    # ---------- Part 4: iterative DFS ----------
    # Convention chosen: push neighbors in REVERSE order, so the smallest
    # neighbor is on top and popped first (matches recursive visit order).
    def dfs_iterative(self, start):
        visited = [False] * self._V
        order = []
        stack = [start]
        while stack:
            u = stack.pop()
            if visited[u]:
                continue
            visited[u] = True
            order.append(u)
            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)
        return order

    # ---------- Part 5: BFS ----------
    def bfs(self, start):
        visited = [False] * self._V
        distance = [-1] * self._V
        parent = [-1] * self._V
        visited[start] = True        # marked at ENQUEUE time
        distance[start] = 0
        queue = deque([start])
        order = []
        while queue:
            u = queue.popleft()
            order.append(u)
            for v in self.neighbors(u):
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)
        return order, distance, parent

    def shortest_path(self, start, target):
        _, dist, parent = self.bfs(start)
        if dist[target] == -1:
            return None
        path = []
        while target != -1:
            path.append(target)
            target = parent[target]
        return path[::-1]

    # ---------- Objective 3: components and bipartite ----------
    def count_components(self):
        visited = [False] * self._V
        count = 0
        for s in range(self._V):
            if not visited[s]:
                count += 1
                stack = [s]
                visited[s] = True
                while stack:
                    u = stack.pop()
                    for v in self.neighbors(u):
                        if not visited[v]:
                            visited[v] = True
                            stack.append(v)
        return count

    def is_bipartite(self):
        color = [-1] * self._V
        for s in range(self._V):
            if color[s] != -1:
                continue
            color[s] = 0
            queue = deque([s])
            while queue:
                u = queue.popleft()
                for v in self.neighbors(u):
                    if color[v] == -1:
                        color[v] = 1 - color[u]
                        queue.append(v)
                    elif color[v] == color[u]:
                        return False
        return True


def main():
    # Assumed target graph (Part 1 was not in the PDF): 10 vertices, 2 components
    g = Graph(10)
    for u, v in [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6),
                 (3, 7), (4, 7), (8, 9)]:
        g.add_edge(u, v)

    print("Test A - adjacency list")
    g.print_adjacency()

    print("\nRecursive DFS from 0:", g.dfs_from(0))
    print("Iterative DFS from 0:", g.dfs_iterative(0))

    order, dist, parent = g.bfs(0)
    print("\nBFS order from 0:", order)
    print("distance:", dist)
    print("parent:  ", parent)
    print("Shortest path 0 -> 7:", g.shortest_path(0, 7))
    print("Shortest path 0 -> 9:", g.shortest_path(0, 9))

    print("\nConnected components:", g.count_components())
    print("Bipartite?", g.is_bipartite())

    tri = Graph(3)
    for u, v in [(0, 1), (1, 2), (2, 0)]:
        tri.add_edge(u, v)
    print("Triangle bipartite?", tri.is_bipartite())


if __name__ == "__main__":
    main()
      

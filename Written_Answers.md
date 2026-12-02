# MODULE9_GARCES_REIGH_ANGELO_GRAPHTRAVERSAL

Assumed graph (Part 1 wasn't in the PDF): 10 vertices, edges 0-1, 0-2, 1-3, 1-4, 2-5, 2-6, 3-7, 4-7, 8-9. Swap in your own edges in main() if your Part 1 differs.

Why must a traversal on a graph with cycles track visited vertices?
Without the visited marking, a cycle lets the traversal return to a vertex it already processed and loop forever (infinite recursion / stack overflow in recursive DFS).

Push order convention (iterative DFS): Neighbors are pushed in reverse so the smallest neighbor is popped first. This gives the same visit order as recursive DFS: 0 1 3 7 4 2 5 6. Pushing in forward order would visit larger neighbors first (0 2 6 5 1 4 7 3).

Why mark visited at enqueue time in BFS? If marked at dequeue, a vertex reachable from two queued vertices gets enqueued twice, wasting work and corrupting distance/parent.

Complexity (V vertices, E edges, adjacency list):

• DFS (both versions), BFS: time O(V + E); each vertex is processed once and each adjacency entry scanned once (twice per edge undirected).
• Space: O(V) for visited/stack/queue/distance/parent arrays, plus O(V) recursion depth in recursive DFS (worst case).
• Components: O(V + E). Bipartite check: O(V + E).

Results: BFS distances from 0 = [0,1,1,2,2,2,2,3,-1,-1]; vertices 8 and 9 are unreachable (-1), so there are 2 components. The graph is bipartite (BFS 2-coloring never conflicts), while a triangle is not (odd cycle).

# Search Algorithms Analysis Report

**Student Name:** [OPIO REGAN 2021/BSE/112/PS]
**Date:** 9TH,SEPTEMBER 2025  
**Assignment:** Project 0 - Uninformed Search Algorithms

---

## Section 1: Algorithm Analysis

### Theoretical Properties Comparison

| Algorithm | Completeness | Optimality | Time Complexity | Space Complexity | Data Structure |
|-----------|--------------|------------|-----------------|------------------|----------------|
| BFS       | ✓ Complete   | ✓ Optimal* | O(b^d)         | O(b^d)          | Queue (FIFO)   |
| DFS       | ✓ Finite**   | ✗ Not optimal | O(b^m)       | O(bm)           | Stack (LIFO)   |
| UCS       | ✓ Complete   | ✓ Optimal   | O(b^(C*/ε))    | O(b^(C*/ε))     | Priority Queue |

*BFS optimal for unweighted graphs  
**DFS complete only for finite search spaces

### When to Use Each Algorithm

TODO: Complete this section after implementing algorithms

**Breadth-First Search (BFS):**
- Best for: Shortest path in unweighted graphs, level-by-level exploration.
- Avoid when: Avoid when the path is long that is deep graph and when the graph is weighted graph.

**Depth-First Search (DFS):**
- Best for: Finding any solution quickly.
- Avoid when: when you the optimal path and when the space is deep

**Uniform Cost Search (UCS):**
- Best for: Weighted graphs where optimal cost matters
- Avoid when: when all edges have the same cost and when the graph is huge

---

## Section 2: Empirical Results

### Grid Navigation Performance

TODO: Complete after running algorithm_comparison.py

| Metric             | BFS                          | UCS                               | Winner  |
| ------------------ | ---------------------------- | --------------------------------- | ------- |
| **Path Length**    | 5 (shortest path)            | 5 (same)                          | Tie     |
| **Nodes Explored** | 8 (3×3) / 17 (5×5)           | ≈8 / ≈17                          | Tie     |
| **Memory Usage**   | Low (uses simple FIFO queue) | Moderate                          | **BFS** |
| **Execution Time** | ~0.04–0.05 ms                | 0.04ms                            | **BFS** |

### Tree/Graph Search Performance

| Metric             | DFS                                | UCS                     | Winner                     |
| ------------------ | ---------------------------------- | ----------------------- | -------------------------- |
| **Solution Found** | Yes (but not guaranteed optimal) | | Yes (optimal)           | **UCS**                    |
| **Nodes Explored** | 3                                  | 5                       | **DFS**                    |
| **Memory Usage**   | Low (stack)                        | Higher (priority queue) | **DFS**                    |
| **Execution Time** | 0.02 ms                            | 0.02 ms                 | Tie  |

### Key Findings

TODO: Analyze your experimental results

1. **Solution Quality:** [All algorithms (BFS, DFS, UCS, and A*) were able to find valid paths from the start to the goal.
However, DFS produced less reliable solutions since it does not guarantee the shortest path — it explores deeply first and may find suboptimal routes.
In contrast, BFS, UCS, and A* always returned optimal paths.
A* in particular matched BFS in path length but did so more efficiently due to its heuristic guidance.
Best in solution quality: A* and UCS
Weakest in solution quality: DFS]
2. **Efficiency:** [In terms of runtime, A* consistently performed faster than BFS as the grid size increased.
For example, in the 3×3 grid BFS took 0.18 ms, while A* took only 0.04–0.07 ms.
This shows that heuristic search reduces unnecessary exploration.
DFS and UCS had negligible time in small graphs but generally scale worse for larger or weighted spaces.
Most efficient: A*
Moderate: BFS
Least efficient: DFS (due to redundant deep exploration)] 
3. **Memory Usage:** [DFS uses the least memory since it stores only the current path on the stack, while BFS, UCS, and A* store entire frontiers (queues or priority queues).
Among the latter, A* tends to use less memory than BFS because the heuristic narrows the search region.
Most memory efficient: DFS
Highest memory consumption: BFS]
4. **Scalability:** [From the complexity test (grid sizes 5 → 30), A* scaled better than BFS — runtime grew slowly compared to BFS as the grid expanded.
DFS remained fast for small inputs but fails to scale well for large, complex search spaces due to potential deep recursion and lack of optimality.
UCS scales poorly with cost-based expansions on larger graphs.
Best scalability: A*
Moderate scalability: BFS
Poor scalability: DFS, UCS]

---

## Section 3: Trade-offs Discussion

### Memory vs Solution Quality vs Runtime

TODO: Discuss the fundamental trade-offs

**Memory Efficiency:**
- [DFS uses the least memory since it stores only the current exploration path. However, BFS, UCS, and A* require more memory to keep all explored and frontier nodes. A* offers a balanced approach more memory than DFS but less than BFS.]

**Solution Quality:**
- [BFS, UCS, and A* always produce optimal paths, while DFS may return a sub-optimal or incomplete solution. The higher quality of solutions from UCS and A* comes at the cost of greater memory and computation.]

**Runtime Performance:**
- [DFS runs quickly on small problems but scales poorly in deeper or complex search spaces. BFS becomes slower as problem size increases. A* achieves the best runtime efficiency by using heuristics to guide the search, while UCS performs well but slightly slower without heuristic guidance.]

### Problem Characteristics That Favor Each Algorithm

**Grid Problems:**
- [In grid navigation tasks, A* performs best because its heuristic (e.g., Manhattan distance) efficiently directs the search toward the goal, reducing exploration time. BFS also performs well but explores more nodes, making it slower. DFS can quickly find a path but may get lost in deep branches, while UCS performs optimally when movement costs vary.]

**Tree Problems:**
- [DFS is well-suited for tree structures because there are no cycles, and the search depth is predictable. It efficiently explores all branches with minimal memory. However, if the tree is large or unbalanced, BFS may be more reliable for finding the shortest path.]

**Weighted Graph Problems:**
- [UCS is the most effective algorithm in weighted graphs because it always finds the least-cost path. A* can further improve efficiency if a suitable heuristic is available. BFS and DFS are less appropriate here since they ignore edge costs and may produce non-optimal paths.]

**Large Search Spaces:**
- [In large or complex search spaces, A* is preferred due to its balance between exploration and efficiency. DFS uses little memory but risks missing the optimal path or getting stuck. BFS and UCS guarantee optimality but become slower and more memory-intensive as the space grows.]

---

## Section 4: Real-world Applications

### Breadth-First Search Applications
- **GPS Navigation:** [BFS is suitable for GPS navigation in unweighted road networks because it guarantees finding the shortest path in terms of the number of intersections or turns. It systematically explores all nearby routes before moving farther away, ensuring the most direct route is found first.]
- **Social Networks:** [In social graphs, BFS can identify the shortest connection between users (e.g., degrees of separation on Facebook or LinkedIn). It efficiently discovers people connected through mutual friends by expanding level by level.]
- **Web Crawling:** [BFS is ideal for web crawling because it explores all links from a webpage before going deeper. This ensures balanced coverage across multiple websites, preventing the crawler from getting trapped in deep link chains.]

### Depth-First Search Applications
- **Maze Solving:** [DFS is suitable for maze solving where the goal is to find any path rather than the shortest. It dives deep into possible routes until it hits a dead end, then backtracks, making it effective for exploring all possible paths.]
- **Topological Sorting:** [In scheduling and dependency resolution (e.g., task ordering in compilers), DFS helps determine a valid execution order by visiting each node and recording finishing times, which forms the topological sort.]
- **Cycle Detection:** [DFS is commonly used in graph-based systems to detect cycles. By tracking visited nodes and recursion stacks, it can identify back edges that indicate circular dependencies or loops in networks.]

### Uniform Cost Search Applications
- **Route Planning:** [UCS is ideal for route planning in weighted maps where distances or travel times differ. It ensures that the path found has the minimum total cost rather than just the fewest steps, making it more realistic for transportation and logistics.]
- **Network Routing:** [In computer networks, UCS helps find the least-cost path for data transmission across routers, ensuring efficient packet delivery while considering link weights such as latency or bandwidth cost.]
- **Resource Allocation:** [UCS can optimize allocation problems where each decision has a cost for example, assigning limited resources to tasks while minimizing total expenses or time.]

## Conclusion

TODO: Summarize your key insights (2-3 paragraphs)

[Through the experimental comparison of BFS, DFS, UCS, and A*, it is evident that each algorithm has distinct strengths and trade-offs. BFS and UCS consistently produce optimal solutions but at the cost of higher memory and computation, especially as the problem size increases. DFS, while very memory-efficient and fast on small problems, can easily miss optimal solutions in complex or weighted environments. A* proved to be the most balanced approach, achieving both efficiency and optimality by leveraging heuristics to guide the search.]

[Overall, algorithm selection depends heavily on the nature of the problem. For small or tree-based problems, DFS may be ideal due to its simplicity and low memory usage. For unweighted shortest-path problems, BFS provides reliability and accuracy. In weighted or cost-sensitive domains, UCS and especially A* are preferred for their ability to minimize cost while maintaining practical performance. This study highlights that understanding the structure and constraints of a problem is crucial in choosing the most effective search algorithm for real-world applications.]


---

**Word Count:** [1552- TARGET: 500+]
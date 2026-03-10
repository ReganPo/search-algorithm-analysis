"""
Algorithm Comparison Analysis

Compare performance of BFS, DFS, and UCS on various problem types.
This script will help you analyze the trade-offs between different search algorithms.

TODO: Implement the comparison functions after completing your algorithm implementations.
"""
import matplotlib.pyplot as plt
import sys
import os
import time
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

# Import your algorithm implementations
try:
    from bfs_grid import GridSearchBFS
    from dfs_tree import TreeNode, TreeSearchDFS
    from ucs_graph import WeightedGraphUCS
    from astar_grid import GridSearchAStar
except ImportError as e:
    print(f"Error importing algorithms: {e}")
    print("Make sure you've implemented all algorithms!")
    sys.exit(1)

def compare_grid_algorithms():
    """
    Compare BFS, A*, and grid navigation algorithms
    """
    print("Grid Algorithm Comparison")
    print("-" * 40)
    
    # Import sample problems
    sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'problems'))
    from sample_problems import get_simple_grid, get_maze_grid
    
    test_grids = [
        ("Simple 3x3", get_simple_grid()),
        ("Maze 5x5", get_maze_grid()),
    ]
    
    for name, (grid, start, goal) in test_grids:
        print(f"\n{name} Grid:")
        print(f"Start: {start}, Goal: {goal}")
        
        results = {}
        
        # Test BFS (if implemented)
        try:
            bfs = GridSearchBFS(grid, start, goal)
            start_time = time.time()
            path, nodes, frontier = bfs.breadth_first_search()
            bfs_time = time.time() - start_time
            
            results['BFS'] = {
                'path_length': len(path) if path else None,
                'nodes_explored': nodes,
                'max_frontier': frontier,
                'time': bfs_time * 1000  # ms
            }
        except:
            results['BFS'] = {'error': 'Not implemented or failed'}
        
        # Test A* with different heuristics
        heuristics = ['manhattan', 'euclidean']
        for h in heuristics:
            try:
                astar = GridSearchAStar(grid, start, goal, h)
                start_time = time.time()
                path, nodes, frontier = astar.astar_search()
                astar_time = time.time() - start_time
                
                results[f'A*-{h}'] = {
                    'path_length': len(path) if path else None,
                    'nodes_explored': nodes,
                    'max_frontier': frontier,
                    'time': astar_time * 1000  # ms
                }
            except:
                results[f'A*-{h}'] = {'error': 'Failed'}
        
        # Print comparison table
        print(f"{'Algorithm':<12} {'Path':<6} {'Nodes':<8} {'Frontier':<9} {'Time(ms)':<10}")
        print("-" * 55)
        
        for alg, data in results.items():
            if 'error' in data:
                print(f"{alg:<12} {data['error']}")
            else:
                path_len = data['path_length'] if data['path_length'] else 'None'
                print(f"{alg:<12} {str(path_len):<6} {data['nodes_explored']:<8} "
                      f"{data['max_frontier']:<9} {data['time']:<10.2f}")
        
        # Analysis
        if 'BFS' in results and 'A*-manhattan' in results:
            if (not 'error' in results['BFS'] and not 'error' in results['A*-manhattan']):
                bfs_nodes = results['BFS']['nodes_explored']
                astar_nodes = results['A*-manhattan']['nodes_explored']
                improvement = ((bfs_nodes - astar_nodes) / bfs_nodes) * 100
                print(f"\nA* Efficiency: {improvement:.1f}% fewer nodes than BFS")
    
    print()

def compare_graph_algorithms():
    """
    Compare all three algorithms on graph problems
    """
    print("Graph Algorithm Comparison")
    print("-" * 40)
    
    # TODO: Implement graph comparison
    # 1. Create graph problems (trees for DFS, weighted graphs for UCS)
    # 2. Run each algorithm on appropriate problems
    # 3. Compare solution quality, efficiency, memory usage
    if 'TreeSearchDFS' in globals() and 'TreeNode' in globals():
        try:
            # Create a small tree for DFS
            root = TreeNode('A', children=[TreeNode('B'), TreeNode('C')])

            # Initialize DFS with target
            dfs = TreeSearchDFS(root, 'C')

            # Measure execution time
            t0 = time.perf_counter()
            result = dfs.depth_first_search()
            dfs_time = (time.perf_counter() - t0) * 1000.0  # ms

            # Handle 2 or 3 return values dynamically
            if len(result) == 3:
                path, nodes, cost = result
                print("DFS on small tree:")
                print(f"Path found: {path}, Nodes explored: {nodes}, Cost: {cost}, Time(ms): {dfs_time:.2f}")
            elif len(result) == 2:
                path, nodes = result
                print("DFS on small tree:")
                print(f"Path found: {path}, Nodes explored: {nodes}, Time(ms): {dfs_time:.2f}")
            else:
                print(f"Unexpected DFS result format: {result}")

        except Exception as e:
            print(f"DFS test failed: {e}")
    else:
        print("DFS implementation (TreeSearchDFS/TreeNode) not available")

     # --- 3. UCS TEST ---
    if 'WeightedGraphUCS' in globals():
        try:
            graph = {
                'S': [('A', 1), ('B', 4)],
                'A': [('B', 2), ('G', 5)],
                'B': [('G', 1)],
                'G': []
            }

            g = WeightedGraphUCS(graph)
            t0 = time.perf_counter()
            result = g.uniform_cost_search('S', 'G')
            ucs_time = (time.perf_counter() - t0) * 1000.0

            # Handle any return length
            path, cost, nodes, frontier = None, None, None, None
            if len(result) == 4:
                path, cost, nodes, frontier = result
            elif len(result) == 3:
                path, cost, nodes = result
            elif len(result) == 2:
                path, cost = result

            print("UCS on weighted graph:")
            print(f"Path: {path}, Cost: {cost}, Nodes expanded: {nodes}, "
                  f"Time(ms): {ucs_time:.2f}")
            if 'TreeSearchDFS' in globals():
                print("\nNote: DFS is not guaranteed to find the minimum-cost path in weighted graphs.")
        except Exception as e:
            print(f"UCS test failed: {e}")
    else:
        print("UCS implementation (WeightedGraphUCS) not available.")

    print("-" * 45)
    print("Graph comparison complete.\n")
    """   
    print("TODO: Implement graph algorithm comparison")
    print("You'll compare DFS vs UCS on graph search problems")
    print()
    """

def analyze_complexity():
    """
    Analyze time and space complexity empirically
    """
    print("Complexity Analysis")
    print("-" * 40)
    
    # TODO: Implement complexity analysis
    # 1. Create problems of increasing size
    # 2. Measure time and space usage for each algorithm
    # 3. Plot results to verify theoretical complexity
    """
    Analyze time and space complexity empirically
    for BFS (grid), DFS (tree), UCS (weighted graph), and A* (grid).
    """
    print("Complexity Analysis")
    print("-" * 40)

    import matplotlib.pyplot as plt
    import time
    import os
    import sys

    sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
    sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'problems'))

    # --- Import Algorithms ---
    try:
        from bfs_grid import GridSearchBFS
    except Exception:
        GridSearchBFS = None

    try:
        from dfs_tree import TreeSearchDFS, TreeNode
    except Exception:
        TreeSearchDFS, TreeNode = None, None

    try:
        from ucs_graph import WeightedGraphUCS
    except Exception:
        WeightedGraphUCS = None

    try:
        from astar_grid import GridSearchAStar
    except Exception:
        GridSearchAStar = None

    try:
        from sample_problems import make_empty_grid
    except Exception:
        make_empty_grid = None

    sizes = [5, 10, 20, 30]
    results = []

    for n in sizes:
        grid = None
        start = (0, 0)
        goal = (n - 1, n - 1)

        if make_empty_grid is not None:
            grid = make_empty_grid(n, n)
        else:
            grid = [[0 for _ in range(n)] for _ in range(n)]

        row = {'size': n}

        # ----------------- BFS (Grid) -----------------
        if GridSearchBFS is not None:
            try:
                bfs = GridSearchBFS(grid, start, goal)
                t0 = time.perf_counter()
                path, nodes, frontier = bfs.breadth_first_search()
                row['bfs_time_ms'] = (time.perf_counter() - t0) * 1000.0
                row['bfs_nodes'] = nodes
            except Exception as e:
                row['bfs_time_ms'] = None
                row['bfs_nodes'] = None
        else:
            row['bfs_time_ms'] = None
            row['bfs_nodes'] = None

        # ----------------- DFS (Tree) -----------------
        if TreeSearchDFS is not None and TreeNode is not None:
            try:
        # Create a deeper tree depending on n
                root = TreeNode('S')
                current = root
                for i in range(n):  # chain to increase depth
                    new_node = TreeNode(f'N{i}')
                    current.children = [new_node]
                    current = new_node

                    dfs = TreeSearchDFS(root)
                    t0 = time.perf_counter()
                    path, nodes = dfs.depth_first_search(f'N{n-1}')  # search for last node
                    row['dfs_time_ms'] = (time.perf_counter() - t0) * 1000.0
                    row['dfs_nodes'] = nodes
            except Exception:
                    row['dfs_time_ms'] = None
                    row['dfs_nodes'] = None


        # ----------------- UCS (Weighted Graph) -----------------
        if WeightedGraphUCS is not None:
            try:
                g = WeightedGraphUCS()
                g.add_edge('S', 'A', 1)
                g.add_edge('A', 'B', 2)
                g.add_edge('B', 'G', 3)
                g.add_edge('S', 'C', 4)
                g.add_edge('C', 'G', 1)

                t0 = time.perf_counter()
                path, cost, nodes = g.uniform_cost_search('S', 'G')
                row['ucs_time_ms'] = (time.perf_counter() - t0) * 1000.0
                row['ucs_nodes'] = nodes
            except Exception:
                row['ucs_time_ms'] = None
                row['ucs_nodes'] = None
        else:
            row['ucs_time_ms'] = None
            row['ucs_nodes'] = None

        # ----------------- A* (Grid) -----------------
        if GridSearchAStar is not None:
            try:
                astar = GridSearchAStar(grid, start, goal, 'manhattan')
                t0 = time.perf_counter()
                path, nodes, frontier = astar.astar_search()
                row['astar_time_ms'] = (time.perf_counter() - t0) * 1000.0
                row['astar_nodes'] = nodes
            except Exception:
                row['astar_time_ms'] = None
                row['astar_nodes'] = None
        else:
            row['astar_time_ms'] = None
            row['astar_nodes'] = None

        results.append(row)

    # --- Print Table ---
    print(f"{'N':<6} {'BFS(ms)':<10} {'DFS(ms)':<10} {'UCS(ms)':<10} {'A*(ms)':<10}")
    print("-" * 60)
    for r in results:
        print(f"{r['size']:<6}"
              f"{str(round(r['bfs_time_ms'] or 0, 2)):<10}"
              f"{str(round(r['dfs_time_ms'] or 0, 2)):<10}"
              f"{str(round(r['ucs_time_ms'] or 0, 2)):<10}"
              f"{str(round(r['astar_time_ms'] or 0, 2)):<10}")
            # --- Prepare Data for Plot ---
    sizes = [r['size'] for r in results]

    bfs_times = [r['bfs_time_ms'] if r['bfs_time_ms'] is not None else 0 for r in results]
    dfs_times = [r['dfs_time_ms'] if r['dfs_time_ms'] is not None else 0 for r in results]
    ucs_times = [r['ucs_time_ms'] if r['ucs_time_ms'] is not None else 0 for r in results]
    astar_times = [r['astar_time_ms'] if r['astar_time_ms'] is not None else 0 for r in results]

    bfs_nodes = [r['bfs_nodes'] if r['bfs_nodes'] is not None else 0 for r in results]
    dfs_nodes = [r['dfs_nodes'] if r['dfs_nodes'] is not None else 0 for r in results]
    ucs_nodes = [r['ucs_nodes'] if r['ucs_nodes'] is not None else 0 for r in results]
    astar_nodes = [r['astar_nodes'] if r['astar_nodes'] is not None else 0 for r in results]

    # --- Plot 1: Time Complexity ---
    plt.figure(figsize=(9, 6))
    plt.plot(sizes, bfs_times, marker='o', label='BFS', linewidth=2)
    plt.plot(sizes, dfs_times, marker='o', label='DFS', linewidth=2)
    plt.plot(sizes, ucs_times, marker='o', label='UCS', linewidth=2)
    plt.plot(sizes, astar_times, marker='o', label='A*', linewidth=2)
    plt.title('Empirical Time Complexity of Search Algorithms', fontsize=13)
    plt.xlabel('Problem Size (N or Nodes)')
    plt.ylabel('Execution Time (ms)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

    # --- Plot 2: Nodes Expanded ---
    plt.figure(figsize=(9, 6))
    plt.plot(sizes, bfs_nodes, marker='o', label='BFS', linewidth=2)
    plt.plot(sizes, dfs_nodes, marker='o', label='DFS', linewidth=2)
    plt.plot(sizes, ucs_nodes, marker='o', label='UCS', linewidth=2)
    plt.plot(sizes, astar_nodes, marker='o', label='A*', linewidth=2)
    plt.title('Nodes Expanded by Each Algorithm', fontsize=13)
    plt.xlabel('Problem Size (N or Nodes)')
    plt.ylabel('Number of Nodes Expanded')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()


    print("\nInterpret these results cautiously — they depend on your implementation,")
    print("machine speed, and problem setup. Run multiple trials for accurate averages.")

    """  
    print("TODO: Implement complexity analysis")
    print("You'll measure how algorithms scale with problem size")
    print()
    """

def generate_report():
    """
    Generate comparison report for analysis document
    """
    print("Algorithm Comparison Report")
    print("=" * 50)
    
    print("\n1. GRID NAVIGATION RESULTS:")
    compare_grid_algorithms()
    
    print("2. GRAPH SEARCH RESULTS:")
    compare_graph_algorithms()
    
    print("3. COMPLEXITY ANALYSIS:")
    analyze_complexity()
    
    print("4. SUMMARY AND RECOMMENDATIONS:")
    print("-" * 40)
    print("Algorithm Selection Guide:")
    print("- BFS: Best for unweighted shortest paths, guaranteed optimal")
    print("- DFS: Best for memory-constrained tree traversal")
    print("- UCS: Best for weighted optimal pathfinding") 
    print("- A*: Best for pathfinding with good heuristics, most efficient")
    print("\nKey Insights:")
    print("- A* typically explores fewer nodes than BFS while finding optimal paths")
    print("- Manhattan distance is best heuristic for 4-connected grids")
    print("- All informed search algorithms require admissible heuristics for optimality")
    print()
    
    print("Use these results to complete your analysis report!")

if __name__ == "__main__":
    print("Search Algorithm Performance Comparison")
    print("=" * 60)
    print("This script compares BFS, DFS, and UCS performance.")
    print("Complete your algorithm implementations first!")
    print()
    
    generate_report()
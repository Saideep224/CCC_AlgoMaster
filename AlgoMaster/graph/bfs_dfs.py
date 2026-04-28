from collections import deque

def bfs(graph, start):
    """
    Breadth-First Search
    Time: O(V + E), Space: O(V)
    """
    visited = set()
    queue = deque([start])
    visited.add(start)
    order = []
    
    print("\n" + "="*50)
    print("       BREADTH-FIRST SEARCH (BFS)")
    print("="*50)
    print(f"\n🚀 Starting from: '{start}'")
    print("\n📋 BFS Traversal Steps:")
    print("-"*40)
    
    level = 0
    while queue:
        level_size = len(queue)
        level_nodes = []
        
        for _ in range(level_size):
            node = queue.popleft()
            order.append(node)
            level_nodes.append(node)
            
            for neighbor in sorted(graph[node]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        print(f"Level {level}: {level_nodes}")
        level += 1
    
    print(f"\n✅ BFS Order: {' → '.join(order)}")
    return order


def dfs(graph, start, visited=None, order=None, depth=0):
    """
    Depth-First Search (Recursive)
    Time: O(V + E), Space: O(V)
    """
    if visited is None:
        visited = set()
        order = []
        print("\n" + "="*50)
        print("       DEPTH-FIRST SEARCH (DFS)")
        print("="*50)
        print(f"\n🚀 Starting from: '{start}'")
        print("\n📋 DFS Traversal Steps:")
        print("-"*40)
    
    visited.add(start)
    order.append(start)
    indent = "  " * depth
    print(f"{indent}→ Visit: {start} (depth={depth})")
    
    for neighbor in sorted(graph[start]):
        if neighbor not in visited:
            dfs(graph, neighbor, visited, order, depth + 1)
    
    if depth == 0:
        print(f"\n✅ DFS Order: {' → '.join(order)}")
    
    return order


def run_graph_algorithms():
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E'],
    }
    
    print("\n📌 Graph Adjacency List:")
    for node, neighbors in sorted(graph.items()):
        print(f"   {node}: {neighbors}")
    
    bfs(graph, 'A')
    dfs(graph, 'A')


if __name__ == "__main__":
    run_graph_algorithms()

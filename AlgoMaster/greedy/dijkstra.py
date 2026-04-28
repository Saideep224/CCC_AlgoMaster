import heapq

def dijkstra(graph, source):
    """
    Greedy Algorithm - Dijkstra's Shortest Path
    
    Time Complexity: O((V + E) log V)
    Space Complexity: O(V)
    """
    distances = {node: float('inf') for node in graph}
    distances[source] = 0
    previous = {node: None for node in graph}
    
    priority_queue = [(0, source)]
    visited = set()
    
    print("\n" + "="*55)
    print("      DIJKSTRA'S SHORTEST PATH (GREEDY)")
    print("="*55)
    print(f"\n🚀 Source Node: {source}")
    print("\n📋 Processing Steps:")
    print("-"*55)
    
    step = 1
    while priority_queue:
        current_dist, current_node = heapq.heappop(priority_queue)
        
        if current_node in visited:
            continue
        
        visited.add(current_node)
        print(f"Step {step}: Visit Node '{current_node}' | Distance = {current_dist}")
        step += 1
        
        for neighbor, weight in graph[current_node].items():
            distance = current_dist + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))
                print(f"         Update '{neighbor}': {distance}")
    
    # Display results
    print("\n" + "="*55)
    print(f"📊 SHORTEST DISTANCES FROM '{source}'")
    print("="*55)
    print(f"\n{'Node':<10}{'Distance':<12}{'Path'}")
    print("-"*45)
    
    for node in sorted(distances.keys()):
        if distances[node] == float('inf'):
            path = "No path"
        else:
            path = get_path(previous, source, node)
        print(f"{node:<10}{distances[node]:<12}{path}")
    
    return distances, previous


def get_path(previous, source, target):
    """Reconstruct path from source to target"""
    path = []
    current = target
    
    while current is not None:
        path.append(current)
        current = previous[current]
    
    path.reverse()
    return " → ".join(path)


def run_dijkstra():
    graph = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'C': 1, 'D': 5},
        'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
        'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
        'E': {'C': 10, 'D': 2, 'F': 3},
        'F': {'D': 6, 'E': 3}
    }
    
    print("\n📌 Graph Adjacency List:")
    for node, neighbors in graph.items():
        print(f"   {node}: {neighbors}")
    
    dijkstra(graph, 'A')


if __name__ == "__main__":
    run_dijkstra()

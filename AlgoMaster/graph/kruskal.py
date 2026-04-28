class UnionFind:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.rank = {v: 0 for v in vertices}
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return True


def kruskal_mst(vertices, edges):
    """
    Kruskal's Minimum Spanning Tree (Greedy + Union-Find)
    
    Time Complexity: O(E log E)
    Space Complexity: O(V)
    """
    sorted_edges = sorted(edges, key=lambda x: x[2])
    uf = UnionFind(vertices)
    mst = []
    total_weight = 0
    
    print("\n" + "="*55)
    print("     KRUSKAL'S MINIMUM SPANNING TREE")
    print("="*55)
    print(f"\n📊 Vertices: {vertices}")
    print(f"\n{'Edge':<15}{'Weight':<10}{'Action'}")
    print("-"*40)
    
    for u, v, weight in sorted_edges:
        if uf.union(u, v):
            mst.append((u, v, weight))
            total_weight += weight
            print(f"{u}--{v:<12}{weight:<10}✅ Added to MST")
        else:
            print(f"{u}--{v:<12}{weight:<10}❌ Creates Cycle (Skip)")
    
    print("\n" + "="*55)
    print("📋 MINIMUM SPANNING TREE:")
    print("="*55)
    for u, v, weight in mst:
        print(f"   {u} ──── {v}  (weight: {weight})")
    print(f"\n💰 Total MST Weight: {total_weight}")
    
    return mst, total_weight


def run_kruskal():
    vertices = ['A', 'B', 'C', 'D', 'E', 'F']
    edges = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2),
        ('D', 'F', 6),
        ('E', 'F', 3),
    ]
    
    print("\n📌 Available Edges (u, v, weight):")
    for edge in edges:
        print(f"   {edge[0]} --{edge[2]}-- {edge[1]}")
    
    kruskal_mst(vertices, edges)


if __name__ == "__main__":
    run_kruskal()

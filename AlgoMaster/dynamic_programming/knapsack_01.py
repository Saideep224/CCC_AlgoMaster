def knapsack_01(capacity, items):
    """
    Dynamic Programming - 0/1 Knapsack Problem
    
    Time Complexity: O(n * W)
    Space Complexity: O(n * W)
    """
    n = len(items)
    
    # Create DP table
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    print("\n" + "="*60)
    print("         0/1 KNAPSACK - DYNAMIC PROGRAMMING")
    print("="*60)
    print(f"\n🎒 Capacity: {capacity}")
    print(f"\n{'Item':<8}{'Name':<12}{'Weight':<10}{'Value'}")
    print("-"*40)
    for i, item in enumerate(items):
        print(f"{i+1:<8}{item[0]:<12}{item[1]:<10}{item[2]}")
    
    # Fill DP table
    for i in range(1, n + 1):
        name, weight, value = items[i-1]
        for w in range(capacity + 1):
            # Don't take item i
            dp[i][w] = dp[i-1][w]
            
            # Take item i if possible
            if weight <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w - weight] + value)
    
    # Display DP Table
    print(f"\n📊 DP Table:")
    print("     ", end="")
    for w in range(min(capacity + 1, 15)):
        print(f"{w:4}", end="")
    print()
    print("    " + "-"*60)
    
    for i in range(n + 1):
        label = "  0 |" if i == 0 else f"  {i} |"
        print(label, end="")
        for w in range(min(capacity + 1, 15)):
            print(f"{dp[i][w]:4}", end="")
        print()
    
    # Backtrack to find selected items
    max_value = dp[n][capacity]
    selected_items = []
    w = capacity
    
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected_items.append(items[i-1])
            w -= items[i-1][1]
    
    selected_items.reverse()
    
    print(f"\n{'='*60}")
    print(f"💰 Maximum Value: {max_value}")
    print(f"\n✅ Selected Items:")
    total_weight = 0
    for item in selected_items:
        print(f"   📦 {item[0]} | Weight: {item[1]} | Value: {item[2]}")
        total_weight += item[1]
    print(f"\n   Total Weight: {total_weight}/{capacity}")
    print(f"   Total Value : {max_value}")
    
    return max_value, selected_items


def run_knapsack():
    capacity = 50
    items = [
        ("Laptop",   20, 500),
        ("Phone",    10, 400),
        ("Tablet",   15, 300),
        ("Camera",   5,  200),
        ("Watch",    3,  150),
        ("Earbuds",  2,  100),
        ("Keyboard", 12, 250),
    ]
    
    knapsack_01(capacity, items)


if __name__ == "__main__":
    run_knapsack()

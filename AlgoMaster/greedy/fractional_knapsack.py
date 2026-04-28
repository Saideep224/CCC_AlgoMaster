def fractional_knapsack(capacity, items):
    """
    Greedy Algorithm - Fractional Knapsack
    
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    # Calculate value/weight ratio and sort
    items_with_ratio = []
    for item in items:
        name, weight, value = item
        ratio = value / weight
        items_with_ratio.append((name, weight, value, ratio))
    
    sorted_items = sorted(items_with_ratio, key=lambda x: x[3], reverse=True)
    
    print("\n" + "="*60)
    print("        FRACTIONAL KNAPSACK PROBLEM (GREEDY)")
    print("="*60)
    print(f"\n🎒 Knapsack Capacity: {capacity} kg")
    print(f"\n{'Item':<10}{'Weight':<10}{'Value':<10}{'Ratio':<12}{'Taken':<10}{'Profit'}")
    print("-"*60)
    
    total_value = 0
    remaining_capacity = capacity
    result = []
    
    for item in sorted_items:
        name, weight, value, ratio = item
        
        if remaining_capacity == 0:
            print(f"{name:<10}{weight:<10}{value:<10}{ratio:<12.2f}{'0 kg':<10}0")
            continue
        
        if weight <= remaining_capacity:
            # Take full item
            fraction = 1.0
            profit = value
            taken = f"{weight} kg"
        else:
            # Take fraction of item
            fraction = remaining_capacity / weight
            profit = value * fraction
            taken = f"{remaining_capacity:.1f} kg"
        
        remaining_capacity -= weight * fraction
        total_value += profit
        result.append((name, fraction, profit))
        
        print(f"{name:<10}{weight:<10}{value:<10}{ratio:<12.2f}{taken:<10}{profit:.2f}")
    
    print("-"*60)
    print(f"\n💰 Maximum Total Value: {total_value:.2f}")
    print(f"📦 Items Taken:")
    for item in result:
        print(f"   {item[0]}: {item[1]*100:.1f}% taken, Value = {item[2]:.2f}")
    
    return total_value


def run_fractional_knapsack():
    capacity = 50
    items = [
        ("Item1", 10, 60),
        ("Item2", 20, 100),
        ("Item3", 30, 120),
        ("Item4", 15, 90),
        ("Item5", 25, 75),
    ]
    
    print("\n📌 Available Items (Name, Weight, Value):")
    for item in items:
        print(f"   {item}")
    
    fractional_knapsack(capacity, items)


if __name__ == "__main__":
    run_fractional_knapsack()

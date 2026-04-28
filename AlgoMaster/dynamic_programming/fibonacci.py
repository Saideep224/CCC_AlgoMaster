import time

def fibonacci_recursive(n):
    """Naive Recursive - Exponential Time"""
    if n <= 1:
        return n
    return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)


def fibonacci_memoization(n, memo={}):
    """
    DP - Memoization (Top-Down)
    Time: O(n), Space: O(n)
    """
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memoization(n-1, memo) + fibonacci_memoization(n-2, memo)
    return memo[n]


def fibonacci_tabulation(n):
    """
    DP - Tabulation (Bottom-Up)
    Time: O(n), Space: O(n)
    """
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    
    return dp[n], dp


def fibonacci_optimized(n):
    """
    DP - Space Optimized
    Time: O(n), Space: O(1)
    """
    if n <= 1:
        return n
    
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current
    
    return prev1


def run_fibonacci():
    print("\n" + "="*55)
    print("        FIBONACCI - DYNAMIC PROGRAMMING")
    print("="*55)
    
    n = 35
    print(f"\n🎯 Computing Fibonacci({n})")
    
    # Memoization
    memo = {}
    start = time.time()
    result_memo = fibonacci_memoization(n, memo)
    time_memo = time.time() - start
    
    # Tabulation
    start = time.time()
    result_tab, dp_table = fibonacci_tabulation(n)
    time_tab = time.time() - start
    
    # Optimized
    start = time.time()
    result_opt = fibonacci_optimized(n)
    time_opt = time.time() - start
    
    print(f"\n{'Method':<25}{'Result':<15}{'Time (ms)'}")
    print("-"*50)
    print(f"{'Memoization (Top-Down)':<25}{result_memo:<15}{time_memo*1000:.4f}")
    print(f"{'Tabulation (Bottom-Up)':<25}{result_tab:<15}{time_tab*1000:.4f}")
    print(f"{'Space Optimized':<25}{result_opt:<15}{time_opt*1000:.4f}")
    
    print(f"\n📊 DP Table (first 15 values):")
    _, dp_table_full = fibonacci_tabulation(15)
    print("   Index:", end=" ")
    for i in range(16):
        print(f"{i:5}", end="")
    print("\n   Value:", end=" ")
    for val in dp_table_full:
        print(f"{val:5}", end="")
    print()
    
    print(f"\n✅ Fibonacci({n}) = {result_opt}")


if __name__ == "__main__":
    run_fibonacci()

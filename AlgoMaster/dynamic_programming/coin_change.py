def coin_change_min(coins, amount):
    """
    DP - Minimum Coins for Change
    
    Time Complexity: O(amount * len(coins))
    Space Complexity: O(amount)
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    coin_used = [0] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin
    
    # Backtrack coins used
    coins_breakdown = []
    remaining = amount
    while remaining > 0 and coin_used[remaining] != 0:
        coins_breakdown.append(coin_used[remaining])
        remaining -= coin_used[remaining]
    
    return dp[amount], coins_breakdown


def coin_change_ways(coins, amount):
    """
    DP - Number of ways to make change
    
    Time Complexity: O(amount * len(coins))
    Space Complexity: O(amount)
    """
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]
    
    return dp[amount]


def run_coin_change():
    print("\n" + "="*55)
    print("       COIN CHANGE - DYNAMIC PROGRAMMING")
    print("="*55)
    
    coins = [1, 5, 10, 25, 50]
    amounts = [11, 36, 67, 100, 141]
    
    print(f"\n💰 Available Coins: {coins}")
    print(f"\n{'Amount':<10}{'Min Coins':<12}{'Coins Used':<25}{'Total Ways'}")
    print("-"*65)
    
    for amount in amounts:
        min_coins, breakdown = coin_change_min(coins, amount)
        ways = coin_change_ways(coins, amount)
        
        if min_coins == float('inf'):
            print(f"{amount:<10}{'IMPOSSIBLE':<12}{'N/A':<25}{ways}")
        else:
            from collections import Counter
            coin_str = str(dict(Counter(breakdown)))
            print(f"{amount:<10}{min_coins:<12}{coin_str:<25}{ways}")
    
    # Detailed example
    amount = 36
    print(f"\n📌 Detailed Example - Amount: ${amount}")
    min_coins, breakdown = coin_change_min(coins, amount)
    ways = coin_change_ways(coins, amount)
    
    from collections import Counter
    coin_count = Counter(breakdown)
    
    print(f"\n   Minimum coins needed: {min_coins}")
    print(f"   Coins breakdown:")
    for coin, count in sorted(coin_count.items(), reverse=True):
        print(f"     {count} x {coin}¢ = {count*coin}¢")
    print(f"   Total ways to make ${amount}: {ways}")


if __name__ == "__main__":
    run_coin_change()

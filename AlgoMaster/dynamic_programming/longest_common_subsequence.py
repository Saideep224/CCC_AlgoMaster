def lcs(s1, s2):
    """
    Dynamic Programming - Longest Common Subsequence
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s1), len(s2)
    
    # Create DP table
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Fill the table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    # Backtrack to find LCS string
    lcs_string = []
    i, j = m, n
    while i > 0 and j > 0:
        if s1[i-1] == s2[j-1]:
            lcs_string.append(s1[i-1])
            i -= 1
            j -= 1
        elif dp[i-1][j] > dp[i][j-1]:
            i -= 1
        else:
            j -= 1
    
    lcs_string.reverse()
    lcs_result = ''.join(lcs_string)
    
    print("\n" + "="*60)
    print("    LONGEST COMMON SUBSEQUENCE - DYNAMIC PROGRAMMING")
    print("="*60)
    print(f"\n📝 String 1: '{s1}'  (length: {m})")
    print(f"📝 String 2: '{s2}'  (length: {n})")
    
    # Display DP Table
    print(f"\n📊 DP Table:")
    print("      ", end="")
    print(f"{'':4}", end="")
    for char in s2:
        print(f"{char:4}", end="")
    print()
    
    print("    " + "-"*(4*(n+2)))
    
    for i in range(m + 1):
        label = "   " if i == 0 else f" {s1[i-1]} "
        print(f"{label}|", end="")
        for j in range(n + 1):
            print(f"{dp[i][j]:4}", end="")
        print()
    
    print(f"\n{'='*60}")
    print(f"✅ LCS Length: {dp[m][n]}")
    print(f"📋 LCS String: '{lcs_result}'")
    
    return lcs_result, dp[m][n]


def run_lcs():
    pairs = [
        ("ABCBDAB", "BDCAB"),
        ("AGGTAB", "GXTXAYB"),
        ("algorithm", "altruistic"),
    ]
    
    for s1, s2 in pairs:
        lcs(s1, s2)
        print()


if __name__ == "__main__":
    run_lcs()

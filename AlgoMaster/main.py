import sys
import os

# Add directories to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import all modules
from greedy.activity_selection import run_activity_selection
from greedy.fractional_knapsack import run_fractional_knapsack
from greedy.huffman_coding import run_huffman
from greedy.dijkstra import run_dijkstra

from dynamic_programming.fibonacci import run_fibonacci
from dynamic_programming.knapsack_01 import run_knapsack
from dynamic_programming.longest_common_subsequence import run_lcs
from dynamic_programming.coin_change import run_coin_change

from sorting.merge_sort import run_sorting

from graph.bfs_dfs import run_graph_algorithms
from graph.kruskal import run_kruskal


def print_header():
    print("\n" + "🌟"*30)
    print("""
    ╔══════════════════════════════════════════════╗
    ║                                              ║
    ║     🚀  A L G O M A S T E R  🚀             ║
    ║    Algorithm Visualization & Problem Solver   ║
    ║                                              ║
    ╚══════════════════════════════════════════════╝
    """)
    print("🌟"*30)
    
    print("""
    📌 PROJECT DETAILS
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    📚 Course    : Algorithms & Data Structures
    👥 Team      : Team [Your Team Name]
    📅 Submitted : 30th April
    🏫 Institute : [Your College Name]
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    
    👤 Team Members:
       1. [Member 1 Name] - [ID]
       2. [Member 2 Name] - [ID]
       3. [Member 3 Name] - [ID]
       4. [Member 4 Name] - [ID]
       5. [Member 5 Name] - [ID]
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """)


def show_menu():
    print("\n" + "="*55)
    print("              📋 MAIN MENU")
    print("="*55)
    print("""
    ════ GREEDY ALGORITHMS ════
    1. Activity Selection Problem
    2. Fractional Knapsack Problem
    3. Huffman Coding
    4. Dijkstra's Shortest Path
    
    ════ DYNAMIC PROGRAMMING ════
    5. Fibonacci (Memoization & Tabulation)
    6. 0/1 Knapsack Problem
    7. Longest Common Subsequence (LCS)
    8. Coin Change Problem
    
    ════ SORTING ALGORITHMS ════
    9. Sorting Comparison (Merge/Quick/Heap)
    
    ════ GRAPH ALGORITHMS ════
    10. BFS & DFS Traversal
    11. Kruskal's MST
    
    ════ SPECIAL ════
    12. Run ALL Algorithms
    0.  Exit
    """)
    print("="*55)


def run_all():
    algorithms = [
        ("Activity Selection (Greedy)", run_activity_selection),
        ("Fractional Knapsack (Greedy)", run_fractional_knapsack),
        ("Huffman Coding (Greedy)", run_huffman),
        ("Dijkstra's Algorithm (Greedy)", run_dijkstra),
        ("Fibonacci (DP)", run_fibonacci),
        ("0/1 Knapsack (DP)", run_knapsack),
        ("LCS (DP)", run_lcs),
        ("Coin Change (DP)", run_coin_change),
        ("Sorting Algorithms", run_sorting),
        ("BFS & DFS", run_graph_algorithms),
        ("Kruskal's MST", run_kruskal),
    ]
    
    for i, (name, func) in enumerate(algorithms, 1):
        print(f"\n{'🔥'*20}")
        print(f"   Running Algorithm {i}/{len(algorithms)}: {name}")
        print(f"{'🔥'*20}")
        try:
            func()
        except Exception as e:
            print(f"❌ Error in {name}: {e}")
        
        input("\n   ⏎  Press Enter to continue...")


def main():
    print_header()
    
    algorithm_map = {
        '1': ("Activity Selection", run_activity_selection),
        '2': ("Fractional Knapsack", run_fractional_knapsack),
        '3': ("Huffman Coding", run_huffman),
        '4': ("Dijkstra's Shortest Path", run_dijkstra),
        '5': ("Fibonacci DP", run_fibonacci),
        '6': ("0/1 Knapsack DP", run_knapsack),
        '7': ("LCS DP", run_lcs),
        '8': ("Coin Change DP", run_coin_change),
        '9': ("Sorting Algorithms", run_sorting),
        '10': ("BFS & DFS", run_graph_algorithms),
        '11': ("Kruskal's MST", run_kruskal),
        '12': ("All Algorithms", run_all),
    }
    
    while True:
        show_menu()
        choice = input("   Enter your choice (0-12): ").strip()
        
        if choice == '0':
            print("\n" + "="*50)
            print("   👋 Thank you for using AlgoMaster!")
            print("   📅 Submitted on: 30th April")
            print("   🎓 Best of Luck!")
            print("="*50 + "\n")
            break
        
        elif choice in algorithm_map:
            name, func = algorithm_map[choice]
            print(f"\n\n{'='*55}")
            print(f"   🚀 Running: {name}")
            print(f"{'='*55}")
            
            try:
                func()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                import traceback
                traceback.print_exc()
            
            input("\n\n   ⏎  Press Enter to return to menu...")
        
        else:
            print("\n   ⚠️  Invalid choice! Please enter 0-12")


if __name__ == "__main__":
    main()

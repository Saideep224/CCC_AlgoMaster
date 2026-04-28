def activity_selection(activities):
    """
    Greedy Algorithm - Activity Selection Problem
    Selects maximum number of non-overlapping activities
    
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    # Sort activities by finish time
    sorted_activities = sorted(activities, key=lambda x: x[2])
    
    selected = []
    last_finish_time = 0
    
    print("\n" + "="*50)
    print("     ACTIVITY SELECTION PROBLEM (GREEDY)")
    print("="*50)
    print(f"\n{'Activity':<12}{'Start':<10}{'Finish':<10}{'Selected'}")
    print("-"*45)
    
    for activity in sorted_activities:
        name, start, finish = activity
        
        if start >= last_finish_time:
            selected.append(activity)
            last_finish_time = finish
            status = "✅ YES"
        else:
            status = "❌ NO"
        
        print(f"{name:<12}{start:<10}{finish:<10}{status}")
    
    print("-"*45)
    print(f"\n✅ Maximum Activities Selected: {len(selected)}")
    print(f"📋 Selected Activities: {[a[0] for a in selected]}")
    
    return selected


def run_activity_selection():
    activities = [
        ("A1", 1, 4),
        ("A2", 3, 5),
        ("A3", 0, 6),
        ("A4", 5, 7),
        ("A5", 3, 9),
        ("A6", 5, 9),
        ("A7", 6, 10),
        ("A8", 8, 11),
        ("A9", 8, 12),
        ("A10", 2, 14),
        ("A11", 12, 16),
    ]
    
    print("\n📌 Activities (Name, Start, Finish):")
    for act in activities:
        print(f"   {act}")
    
    result = activity_selection(activities)
    return result


if __name__ == "__main__":
    run_activity_selection()

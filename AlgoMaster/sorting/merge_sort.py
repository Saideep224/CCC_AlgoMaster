def merge_sort(arr, depth=0):
    """
    Merge Sort - Divide and Conquer
    Time: O(n log n), Space: O(n)
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], depth+1)
    right = merge_sort(arr[mid:], depth+1)
    
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr, low=None, high=None):
    """
    Quick Sort
    Time: O(n log n) avg, O(n²) worst
    Space: O(log n)
    """
    if low is None:
        low = 0
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        pivot_index = partition(arr, low, high)
        quick_sort(arr, low, pivot_index - 1)
        quick_sort(arr, pivot_index + 1, high)
    
    return arr


def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i + 1


def heap_sort(arr):
    """
    Heap Sort
    Time: O(n log n), Space: O(1)
    """
    n = len(arr)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    
    # Extract elements
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    
    return arr


def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def run_sorting():
    import time
    import random
    
    print("\n" + "="*60)
    print("           SORTING ALGORITHMS COMPARISON")
    print("="*60)
    
    # Test with different sizes
    sizes = [100, 500, 1000, 5000]
    
    print(f"\n{'Size':<10}{'Merge Sort':<15}{'Quick Sort':<15}{'Heap Sort'}")
    print("-"*50)
    
    for size in sizes:
        arr = random.sample(range(size * 10), size)
        
        # Merge Sort
        arr1 = arr.copy()
        start = time.time()
        merge_sort(arr1)
        t1 = (time.time() - start) * 1000
        
        # Quick Sort
        arr2 = arr.copy()
        start = time.time()
        quick_sort(arr2)
        t2 = (time.time() - start) * 1000
        
        # Heap Sort
        arr3 = arr.copy()
        start = time.time()
        heap_sort(arr3)
        t3 = (time.time() - start) * 1000
        
        print(f"{size:<10}{t1:<15.3f}{t2:<15.3f}{t3:.3f}")
    
    # Demonstrate with small array
    small_arr = [64, 34, 25, 12, 22, 11, 90, 45]
    print(f"\n📌 Demo with: {small_arr}")
    
    sorted_arr = merge_sort(small_arr.copy())
    print(f"   Merge Sort : {sorted_arr}")
    
    qs_arr = small_arr.copy()
    quick_sort(qs_arr)
    print(f"   Quick Sort : {qs_arr}")
    
    hs_arr = small_arr.copy()
    heap_sort(hs_arr)
    print(f"   Heap Sort  : {hs_arr}")


if __name__ == "__main__":
    run_sorting()

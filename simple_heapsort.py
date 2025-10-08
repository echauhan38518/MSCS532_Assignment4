import random
import time

# -------------------------
# Sorting algorithm implementations
# -------------------------

def heapify(arr, n, i):
    """Helper function to maintain the max-heap property."""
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

def heapsort(arr):
    """In-place Heapsort implementation."""
    n = len(arr)
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    # Extract elements from heap one by one
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        heapify(arr, end, 0)

def merge_sort(arr):
    """Recursive Merge Sort (returns a new sorted list)."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    """Merge helper for Merge Sort."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def quicksort(arr):
    """Randomized Quicksort implementation."""
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return quicksort(less) + equal + quicksort(greater)

# -------------------------
# Benchmarking
# -------------------------

def time_sort(sort_fn, arr):
    """Times the sorting function and ensures correctness."""
    data = arr[:]  # Copy input
    start = time.perf_counter()
    if sort_fn in [merge_sort, quicksort]:
        data = sort_fn(data)
    else:
        sort_fn(data)
    end = time.perf_counter()
    assert data == sorted(arr), f"{sort_fn.__name__} failed!"
    return end - start

def run_benchmarks():
    """Runs benchmarks for all algorithms and input types."""
    sizes = [1000, 5000, 10000]
    algorithms = [heapsort, merge_sort, quicksort]
    distributions = ["random", "sorted", "reversed"]

    print("=== Sorting Algorithm Benchmark ===")
    for n in sizes:
        print(f"\n--- Input size: {n} ---")
        base_random = [random.randint(0, 100000) for _ in range(n)]
        base_sorted = sorted(base_random)
        base_reversed = list(reversed(base_sorted))
        datasets = {
            "random": base_random,
            "sorted": base_sorted,
            "reversed": base_reversed
        }

        for dist_name, data in datasets.items():
            print(f"\nInput: {dist_name}")
            for fn in algorithms:
                t = time_sort(fn, data)
                print(f"{fn.__name__:12s} -> {t:.5f} seconds")

if __name__ == "__main__":
    run_benchmarks()
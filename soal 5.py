import random
import time

# =====================================
# A) NAIVE O(n²)
# =====================================
def countInversionsNaive(arr):
    count = 0
    n = len(arr)

    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                count += 1

    return count


# =====================================
# B) SMART O(n log n) - Merge Sort
# =====================================
def mergeAndCount(left, right):
    merged = []
    i = j = 0
    inv_count = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            inv_count += len(left) - i  # sisa di left adalah inversion
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged, inv_count


def mergeSortAndCount(arr):
    if len(arr) <= 1:
        return arr, 0

    mid = len(arr) // 2
    left, inv_left = mergeSortAndCount(arr[:mid])
    right, inv_right = mergeSortAndCount(arr[mid:])

    merged, inv_merge = mergeAndCount(left, right)

    return merged, inv_left + inv_right + inv_merge


def countInversionsSmart(arr):
    _, count = mergeSortAndCount(arr)
    return count


# =====================================
# UJI & UKUR WAKTU
# =====================================

sizes = [1000, 5000, 10000]

print("Ukuran | Naive Time | Smart Time | Inversion Sama?")
print("---------------------------------------------------")

for size in sizes:
    data = random.sample(range(size * 10), size)

    # NAIVE
    start = time.time()
    inv_naive = countInversionsNaive(data)
    naive_time = time.time() - start

    # SMART
    start = time.time()
    inv_smart = countInversionsSmart(data)
    smart_time = time.time() - start

    print(f"{size:<6} | {naive_time:.4f}s | {smart_time:.4f}s | {inv_naive == inv_smart}")
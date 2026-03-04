import random

# ===============================
# INSERTION SORT (dengan hitung operasi)
# ===============================
def insertionSort(arr):
    arr = arr.copy()
    comparisons = 0
    swaps = 0
    n = len(arr)

    for i in range(1, n):
        value = arr[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if arr[j] > value:
                arr[j + 1] = arr[j]
                swaps += 1
                j -= 1
            else:
                break

        arr[j + 1] = value

    return arr, comparisons, swaps


# ===============================
# SELECTION SORT (dengan hitung operasi)
# ===============================
def selectionSort(arr):
    arr = arr.copy()
    comparisons = 0
    swaps = 0
    n = len(arr)

    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_index]:
                min_index = j

        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
            swaps += 1

    return arr, comparisons, swaps


# ===============================
# HYBRID SORT
# ===============================
def hybridSort(arr, threshold=10):
    if len(arr) <= threshold:
        return insertionSort(arr)
    else:
        return selectionSort(arr)


# ===============================
# PERBANDINGAN OPERASI
# ===============================
sizes = [50, 100, 500]

print("Ukuran | Hybrid Ops | Insertion Ops | Selection Ops")
print("---------------------------------------------------")

for size in sizes:
    data = random.sample(range(1, size * 10), size)

    _, c1, s1 = hybridSort(data)
    _, c2, s2 = insertionSort(data)
    _, c3, s3 = selectionSort(data)

    print(f"{size:<6} | {c1+s1:<10} | {c2+s2:<13} | {c3+s3}")
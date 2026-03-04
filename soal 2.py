def bubbleSort(arr):
    n = len(arr)
    total_comparisons = 0
    total_swaps = 0
    passes_used = 0

    arr = arr.copy()  # agar tidak merusak array asli

    for i in range(n):
        swapped = False
        passes_used += 1
        
        for j in range(0, n - i - 1):
            total_comparisons += 1
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                total_swaps += 1
                swapped = True

        print(f"Pass {passes_used}: {arr}")

        if not swapped:
            break

    return (arr, total_comparisons, total_swaps, passes_used)


# Uji
print("\nInput 1:")
result1 = bubbleSort([5, 1, 4, 2, 8])
print("Hasil:", result1)

print("\nInput 2:")
result2 = bubbleSort([1, 2, 3, 4, 5])
print("Hasil:", result2)
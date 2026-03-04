def findFirst(sortedList, target):
    left = 0
    right = len(sortedList) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2
        
        if sortedList[mid] == target:
            result = mid
            right = mid - 1  # cari lebih ke kiri
        elif sortedList[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result


def findLast(sortedList, target):
    left = 0
    right = len(sortedList) - 1
    result = -1

    while left <= right:
        mid = (left + right) // 2
        
        if sortedList[mid] == target:
            result = mid
            left = mid + 1  # cari lebih ke kanan
        elif sortedList[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return result


def countOccurrences(sortedList, target):
    first = findFirst(sortedList, target)
    
    if first == -1:
        return 0
    
    last = findLast(sortedList, target)
    
    return last - first + 1


# Uji
print(countOccurrences([1, 2, 4, 4, 4, 4, 7, 9, 12], 4))
print(countOccurrences([1, 2, 4, 4, 4, 4, 7, 9, 12], 5))
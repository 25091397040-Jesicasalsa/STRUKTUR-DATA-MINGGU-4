def mergeThreeSortedLists(listA, listB, listC):
    i = j = k = 0
    merged = []

    while i < len(listA) or j < len(listB) or k < len(listC):

        candidates = []

        if i < len(listA):
            candidates.append((listA[i], 'A'))
        if j < len(listB):
            candidates.append((listB[j], 'B'))
        if k < len(listC):
            candidates.append((listC[k], 'C'))

        value, source = min(candidates)
        merged.append(value)

        if source == 'A':
            i += 1
        elif source == 'B':
            j += 1
        else:
            k += 1

    return merged


# TEST
print("\nMerge 3 Sorted Lists:")
print(mergeThreeSortedLists(
    [1, 5, 9],
    [2, 6, 10],
    [3, 4, 7]
))
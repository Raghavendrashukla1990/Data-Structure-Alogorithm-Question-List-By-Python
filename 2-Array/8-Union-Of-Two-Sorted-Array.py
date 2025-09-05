def mergeTwoSortedUnique(a, b):
    """
        Time Complexity: O(n+m)
        Space Complexity: O(results) equivalentely O(n+m) worst case mein agar a and b mein unique element hain isliye O(n+m)
    """
    i, j = 0, 0
    n, m = len(a), len(b)
    results = []

    while i < n and j < m:
        if a[i] == b[j]:
            if not results or results[-1] != a[i]:
                results.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            if not results or results[-1] != a[i]:
                results.append(a[i])
            i += 1
        else:
            if not results or results[-1] != b[j]:
                results.append(b[j])
            j += 1

    while i < n:
        if not results or results[-1] != a[i]:
            results.append(a[i])
        i += 1

    while j < m:
        if not results or results[-1] != b[j]:
            results.append(b[j])
        j += 1

    return results


def mergeTwoSortedArrayBySets(a,b):
    return sorted(list(set(a+b)))

a = [2,2,4,6,6,8] # sorted order
b = [4,4,6] # sorted order

print(mergeTwoSortedUnique(a,b))









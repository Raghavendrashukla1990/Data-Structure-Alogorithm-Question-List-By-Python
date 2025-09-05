def checkArraySorted(nums) -> bool:
    """
    Function to check whether the array is sorted in non-decreasing order.

    Steps:
    1. If array is empty → return False (since no elements to check).
    2. Traverse from index 0 to n-2:
       - If any element nums[i] > nums[i+1], array is not sorted → return False.
    3. If loop completes, return True (array is sorted).

    Time Complexity: O(n)  → we check each pair once
    Space Complexity: O(1) → only variables used
    """
    n = len(nums)
    if n == 0:
        return False   # could also return True depending on definition

    for i in range(0, n-1):
        if nums[i] > nums[i+1]:
            return False
    return True

print(checkArraySorted([3,5,6,8,9,11,20]))   # True (sorted ascending)
print(checkArraySorted([10, 8, 6, 2]))       # False (descending order)
print(checkArraySorted([1, 1, 2, 3]))        # True (non-decreasing, duplicates allowed)
print(checkArraySorted([]))                  # False (empty array case)


def removeDuplicatesSortedArray(nums) -> int:
    """
    Function to remove duplicates from a sorted array in-place.

    Steps:
    1. If array empty, return 0.
    2. Use two pointers:
       - storedIndexValue: position where next unique element will be stored.
       - currentValue: last unique element seen.
    3. Traverse the array:
       - If current element != currentValue → it's unique
           → update storedIndexValue, place element there.
    4. (Optional) Replace remaining positions with "_" for clarity.
    5. Return storedIndexValue + 1 (number of unique elements).

    Time Complexity: O(n)
    Space Complexity: O(1)  (in-place)
    """
    n = len(nums)
    if n == 0:
        return 0

    storedIndexValue = 0
    currentValue = nums[0]

    for i in range(1, n):
        if currentValue != nums[i]:
            storedIndexValue += 1
            nums[storedIndexValue] = nums[i]
            currentValue = nums[i]

    # Optional: fill remaining slots with "_"
    for j in range(storedIndexValue+1, n):
        nums[j] = "_"

    return storedIndexValue + 1

nums = [0,0,1,1,1,2,2,3,3,4]
k = removeDuplicatesSortedArray(nums)
print("k =", k)          # k = 5
print("nums =", nums)    # nums = [0, 1, 2, 3, 4, '_', '_', '_', '_', '_']

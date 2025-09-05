def findLargestElementArray(nums):
    """
    Function to find the largest element in an array.

    Steps:
    1. If array is empty, return -1 (no element present).
    2. Assume first element is largest initially.
    3. Traverse the array and update largest whenever we find a bigger element.
    
    Time Complexity: O(n)  (we check each element once)
    Space Complexity: O(1) (only a few variables used)
    """

    n = len(nums)
    if n == 0:
        return -1   # empty array case

    largest = nums[0]   # assume first element is largest
    # NOTE : larget should not be taken as zero because of if all the list value is negative so we can not find

    for i in range(1, n):   # start from 1 because 0th already taken
        if nums[i] > largest:
            largest = nums[i]

    return largest

print(findLargestElementArray([3, 5, 1, 9, 2]))  # 9
print(findLargestElementArray([-5, -8, -1, -7]))  # -1
print(findLargestElementArray([]))  # -1


def moveZero(nums):
    """
    Move all zeroes to the end of the list while maintaining
    the relative order of non-zero elements.

    Steps:
    1. Traverse nums with pointer i.
    2. If nums[i] != 0, place it at nums[currentIndex] and increment currentIndex.
    3. After placing all non-zero elements, fill remaining slots with 0.
    
    Time Complexity: O(n)
    Space Complexity: O(1) (in-place)
    """
    n = len(nums)
    currentIndex = 0

    # Step 1: Shift non-zero elements forward
    for i in range(n):
        if nums[i] != 0:
            nums[currentIndex] = nums[i]
            currentIndex += 1

    # Step 2: Fill remaining positions with 0
    for j in range(currentIndex, n):
        nums[j] = 0

    return nums


nums = [0, 1, 0, 3, 12]
print(moveZero(nums))  
# Output: [1, 3, 12, 0, 0]

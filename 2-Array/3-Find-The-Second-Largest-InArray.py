def findSecondLargestValue(nums) -> list:
    """
    Function to find the largest and second largest element in an array.

    Steps:
    1. If array has less than 2 elements, return [-1].
    2. Initialize largest and second largest properly.
    3. Traverse array:
       - If current > largest → update second largest = largest, largest = current
       - Else if current < largest but current > second largest → update second largest
    4. Return [largest, second largest]
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    
    n = len(nums)
    if n < 2:
        return [-1]  # Not enough elements for second largest
    
    # Initialize largest and second largest
    largest = float('-inf')
    slargest = float('-inf')

    for i in range(n):
        if nums[i] > largest:
            slargest, largest = largest, nums[i]
        elif nums[i] < largest and nums[i] > slargest:
            slargest = nums[i]

    return [largest, slargest if slargest != float('-inf') else -1]


print(findSecondLargestValue([55,32,97,-55,45,32,88,21])) # [97, 88]
print(findSecondLargestValue([5])) # [-1]
print(findSecondLargestValue([7,7,7,7])) # [7, -1]  (no second largest)


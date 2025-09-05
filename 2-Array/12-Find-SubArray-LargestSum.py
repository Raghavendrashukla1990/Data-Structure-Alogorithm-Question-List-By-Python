def findSubArrayLargestSum_BruteForce(nums):
    """
    Brute Force Approach:
    ---------------------
    - Generate all possible subarrays using two loops.
    - For each subarray, calculate the sum.
    - Keep track of the maximum sum found so far.

    Time Complexity  : O(n^2)  (two nested loops)
    Space Complexity : O(1)

    Example:
    nums = [5, 4, -1, 7, 8]
    Possible subarrays → sums
    [5], [5,4], [5,4,-1], [5,4,-1,7], [5,4,-1,7,8]...
    Max sum = 23
    """

    currentSum = 0
    totalSum = float("-inf")
    n = len(nums)

    for i in range(n):
        currentSum = 0  # reset for each starting point
        for j in range(i, n):
            currentSum = currentSum + nums[j]
            totalSum = max(currentSum, totalSum)

    return totalSum

def findSubArrayLargestSum_OptimalWay(nums):
    """
    Optimal Approach (Kadane's Algorithm):
    --------------------------------------
    - Traverse the array once.
    - Keep a running sum (`currentSum`).
    - If currentSum becomes negative, reset it to 0
        (because negative sum will not help in future).
    - Track the maximum sum found so far in `totalSum`.

    Time Complexity  : O(n)   (single traversal)
    Space Complexity : O(1)

    Example:
    nums = [5, 4, -1, 7, 8]
    Running sums:
        5 → 9 → 8 → 15 → 23
    Max sum = 23
    """

    currentSum = 0
    totalSum = float("-inf")

    for num in nums:
        currentSum = currentSum + num
        totalSum = max(totalSum, currentSum)
        
        if currentSum < 0:  # reset when running sum is negative
            currentSum = 0

    return totalSum

nums = [5, 4, -1, 7, 8]
print(findSubArrayLargestSum_BruteForce(nums))  # Output: 23
print(findSubArrayLargestSum_OptimalWay(nums)) # Output: 23

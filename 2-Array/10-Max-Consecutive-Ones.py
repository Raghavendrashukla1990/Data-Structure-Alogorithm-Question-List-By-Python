def maxConsecutiveOnes(nums):
    """
    Problem:
    --------
    Given a binary array (consisting of only 0s and 1s), 
    find the maximum number of consecutive 1's in it.

    Approach:
    ---------
    - Traverse the array once (O(n)).
    - Keep two counters:
        1. currentOnesCount → count current streak of 1's.
        2. maxOnes → keep track of maximum streak found so far.
    - If element = 1 → increase current count.
    - If element = 0 → reset current count and update max.
    - At the end → return max of (current streak, max streak).

    Time Complexity: O(n)   → single pass through array
    Space Complexity: O(1)  → only a few variables used
    """

    maxOnes = 0               # stores maximum consecutive ones
    currentOnesCount = 0      # stores current streak of ones

    for i in nums:
        if i == 1:
            currentOnesCount += 1   # continue streak
        else:
            maxOnes = max(currentOnesCount, maxOnes)  # update max
            currentOnesCount = 0                      # reset streak

    # return the maximum between last streak and overall max
    return max(currentOnesCount, maxOnes)


# Example usage:
nums = [1, 1, 0, 1, 1, 1]
print(maxConsecutiveOnes(nums))  # Output: 3

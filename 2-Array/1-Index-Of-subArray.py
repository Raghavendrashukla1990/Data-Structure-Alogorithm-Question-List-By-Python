"""
Question : Given an array arr[] containing only non-negative integers, your task is to find a continuous subarray (a contiguous sequence of elements) whose sum equals a specified value target. You need to return the 1-based indices of the leftmost and rightmost elements of this subarray. You need to find the first subarray whose sum is equal to the target.
Note: If no such array is possible then, return [-1].
"""
def subarraySum(arr, target):
    """
    Brute Force Approach:
    ----------------------
    - Try all possible subarrays starting at index i and ending at index j.
    - Keep track of the sum for each subarray.
    - If any subarray sum == target, return its indices (1-based).

    Time Complexity: O(n^2)  -> Two nested loops
    Space Complexity: O(1)   -> Only sum variable used
    """
    n = len(arr)
    for i in range(n):            # start index
        sum = 0
        for j in range(i, n):     # end index
            sum += arr[j]
            if sum == target:
                return [i+1, j+1] # 1-based index
    return [-1]


def subarraySumSlidingWindow(arr, target):
    """
    Sliding Window Approach:
    -------------------------
    - Maintain a window [start, end] and its sum.
    - Expand window by adding arr[end].
    - If sum > target, shrink window from the left (increase start).
    - If sum == target, return indices.
    - Works because array contains only non-negative integers.

    Time Complexity: O(n)  -> Each element is added/removed at most once
    Space Complexity: O(1) -> Only constant variables used
    """
    n = len(arr)
    start = 0
    curr_sum = 0

    for end in range(n):
        curr_sum += arr[end]

        # Shrink the window if sum > target
        while curr_sum > target and start <= end:
            curr_sum -= arr[start]
            start += 1

        # Check if sum == target
        if curr_sum == target:
            return [start+1, end+1]  # 1-based index

    return [-1]


# Example
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 12
print("Brute Force Result:", subarraySum(arr, target))
print("Sliding Window Result:", subarraySumSlidingWindow(arr, target))


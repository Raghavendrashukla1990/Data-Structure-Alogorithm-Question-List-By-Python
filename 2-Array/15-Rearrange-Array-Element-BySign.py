"""
You are given a 0-indexed integer array nums of even length consisting of an equal number of positive and negative integers.
You should return the array of nums such that the the array follows the given conditions:

1. Every consecutive pair of integers have opposite signs.
2. For all integers with the same sign, the order in which they were present in nums is preserved.
3. The rearranged array begins with a positive integer.

Return the modified array after rearranging the elements to satisfy the aforementioned conditions.
"""

def rearrangeArray(nums):
    """
    Approach:
    - Create an empty result array of same size.
    - Maintain two pointers:
        - one for positive numbers (starting at index 0)
        - one for negative numbers (starting at index 1)
    - Traverse the original array, place each element at the correct position.
    - Positive numbers go at even indices, negative numbers go at odd indices.

    Time Complexity: O(n)  → one pass through nums
    Space Complexity: O(n) → extra array of size n
    
    Example:
    Input:  [3, 1, -2, -5, 2, -4]
    Output: [3, -2, 1, -5, 2, -4]
    """

    n = len(nums)
    result = [0] * n

    pos_index, neg_index = 0, 1
    for num in nums:
        if num > 0:
            result[pos_index] = num
            pos_index += 2
        else:
            result[neg_index] = num
            neg_index += 2

    return result


nums = [3, 1, -2, -5, 2, -4]
print(rearrangeArray(nums))

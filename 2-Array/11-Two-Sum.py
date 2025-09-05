def twoSum(nums, target):
    """
    Problem:
    --------
    Given an array of integers (nums) and a target value,
    return the indices of the two numbers such that they add up to the target.

    Approach:
    ---------
    - Use a Hash Map (dictionary in Python) to store numbers and their indices.
    - Traverse the array:
        1. For each number nums[i], calculate remainder = target - nums[i].
        2. If remainder is already in hash_map → means we found the pair.
            Return [index of remainder, current index i].
        3. Otherwise, store the current number with its index in hash_map.
    - If no such pair is found (in this case always guaranteed by problem),function will return None.

    Example:
    --------
    nums = [5, 9, 1, 2, 4, 15, 6, 3], target = 24
    → 9 + 15 = 24 → returns [1, 5]

    Time Complexity: O(n)   → single pass through array
    Space Complexity: O(n)  → extra hash map storage
    """

    "I solve Two Sum in O(n) using a hash map. While traversing, I calculate target - nums[i]. If it already exists in the hash map, I immediately return the pair of indices. Otherwise, I store the current number with its index in the hash map. This avoids nested loops and is optimal."

    hash_map = dict()  # to store number → index mapping
    
    for i in range(len(nums)):
        rem = target - nums[i]  # what value do we need?
        
        # check if we already saw that value
        if rem in hash_map:
            return [hash_map[rem], i]
        
        # store the current number with its index
        hash_map[nums[i]] = i


# Example usage:
nums = [5, 9, 1, 2, 4, 15, 6, 3]
target = 24
print(twoSum(nums, target))  # Output: [1, 5]


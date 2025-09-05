def rotateArray(nums, t) -> list:
    """
    Rotate the array 'nums' to the right by 't' steps.

    Steps:
    1. Normalize t using modulo: t = t % n
       (because rotating n or multiple of n times gives same array).
    2. Slice and join:
       - nums[-t:] → last t elements
       - nums[:-t] → first n-t elements
    3. Update nums in-place using nums[:] assignment.

    Time Complexity: O(n)
    Space Complexity: O(n) (slicing creates new arrays)
    """
    n = len(nums)
    if n == 0:
        return nums

    t = t % n
    if t == 0:
        return nums

    nums[:] = nums[-t:] + nums[:-t]
    return nums

print(rotateArray([5,-2,3,9,0,6,10,7], 3))
# Output: [0, 6, 10, 7, 5, -2, 3, 9]
print(rotateArray([1,2,3,4,5], 7))
# Output: [4, 5, 1, 2, 3]  (since 7 % 5 = 2)

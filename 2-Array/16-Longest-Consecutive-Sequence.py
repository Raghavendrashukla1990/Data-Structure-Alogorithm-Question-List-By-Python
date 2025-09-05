"""
Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.
You must write an algorithm that runs in O(n) time.

Example 1:

Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
Example 2:

Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
Example 3:

Input: nums = [1,0,1,2]
Output: 3
"""

def bruteForceSolution(nums):
    nums_set = sorted(set(nums))
    longest = 1
    currentLongest = 1
    for i in range(1,len(nums_set)):
        if nums_set[i]-1 == nums_set[i-1]:
            currentLongest += 1
            longest = max(currentLongest,longest)    
        else:
            currentLongest = 1
    return longest
        
nums = [100,4,200,1,3,2,300,400,500]
print(bruteForceSolution(nums))

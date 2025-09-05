def findMissingNumber1(nums):
    n = len(nums)
    for i in range(0,n+1):
        if i not in nums:
            return i
    return -1


def findMissingNumber2(nums):
    n = len(nums)
    total = n * (n+1)/2
    return int(total - sum(nums))

nums = [9,6,4,2,3,5,7,0,1]
print(findMissingNumber1(nums))
print(findMissingNumber2(nums))

"""
Palindrome Check Problem
------------------------
A palindrome is a string that reads the same forward and backward.

Examples:
- "aba" -> Palindrome
- "abba" -> Palindrome
- "abc" -> Not a palindrome

We will solve this problem in two ways:
1. Iterative approach (using loop)
2. Recursive approach (using recursion)
"""


# --------------------------
# Method 1: Iterative Approach
# --------------------------
def checkPalindrome(s: str) -> bool:
    """
    Check if a string is a palindrome using a loop.

    Parameters:
        s (str): input string
    
    Returns:
        bool: True if string is palindrome, otherwise False

    Time Complexity: O(N)
        - We only traverse half of the string (left and right pointers meet in the middle)
    Space Complexity: O(1)
        - No extra memory used except variables
    """
    n = len(s)
    left = 0
    right = n - 1

    # Compare characters from both ends
    while left <= right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1

    return True


# --------------------------
# Method 2: Recursive Approach
# --------------------------
def checkPalindromeByRecursion(s: str, left: int, right: int) -> bool:
    """
    Check if a string is a palindrome using recursion.

    Parameters:
        s (str): input string
        left (int): left index
        right (int): right index

    Returns:
        bool: True if string is palindrome, otherwise False

    Time Complexity: O(N)
        - We check one pair of characters in each recursive call
    Space Complexity: O(N)
        - Recursive function calls add up to the call stack
    """

    # Base case: when left crosses or meets right → string checked completely
    if left >= right:
        return True

    # If mismatch found
    if s[left] != s[right]:
        return False

    # Recursive call for inner substring
    return checkPalindromeByRecursion(s, left + 1, right - 1)


# --------------------------
# Driver Code
# --------------------------
if __name__ == "__main__":
    s = "aba"
    print("Iterative check:", checkPalindrome(s))                 # True
    print("Recursive check:", checkPalindromeByRecursion(s, 0, len(s) - 1))  # True


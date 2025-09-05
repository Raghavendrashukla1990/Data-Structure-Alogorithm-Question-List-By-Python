"""
Fibonacci Series Problem
------------------------
The Fibonacci sequence is defined as:
F(0) = 0
F(1) = 1
F(n) = F(n-1) + F(n-2)  for n > 1

Example: 0, 1, 1, 2, 3, 5, 8, 13, ...
"""

# --------------------------
# Method 1: Iterative Approach
# --------------------------
def fiboByIterative(N: int):
    """
    Print Fibonacci series using iteration.

    Parameters:
        N (int): number of terms to print

    Returns:
        None (prints the sequence)
    
    Time Complexity: O(N)
    Space Complexity: O(1)
    """
    if N <= 0:
        return
    
    first, second = 0, 1
    print(first, end=", ")
    
    if N > 1:
        print(second, end=", ")
    
    # Print remaining N-2 terms
    for _ in range(N - 2):
        last = first + second
        print(last, end=", ")
        first, second = second, last
    print()


# --------------------------
# Method 2: Recursive Approach
# --------------------------
def fiboByRecursion(n: int) -> int:
    """
    Return nth Fibonacci number using recursion.

    Parameters:
        n (int): index of Fibonacci number

    Returns:
        int: nth Fibonacci number
    
    Time Complexity: O(2^N)  (very slow for large N)
    Space Complexity: O(N)   (stack frames due to recursion)
    """
    if n == 0 or n == 1:
        return n
    return fiboByRecursion(n - 1) + fiboByRecursion(n - 2)


# Wrapper to print full series using recursion
def printFiboByRecursion(N: int):
    """
    Print first N Fibonacci numbers using recursion.
    """
    for i in range(N):
        print(fiboByRecursion(i), end=", ")
    print()


# --------------------------
# Driver Code
# --------------------------
if __name__ == "__main__":
    print("Iterative Fibonacci (first 10 terms):")
    fiboByIterative(10)

    print("\nRecursive Fibonacci (first 10 terms):")
    printFiboByRecursion(10)

    print("\n10th Fibonacci number (using recursion):", fiboByRecursion(10))

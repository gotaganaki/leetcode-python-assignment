#!/usr/bin/env python
# coding: utf-8

# In[1]:


class Solution:

  def isPalindrome(self, x: int) -> bool:
    if x < 0 or (x % 10 == 0 and x != 0):
      return False

    reversed_half = 0
    while x > reversed_half:
      reversed_half = reversed_half * 10 + x % 10
      x //= 10

    return x == reversed_half or x == reversed_half // 10


# --- Test Runner for Jupyter Notebook ---
solver = Solution()

test_cases = [
    (121, True),  # Example 1: Odd-length palindrome
    (-121, False),  # Example 2: Negative number
    (10, False),  # Example 3: Ends in zero
    (0, True),  # Edge case: Single digit zero
    (7, True),  # Edge case: Single digit positive
    (1221, True),  # Edge case: Even-length palindrome
    (12345, False),  # Edge case: Standard non-palindrome
    (2147483647, False),  # Edge case: Max 32-bit signed integer
]

for x, expected in test_cases:
  result = solver.isPalindrome(x)
  status = "✅ PASS" if result == expected else "❌ FAIL"
  print(f"{status} | Input: {x:<12} | Output: {result:<5} | Expected: {expected}")


# In[ ]:





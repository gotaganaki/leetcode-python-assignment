#!/usr/bin/env python
# coding: utf-8

# In[1]:


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        memo = {}

        def dp(i: int, j: int) -> bool:
            if (i, j) in memo:
                return memo[(i, j)]
            
            if j == len(p):
                return i == len(s)
            
            first_match = i < len(s) and (p[j] == s[i] or p[j] == '.')
            
            if j + 1 < len(p) and p[j + 1] == '*':
                ans = dp(i, j + 2) or (first_match and dp(i + 1, j))
            else:
                ans = first_match and dp(i + 1, j + 1)
                
            memo[(i, j)] = ans
            return ans

        return dp(0, 0)

# --- Test Suite ---
def run_tests():
    sol = Solution()
    test_cases = [
        # (s, p, expected)
        ("aa", "a", False),               # Example 1: Partial match fails
        ("aa", "a*", True),               # Example 2: '*' repeats 'a'
        ("ab", ".*", True),               # Example 3: '.*' matches anything
        ("aab", "c*a*b", True),           # Edge case: 'c*' matches zero 'c's
        ("mississippi", "mis*is*p*.", False), # Complex mismatch
        ("", ".*", True),                 # Edge case: Empty string with '.*'
        ("", "a*b*c*", True),             # Edge case: Empty string with multiple '*'
        ("ab", ".*c", False),             # Edge case: Trailing character mismatch
        ("aaa", "a*a", True),             # Edge case: Backtracking required
    ]
    
    for idx, (s, p, expected) in enumerate(test_cases, 1):
        result = sol.isMatch(s, p)
        status = "PASS" if result == expected else f"FAIL (Expected {expected}, got {result})"
        print(f"Test {idx}: s='{s}', p='{p}' -> {status}")

run_tests()


# In[ ]:





#!/usr/bin/env python
# coding: utf-8

# In[1]:


def longest_palindrome(s: str) -> str:
    if not s:
        return ""
    
    start = 0
    max_len = 0
    
    def expand_around_center(left: int, right: int) -> int:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return right - left - 1
    
    for i in range(len(s)):
        len1 = expand_around_center(i, i)
        len2 = expand_around_center(i, i + 1)
        
        curr_max = max(len1, len2)
        if curr_max > max_len:
            max_len = curr_max
            start = i - (curr_max - 1) // 2
            
    return s[start : start + max_len]

# --- Test Cases ---
test_cases = [
    ("babad", ["bab", "aba"]),      # Example 1: Multiple valid outputs
    ("cbbd", ["bb"]),               # Example 2: Even-length palindrome
    ("a", ["a"]),                   # Edge case: Single character
    ("ac", ["a", "c"]),             # Edge case: No palindrome > 1
    ("racecar", ["racecar"]),       # Entire string is an odd palindrome
    ("abba", ["abba"]),             # Entire string is an even palindrome
    ("12321abc", ["12321"]),        # Alphanumeric constraint check
    ("aaaa", ["aaaa"]),             # All identical characters
    ("abcda", ["a", "b", "c", "d"]) # Matching ends, not a palindrome
]

# Run and verify all test cases
for idx, (input_str, expected_outputs) in enumerate(test_cases, 1):
    result = longest_palindrome(input_str)
    status = "✅ PASS" if result in expected_outputs else "❌ FAIL"
    print(f"Test {idx}: Input='{input_str}' | Output='{result}' | Expected={expected_outputs} -> {status}")


# In[ ]:





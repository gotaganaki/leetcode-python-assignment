#!/usr/bin/env python
# coding: utf-8

# In[1]:


class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2**31 - 1  # 2147483647
        INT_MIN = -2**31     # -2147483648
        
        n = len(s)
        i = 0
        
        # 1. Ignore leading whitespace
        while i < n and s[i] == ' ':
            i += 1
            
        if i == n:
            return 0
            
        # 2. Determine sign
        sign = 1
        if s[i] == '-':
            sign = -1
            i += 1
        elif s[i] == '+':
            i += 1
            
        # 3. Convert digits manually
        result = 0
        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')
            
            # 4. Clamp to 32-bit signed integer range
            if result > (INT_MAX - digit) // 10:
                return INT_MAX if sign == 1 else INT_MIN
                
            result = result * 10 + digit
            i += 1
            
        return sign * result

# --- Test Cases Runner ---
solver = Solution()

test_cases = [
    ("42", 42),
    ("   -042", -42),
    ("1337c0d3", 1337),
    ("0-1", 0),
    ("words and 987", 0),
    ("", 0),                          # Empty string
    ("   ", 0),                       # Only spaces
    ("+-12", 0),                      # Multiple signs
    ("-91283472332", -2147483648),    # Underflow (clamped to INT_MIN)
    ("91283472332", 2147483647),      # Overflow (clamped to INT_MAX)
    ("2147483648", 2147483647),       # Exact boundary + 1
    ("-2147483648", -2147483648),     # Exact negative boundary
    ("3.14159", 3),                   # Stops at decimal point
    ("  +0 123", 0)                   # Stops at space after zero
]

print(f"{'Input':<18} | {'Expected':<12} | {'Actual':<12} | {'Status'}")
print("-" * 55)

for s, expected in test_cases:
    actual = solver.myAtoi(s)
    status = "✅ PASS" if actual == expected else "❌ FAIL"
    print(f"{repr(s):<18} | {expected:<12} | {actual:<12} | {status}")


# In[ ]:





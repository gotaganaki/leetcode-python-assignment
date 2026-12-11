#!/usr/bin/env python
# coding: utf-8

# In[1]:


class Solution:
    def romanToInt(self, s: str) -> int:
        roman_map = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }
        
        total = 0
        n = len(s)
        
        for i in range(n):
            current_val = roman_map[s[i]]
            
            # Subtract if a smaller numeral precedes a larger one
            if i + 1 < n and current_val < roman_map[s[i + 1]]:
                total -= current_val
            else:
                total += current_val
                
        return total

# --- Test Cases Runner ---
solver = Solution()

test_cases = [
    ("III", 3),             # Example 1
    ("LVIII", 58),          # Example 2
    ("MCMXCIV", 1994),      # Example 3
    ("I", 1),               # Minimum constraint
    ("MMMCMXCIX", 3999),    # Maximum constraint
    ("IV", 4),              # Subtraction case: 4
    ("IX", 9),              # Subtraction case: 9
    ("XL", 40),             # Subtraction case: 40
    ("XC", 90),             # Subtraction case: 90
    ("CD", 400),            # Subtraction case: 400
    ("CM", 900),            # Subtraction case: 900
    ("DCXXI", 621),         # Standard descending order
    ("MDCCCLXXXIV", 1884)   # Long valid string (11 chars)
]

print(f"{'Input':<15} | {'Expected':<10} | {'Actual':<10} | {'Status'}")
print("-" * 50)

for s, expected in test_cases:
    actual = solver.romanToInt(s)
    status = "✅ PASS" if actual == expected else "❌ FAIL"
    print(f"{repr(s):<15} | {expected:<10} | {actual:<10} | {status}")


# In[ ]:





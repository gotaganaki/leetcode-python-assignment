#!/usr/bin/env python
# coding: utf-8

# In[1]:


class Solution:
    def intToRoman(self, num: int) -> str:
        value_symbols = [
            (1000, "M"),
            (900,  "CM"),
            (500,  "D"),
            (400,  "CD"),
            (100,  "C"),
            (90,   "XC"),
            (50,   "L"),
            (40,   "XL"),
            (10,   "X"),
            (9,    "IX"),
            (5,    "V"),
            (4,    "IV"),
            (1,    "I"),
        ]
        
        roman = []
        
        for value, symbol in value_symbols:
            if num == 0:
                break
            count, num = divmod(num, value)
            roman.append(symbol * count)
            
        return "".join(roman)

# --- Test Cases Execution ---
def run_tests():
    solver = Solution()
    
    test_cases = [
        # (Input num, Expected output, Description)
        (3749, "MMMDCCXLIX", "Example 1: Mixed thousands, hundreds, 40, and 9"),
        (58, "LVIII", "Example 2: Standard additive symbols"),
        (1994, "MCMXCIV", "Example 3: Multiple subtractive forms (900, 90, 4)"),
        (1, "I", "Constraint Min: Lower boundary (1)"),
        (3999, "MMMCMXCIX", "Constraint Max: Upper boundary (3999)"),
        (4, "IV", "Subtractive Check: 4"),
        (9, "IX", "Subtractive Check: 9"),
        (40, "XL", "Subtractive Check: 40"),
        (90, "XC", "Subtractive Check: 90"),
        (400, "CD", "Subtractive Check: 400"),
        (900, "CM", "Subtractive Check: 900"),
        (49, "XLIX", "Trap Check: 49 must be XLIX, not IL"),
        (99, "XCIX", "Trap Check: 99 must be XCIX, not IC"),
        (1000, "M", "Exact Power of 10: 1000")
    ]
    
    for i, (num, expected, desc) in enumerate(test_cases, 1):
        result = solver.intToRoman(num)
        assert result == expected, f"Test {i} ({desc}) FAILED: Input {num} -> Expected '{expected}', got '{result}'"
        print(f"✅ Test {i:02d} Passed: {desc} ({num} -> '{result}')")
        
    print("\n🎉 All 14 test cases passed successfully!")

# Run the suite
run_tests()


# In[ ]:





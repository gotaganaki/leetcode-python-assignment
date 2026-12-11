#!/usr/bin/env python
# coding: utf-8

# In[1]:


from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        
        for i in range(len(strs[0])):
            char = strs[0][i]
            for s in strs[1:]:
                if i == len(s) or s[i] != char:
                    return strs[0][:i]
                    
        return strs[0]

# --- Test Cases Runner ---
solver = Solution()

test_cases = [
    (["flower", "flow", "flight"], "fl"),        # Example 1
    (["dog", "racecar", "car"], ""),             # Example 2
    (["a"], "a"),                                # Single string
    ([""], ""),                                  # Single empty string
    (["", "b"], ""),                             # Empty string in list
    (["ab", "a"], "a"),                          # First string is longer than subsequent
    (["cir", "car"], "c"),                       # Mismatch in middle, match at end
    (["interspecies", "interstellar", "interstate"], "inters"),
    (["same", "same", "same"], "same"),          # All identical strings
    (["prefix", "pre", "presume"], "pre")        # Shortest string is the full prefix
]

print(f"{'Input':<42} | {'Expected':<10} | {'Actual':<10} | {'Status'}")
print("-" * 78)

for strs, expected in test_cases:
    actual = solver.longestCommonPrefix(strs)
    status = "✅ PASS" if actual == expected else "❌ FAIL"
    print(f"{str(strs):<42} | {repr(expected):<10} | {repr(actual):<10} | {status}")


# In[ ]:





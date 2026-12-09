#!/usr/bin/env python
# coding: utf-8

# In[1]:


from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        max_water = 0
        
        while left < right:
            width = right - left
            if height[left] < height[right]:
                current_water = height[left] * width
                left += 1
            else:
                current_water = height[right] * width
                right -= 1
                
            if current_water > max_water:
                max_water = current_water
                
        return max_water

# --- Test Cases Execution ---
def run_tests():
    solver = Solution()
    
    test_cases = [
        # (Input height array, Expected output, Description)
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49, "Example 1: Standard mixed heights"),
        ([1, 1], 1, "Example 2: Minimum length array"),
        ([0, 0, 0, 0], 0, "Edge Case: All zero heights"),
        ([0, 5, 0, 5, 0], 10, "Edge Case: Zeros on outer boundaries"),
        ([5, 5, 5, 5, 5], 20, "Edge Case: Uniform heights"),
        ([1, 2, 3, 4, 5], 6, "Edge Case: Strictly increasing"),
        ([5, 4, 3, 2, 1], 6, "Edge Case: Strictly decreasing"),
        ([10000] * 100000, 10000 * 99999, "Constraint Test: Max n (10^5) and max height (10^4)")
    ]
    
    for i, (heights, expected, desc) in enumerate(test_cases, 1):
        result = solver.maxArea(heights)
        assert result == expected, f"Test {i} ({desc}) FAILED: Expected {expected}, got {result}"
        print(f"✅ Test {i} Passed: {desc} -> Output: {result}")
        
    print("\n🎉 All test cases passed successfully!")

# Run the suite
run_tests()


# In[ ]:





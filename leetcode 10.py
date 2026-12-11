#!/usr/bin/env python
# coding: utf-8

# In[1]:


from typing import List

class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        n = len(nums)
        closest_sum = nums[0] + nums[1] + nums[2]
        
        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            left, right = i + 1, n - 1
            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]
                
                if current_sum == target:
                    return current_sum
                    
                if abs(current_sum - target) < abs(closest_sum - target):
                    closest_sum = current_sum
                    
                if current_sum < target:
                    left += 1
                else:
                    right -= 1
                    
        return closest_sum

# --- Test Cases Runner ---
solver = Solution()

test_cases = [
    ([-1, 2, 1, -4], 1, 2),                 # Example 1: -1 + 2 + 1 = 2
    ([0, 0, 0], 1, 0),                      # Example 2: 0 + 0 + 0 = 0
    ([1, 1, 1, 0], -100, 2),                # Large negative target
    ([1, 1, 1, 0], 100, 3),                 # Large positive target
    ([4, 0, 5, -5, 3, 3, 0, -4, -5], -2, -2), # Exact match with duplicates
    ([-1000, -1000, -1000], 10000, -3000),  # Extreme constraint values
    ([1, 2, 4, 8, 16, 32, 64, 128], 82, 82) # Powers of 2 exact sum (2 + 16 + 64)
]

print(f"{'Input (nums, target)':<42} | {'Expected':<8} | {'Actual':<8} | {'Status'}")
print("-" * 78)

for nums, target, expected in test_cases:
    actual = solver.threeSumClosest(nums.copy(), target)
    status = "✅ PASS" if actual == expected else "❌ FAIL"
    input_str = f"{nums}, {target}"
    if len(input_str) > 39:
        input_str = f"{nums[:4]}..., {target}"
    print(f"{input_str:<42} | {expected:<8} | {actual:<8} | {status}")


# In[ ]:





#!/usr/bin/env python
# coding: utf-8

# In[1]:


from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        n = len(nums)
        
        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    res.append([nums[i], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                    
        return res

# --- Test Cases Runner ---
solver = Solution()

test_cases = [
    ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),  # Example 1
    ([0, 1, 1], []),                                      # Example 2
    ([0, 0, 0], [[0, 0, 0]]),                             # Example 3
    ([0, 0, 0, 0], [[0, 0, 0]]),                          # Multiple zeros (no duplicates)
    ([1, 2, 3, 4], []),                                   # All positive
    ([-4, -3, -2, -1], []),                               # All negative
    ([-2, 0, 0, 2, 2], [[-2, 0, 2]]),                     # Duplicate left/right pairs
    ([-1, 0, 1, 0], [[-1, 0, 1]]),                        # Extra zero
    ([-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6], 
     [[-4, -2, 6], [-4, 0, 4], [-4, 1, 3], [-4, 2, 2], [-2, -2, 4], [-2, 0, 2]])
]

print(f"{'Input':<35} | {'Status'} | {'Output'}")
print("-" * 80)

for nums, expected in test_cases:
    # Pass a copy so input printing stays clean
    actual = solver.threeSum(nums.copy())
    # Normalize order for accurate comparison
    actual_sorted = sorted([sorted(triplet) for triplet in actual])
    expected_sorted = sorted([sorted(triplet) for triplet in expected])
    
    status = "✅ PASS" if actual_sorted == expected_sorted else "❌ FAIL"
    input_str = str(nums) if len(str(nums)) <= 32 else str(nums[:6])[:-1] + ", ...]"
    print(f"{input_str:<35} | {status} | {actual}")


# In[ ]:





class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Case 1: Max product from 3 original elements
        nums.sort()
        orig_max = max(
            nums[-1] * nums[-2] * nums[-3],
            nums[0] * nums[1] * nums[-1]
        )
        
        # Case 2: Max product using 2 original elements + replacement (x = +-10^5)
        # Choose two elements with the largest absolute values
        sorted_by_abs = sorted(nums, key=abs)
        replaced_max = abs(sorted_by_abs[-1]) * abs(sorted_by_abs[-2]) * 100000
        
        return max(orig_max, replaced_max)
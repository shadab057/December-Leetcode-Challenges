class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            minimum = maximum = nums[i]

            for j in range(i, n):
                minimum = min(minimum, nums[j])
                maximum = max(maximum, nums[j])

                ans += maximum - minimum

        return ans
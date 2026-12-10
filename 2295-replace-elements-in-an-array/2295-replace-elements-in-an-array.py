class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Store each number's current index
        pos = {num: i for i, num in enumerate(nums)}

        for x, y in operations:
            # Find the index of x
            idx = pos[x]

            # Replace x with y
            nums[idx] = y

            # Update the index mapping
            pos[y] = idx
            del pos[x]

        return nums

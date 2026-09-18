class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numa = {}
        ans = []
        for i in range(len(nums)):
            numa[nums[i]] = i
        for i in range(len(nums)):
            ans = [i]
            difference = target - nums[i]
            for c in numa:
                if numa[c] != i and difference == c:
                    return ans + [numa[c]]

        
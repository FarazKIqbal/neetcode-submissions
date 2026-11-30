class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seta = {} 
        for i in range(len(nums)):
            seta[nums[i]] = i
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in seta and seta[diff] != i:
                return [i,seta[diff]]
        return
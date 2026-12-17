class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        #ans = [0] * len(nums)
        #for i in range(len(nums)):
            #ans[i] = nums[i]
        ans = nums * 2
        return ans
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSub = nums[0] #cccan't be 0,
        curSum = 0 
        for n in nums: # for each num in nums
            if curSum <0:
                curSum = 0
            curSum +=n
            maxSub = max(maxSub, curSum)
        return maxSub
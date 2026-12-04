class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:

        prev = None
        final = 0
        local = 0
        for num in nums:
            if not prev:
                local = 1
            elif prev<num:
                local+=1

            else:
                final = max(local,final)
                local = 0
            prev = num
        return final
        

class Solution(object):
    def findLengthOfLCIS(self, nums):
        ans = anchor = 0
        for i in range(len(nums)):
            if i and nums[i-1] >= nums[i]: anchor = i
            ans = max(ans, i - anchor + 1)
        return ans
class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:

        alt_subaray = 0

        left = 0
        for right in range(len(nums)):

            if right>0 and nums[right]==nums[right-1]:
                left = right

            alt_subaray += right-left+1

        return alt_subaray
        
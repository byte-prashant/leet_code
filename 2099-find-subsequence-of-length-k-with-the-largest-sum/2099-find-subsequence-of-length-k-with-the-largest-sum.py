class Solution:
    def maxSubsequence(self, nums: list[int], k: int) -> list[int]:
        nums_index = [(val, index )for index, val in enumerate(nums)]

        nums_index.sort(key = lambda x:x[0], reverse = True)
        nums_index = nums_index[:k]
        nums_index.sort(key = lambda x:x[1])
        return [ val for val, index in nums_index ]
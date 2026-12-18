class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:

        result, slist = 0, SortedList()
        for pval in reversed(nums):
            result += slist.bisect_right(-pval + upper) - slist.bisect_left(-pval + lower)
            slist.add(pval)

        return result
        
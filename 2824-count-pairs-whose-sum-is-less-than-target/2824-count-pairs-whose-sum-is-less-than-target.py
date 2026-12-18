class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        result, slist = 0, SortedList()

        for num in reversed(nums):

            result+= slist.bisect_left(target-num)
            slist.add(num)
        return result

        
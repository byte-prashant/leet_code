class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        result, slist = 0, SortedList()

        for num in reversed(nums):

            result+= slist.bisect_left(target-num)
            slist.add(num)
        return result



class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        nums.sort()

        low = 0
        high = len(nums)-1
        count = 0

        while low < high:
            summ = nums[low] + nums[high]

            if summ >= target:
                high -= 1
            elif summ < target:
                # pairs  where first element is low, will satis fy this conditions
                count += high-low
                low += 1

        return count
        
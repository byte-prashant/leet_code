class Solution:
    def numberOfGoodSubarraySplits(self, nums: List[int]) -> int:
        if 1 not in nums:
            return 0

        first_one_pos = 0
        index = 0
        while nums[index]==0:
          
            index+=1
        first_one_pos = index
        ways_to_split = 1
        prev_one_pposition = first_one_pos
        first_one_pos+=1
        while first_one_pos<len(nums):

            if nums[first_one_pos] ==1:

                ways_to_split = (first_one_pos- prev_one_pposition)*ways_to_split
                prev_one_pposition = first_one_pos

                ways_to_split = ways_to_split % (10**9+7)
            first_one_pos+=1

        return ways_to_split
                
                





        


        
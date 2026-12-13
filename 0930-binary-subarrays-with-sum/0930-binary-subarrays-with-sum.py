class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:

        prefix_sum  = [0]*len(nums)

        for index,num in enumerate(nums):
            if index ==0:
                prefix_sum[index] = num
            else:
                prefix_sum[index] =  prefix_sum[index-1] + num

        
        sub_array_count = 0
        state = {}
        for summ in prefix_sum:

           
            if summ - goal in state :
                sub_array_count+=state[summ-goal]
            if  summ-goal == 0:
                sub_array_count+=1
            if summ in state:
                state[summ]+=1
            else:
                state[summ] = 1

        return sub_array_count



        
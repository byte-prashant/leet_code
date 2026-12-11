class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_len = float('inf')
        left =0
        right = 0
        summ = 0
        min_found = False
        while right < len(nums):

            summ = summ+nums[right]

            while(summ>=target and left <= right):
                min_found = True
                min_len = min(min_len, right-left+1)
                summ-= nums[left]
                left+=1     

            right+=1

        return min_len if min_found else 0


# as given elemenents are postive integers so, prefix sum array would be monotonically increasing
# we can apply binary search

    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        
        # Step 1: Compute prefix sums
        prefix_sums = [0] * (n + 1)
        for i in range(1, n + 1):
            prefix_sums[i] = prefix_sums[i - 1] + nums[i - 1]
        
        min_length = float('inf')
        
        # Step 2: For each prefix sum, find the smallest subarray length using binary search
        for i in range(1, n + 1):
            to_find = prefix_sums[i - 1] + target
            bound = bisect.bisect_left(prefix_sums, to_find)
            
            if bound <= n:
                min_length = min(min_length, bound - (i - 1))
        
        return 0 if min_length == float('inf') else min_length



    
def minSubArrayLen(self, target: int, nums: List[int]) -> int:
    dp = {0: -1}
    min_len = float('inf')
    prefix_sum = 0

    for hi in range(len(nums)):
        prefix_sum += nums[hi]

        if prefix_sum - target in dp:
            min_len = min(
                min_len,
                hi - dp[prefix_sum - target]
            )

        if prefix_sum not in dp:
            dp[prefix_sum] = hi

    return 0 if min_len == float('inf') else min_len



    # def minSubArrayLen(self, target: int, nums: List[int]) -> int:
    #     prefix_sum = [0]*(len(nums))
    #     pos = 0
    #     for num in nums:
    #         if pos == 0:
    #             prefix_sum[pos] = num
    #         else:
    #             prefix_sum[pos]=prefix_sum[pos-1]+num
    #         pos+=1
    #     from collections import defaultdict
    #     dp = defaultdict(int)
    #     min_length = float("+inf")
    #     for pos, summ in enumerate(prefix_sum):
            
    #         print(target-summ,dp)
    #         if target-summ in dp:
              
    #             min_length = min(min_length, pos - dp[target-summ] )

            
    #         dp[summ] = pos
    #     print(dp,prefix_sum)

    #     return min_length

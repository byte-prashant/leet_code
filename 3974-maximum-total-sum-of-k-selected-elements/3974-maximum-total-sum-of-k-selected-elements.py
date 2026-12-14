class Solution:
    def maxSum(self, nums: list[int], k: int, mul: int) -> int:

        nums.sort(reverse = True)

        total_sum = 0
        for num in nums[:k]:
            if mul<1:
                mul = 1
            total_sum+=num*mul
            mul-=1
        
        return total_sum
        
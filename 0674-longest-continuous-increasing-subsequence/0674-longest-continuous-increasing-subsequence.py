class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:

        prev = None
        final = 0
        local = 0
        for num in nums:
            if  local ==0:
                local = 1
            elif prev<num:
                local+=1

            else:
                final = max(local,final)
                local = 1
            print(local, num)
            prev = num
        print(local)
        final = max(local,final)
        return final
        


class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:

        def atmost(k):
            from collections import defaultdict
            state = defaultdict(int)
            ans=0
            left = 0
            for right in range(len(nums)):

                state[nums[right]]+=1

                while len(state)>k:

                    state[nums[left]]-=1

                    if  state[ nums[left]] == 0:
                        del state[ nums[left]]
                    left+=1
            
                ans+=right-left+1
            return ans
        return atmost(k) - atmost(k-1)



        
        


            





        

        



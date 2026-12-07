class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:

        element_count = [ [s.count("1"),s.count("0")] for  s in strs]

        dp = {}

        def sol(one_count, zero_count, pos):

            if (one_count, zero_count, pos) in dp:
                return dp[(one_count, zero_count, pos)]

            if one_count<0 or zero_count<0:
                return float("-inf")

            
            if pos>= len(strs):
                return 0 

            dp[(one_count, zero_count, pos)] = max(sol(one_count,zero_count,pos+1), 1+ sol(one_count-element_count[pos][0], zero_count- element_count[pos][1],pos+1))
            return dp[(one_count, zero_count, pos)]

        return sol(n,m,0)




        
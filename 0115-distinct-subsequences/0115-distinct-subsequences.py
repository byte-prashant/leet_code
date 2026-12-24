class Solution:
    def numDistinct(self, s: str, t: str) -> int:


        dp = {}
        def sol(pos_s,pos_t):

            if (pos_s,pos_t) in dp:
                return dp[(pos_s,pos_t)]

            if pos_t >= len(t):
                return 1

            if pos_s>= len(s):
                return 0

            take =0
            if s[pos_s] == t[pos_t]:
                take = sol(pos_s+1,pos_t+1)
            
            leave = sol(pos_s+1,pos_t)
            dp[(pos_s,pos_t)] = leave+take
            return dp[(pos_s,pos_t)]
        return sol(0,0)

            

                


        
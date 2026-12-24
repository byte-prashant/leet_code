class Solution:
    def distinctSubseqII(self, s: str) -> int:
        
        dp ={}
        def sol(sub, pos):

            if (sub, pos) in  dp:
                return 0

            if pos >= len(s):
                return 1
            ans = 0
            for index in range(pos, len(s)):
                ans+=sol(sub+s[index],pos+1)

            if (sub, pos) in dp:
                dp[(sub, pos)]+=ans
            else:
                dp[(sub, pos)]=ans


            return ans

        ans = sol("",0)
        print(dp)
        return ans

class Solution:
    def distinctSubseqII(self, s: str) -> int:

        dp = [1]
        last_occurance_index = {}

        for i , ch in enumerate(s):
            dp.append(dp[-1]*2)
            if ch in last_occurance_index:
                dp[-1] -= dp[last_occurance_index[ch]]
            last_occurance_index[ch] = i

        return (dp[-1] - 1) % (10**9 + 7)
            

            

        
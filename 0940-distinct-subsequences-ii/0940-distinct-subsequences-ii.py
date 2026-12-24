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
            
class Solution:
    def distinctSubseqII(self, s: str) -> int:
        import sys

        sys.setrecursionlimit(max(sys.getrecursionlimit(), len(s) + 100))
        MOD = 10**9 + 7
        dp = {}

        def sol(pos):
            if pos == len(s):
                return 1
            if pos in dp:
                return dp[pos]

            ans = 1  # One choice is to stop extending the current subsequence.
            seen = set()

            for index in range(pos, len(s)):
                ch = s[index]
                if ch in seen:
                    continue

                seen.add(ch)
                ans += sol(index + 1)

            dp[pos] = ans % MOD
            return dp[pos]

        return (sol(0) - 1) % MOD  # Exclude the empty subsequence.
            

        
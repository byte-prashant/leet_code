class Solution:
    def longestPalindrome(self, s: str) -> str:

        ans= [[0,0]]
        palindrome = [[-1 for i in range(len(s))] for k in range(len(s))]
        # for pos in range(len(s)):
        #     palindrome[pos][pos] = 1

        # for pos in range(len(s)-1):
        #     if s[pos] == s[pos+1]:
        #         palindrome[pos][pos+1] = 1
        #         ans[0] = [pos, pos+1]

        dp = {}
        #print(palindrome)
        def find_largest_pal(start, end):
            #print(start,end)
            if palindrome[start][end]!=-1:
                return palindrome[start][end]

            if start>end or end<0 :
                return False

            if start == end:
                palindrome[start][end] = 1
                #ans[0] = [start,end]
                return palindrome[start][end]

            if  s[start] == s[end]:
                #print("comming", start, end)
                if start == end-1 or find_largest_pal(start+1,end-1)==1:
                    
                    #print(palindrome)
                    #max_pal = max_pal+1
               
                    palindrome[start][end] = 1
                    prev = ans[0]
                    #print(prev, start, end)
                    if prev:
                        if prev[1]-prev[0]<end-start:
                            #print("--------",start, end, s[start:end+1])
                            ans[0] = [start, end]
                    else:
                        ans[0] = [start, end]
                    #dp[(start, end)] = ans`
                    #return dp[(start,end)]
                
            
            find_largest_pal(start,end-1)
            find_largest_pal(start+1,end)
            #print("pal,",start+1, end-1,palindrome[start][end])
            #print(palindrome[start+1][end-1], start, end)
            if palindrome[start][end]== -1:
                palindrome[start][end] = 0
            
            return  palindrome[start][end]

        str_pos = find_largest_pal(0, len(s)-1)
        #print(dp)
        #print(ans)
        #print(str_pos, "=====")
        return s[ans[0][0]:ans[0][1]+1]



    def longestPalindrome(self, s: str) -> str:
        ans_str = ""
        def expand(i,j,s):
            count = 0
            while i>=0 and j<len(s) and s[i]==s[j]:
                count+=1
                i-=1
                j+=1
            return s[i+1:j]
            
        for i in range(len(s)):
            pal_str = expand(i,i,s)
            if len(pal_str)> len(ans_str):
                ans_str = pal_str
            pal_str = expand(i,i+1,s)
            if len(pal_str)> len(ans_str):
                ans_str = pal_str
        return ans_str



    from functools import lru_cache

class Solutionn:
    def longestPalindrome(self, s: str) -> str:

        @lru_cache(None)
        def sol(i, j):

            if i > j:
                return 0, (), True

            if i == j:
                return 1, (i, j), True

            if s[i] == s[j]:

                l2, pos2, is_pal = sol(i+1, j-1)

                if is_pal:
                    return l2 + 2, (i, j), True

            l1, pos1, _ = sol(i+1, j)
            l2, pos2, _ = sol(i, j-1)

            if l1 >= l2:
                return l1, pos1, False

            return l2, pos2, False

        if not s:
            return ""

        ans, pos, _ = sol(0, len(s)-1)

        return s[pos[0]:pos[1]+1]
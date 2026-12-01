class Solution:
    def countGoodSubstrings(self, s: str) -> int:

        count = 0
        if len(s)<2:
            return 0
        if len(s)>=3:
            if len(set(s[0:3])) == 3:
                count+=1
             

        
        for  pos in range(3,len(s)):

            if len(set(s[pos-2: pos+1]))==3:
                count+=1

        return count

        
        
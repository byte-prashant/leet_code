class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        # bruteforce
        # dp, memoization
        # time exceeds
        def is_valid(start, end):
            freq  = Counter(s[start:end+1])
            for key, val in freq.items():
                if val<k:
                    return False
            return True

        ans = [0]
        dp = {}
        def recur(start, end):
            if (start, end) in dp:
                return
            if start >len(s)-1 or end>len(s)-1:
                return 
            if is_valid(start, end):
                ans[0] = max(ans[0], end-start+1)
            recur(start,end+1)
            recur(start+1,end)
            dp[(start,end)]=1
            return

        # looking for longest string first TLE
        def recur(start, end):
            if (start, end) in dp:
                return
            if start>end:
                return 
            if is_valid(start, end):
                ans[0] = max(ans[0], end-start+1)
            recur(start,end-1)
            recur(start+1,end)
            dp[(start,end)]=1
            return

        recur(0,len(s)-1)
        return ans[0]

    def longestSubstring(self, s, k):
        #DIVIDE AND CONQUER
        # If every character appears at least k times, the whole string is ok.
        # Otherwise split by a least frequent character (because it will always be too infrequent and
        # thus can't be part of any ok substring) and make the most out of the splits.
        if len(s) < k:
            return 0
        c = min(set(s), key=s.count)
        print("c",c)
        if s.count(c) >= k:
            return len(s)
        return max(self.longestSubstring(t, k) for t in s.split(c))
        
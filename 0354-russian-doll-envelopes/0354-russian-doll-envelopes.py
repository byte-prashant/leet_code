class Solution:
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:
        def long_increasing_sub2():
            import bisect
            envelopes.sort(key=lambda x: (x[0],-x[1]))
            res = []
            for w,h in envelopes:
                idx = bisect.bisect_left(res,h)

                if idx == len(res):
                    res.append(h)
                else:
                    res[idx]=h

            return len(res)


        return long_increasing_sub2()
        
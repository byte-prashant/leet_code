class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        chars_frq= Counter(chars)
        ans = 0
        for ch in words:
            frq = Counter(ch)
            good = True
            for key,val in frq.items():
                if frq[key]<=chars_frq[key]:
                    continue

                good = False
            
            if good:
                ans+=len(ch)



        return ans

        
class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        from collections import defaultdict

        dna = defaultdict(int)

        if len(s) < 10:
            return []

        for index in range(10, len(s) + 1):
            dna_ch = s[index-10:index]
            dna[dna_ch] += 1

        ans = [key for key, val in dna.items() if val > 1]

        return ans
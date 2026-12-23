from collections import Counter

class Solution:
    def wordSubsets(self, words1: list[str], words2: list[str]) -> list[str]:
        sorted_words1 = {}
        for word in words1:
            key = "".join(sorted(word))
            if key in sorted_words1:
                sorted_words1[key].append(word)
            else:
                sorted_words1[key] = [word]

        freq2 = Counter()
        for word in words2:
            for ch, count in Counter(word).items():
                freq2[ch] = max(freq2[ch], count)

        ans = []
        for key, value in sorted_words1.items():
            freq1 = Counter(key)
            is_found = True

            for ch, required in freq2.items():
                if freq1[ch] < required:
                    is_found = False
                    break

            if is_found:
                ans.extend(value)

        return ans
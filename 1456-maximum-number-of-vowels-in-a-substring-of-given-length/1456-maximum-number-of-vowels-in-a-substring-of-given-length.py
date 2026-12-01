class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        vowels = "aeiou"

        vowel_count = 0
        ans = 0

        for index, ch in enumerate(s):

            if index < k:
                if ch in vowels:
                    vowel_count += 1

                if index == k - 1:
                    ans = vowel_count

            else:
                if ch in vowels:
                    vowel_count += 1

                if s[index-k] in vowels:
                    vowel_count -= 1

                ans = max(vowel_count, ans)

        return ans
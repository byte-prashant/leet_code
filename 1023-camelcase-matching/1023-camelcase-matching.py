class Solution:
    def camelMatch(self, queries: list[str], pattern: str) -> list[bool]:

        ans = []
        pattern_caps = [ch for ch in pattern if ch.isupper()]

        for query in queries:

            caps = [ch for ch in query if ch.isupper()]

            if caps != pattern_caps:
                ans.append(False)
                continue

            count = 0

            for ch in query:
                if count < len(pattern) and ch == pattern[count]:
                    count += 1

            ans.append(count == len(pattern))

        return ans


class Solution:
    def camelMatch(self, queries: list[str], pattern: str) -> list[bool]:

        def is_match(query):
            pos = 0

            for ch in query:

                if pos < len(pattern) and ch == pattern[pos]:
                    pos += 1

                elif ch.isupper():
                    return False

            return pos == len(pattern)

        return [is_match(query) for query in queries]
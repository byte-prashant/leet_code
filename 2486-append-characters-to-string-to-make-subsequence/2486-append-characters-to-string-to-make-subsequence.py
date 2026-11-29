class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        from collections import defaultdict
        freq = defaultdict(list)
        for index ,ch in enumerate(s):
            freq[ch].append(index)

        prev = -1
        for index,ch in enumerate(t):
            #print(freq,index)
            if ch in freq:
                if prev>=0:
                    while freq[ch] and freq[ch][0]<prev:
                        freq[ch].pop(0)
                    if len(freq[ch])>0 and freq[ch][0]>prev:
                        prev= freq[ch].pop(0)
                        continue
                    return len(t[index:])
                else:
                    prev = freq[ch].pop(0)

            else:
                return len(t[index:])
        return 0
        
class Solution:
    def appendCharacters(self, s: str, t: str) -> int:

        if t in s:
            return 0

        matches = 0

        for elem in s:

            if t[matches] == elem:
                matches += 1

        return len(t)-matches
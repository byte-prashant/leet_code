class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:

        from collections import defaultdict

        letter = defaultdict(list)
        for index,word in enumerate(dictionary):
            letter[word[0]].append((word[1:],index))
        
        ans = []    
        for index, ch in enumerate(s):
            new_letter = defaultdict(list)
            
            if ch in letter:
                for word, pos in letter[ch]:
                   
                    if not word:
                        ans.append(pos)
                    else:
                        new_letter[word[0]].append((word[1:],pos))
                del letter[ch]

            for key, values in letter.items():
                new_letter[key].extend(values)

            #new_letter.update(**letter)
            letter = new_letter
    
        possible_sub = [dictionary[index] for index in ans ]

        if not possible_sub:
            return ""

        return min(possible_sub, key=lambda x: (-len(x), x))

        






        
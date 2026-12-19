class Solution:
    def numMatchingSubseq(self, s: str, words: list[str]) -> int:
        trie_state = {}
        def create_trie(pos,trie):
            
            trie["$"] = 1
                

            
            for index in range(pos,len(s)):

                if s[index] in trie:

                    create_trie(index+1,trie[s[index]])
                else:

                    new_dict = {}
                    trie[s[index]] = new_dict

                    create_trie(index+1,new_dict)

        
        create_trie(0,trie_state)

        def is_sub(state, sub_seq):
            if not sub_seq:
                return True

            if sub_seq[0] in state:
                return is_sub(state[sub_seq[0]], sub_seq[1:])

            return False

        
        count = 0
        for _sub in words:
            if is_sub(trie_state, _sub):
                count+=1

        return count

class Solution:
    def numMatchingSubseq(self, s: str, words) -> int:
   
        matches = 0
        for word in words:
            start = 0
            found = True
            for char in word:
                location = s.find(char, start)
                if location == -1:
                    found = False
                    break
                start = location + 1
            if found:
                matches += 1
        return matches
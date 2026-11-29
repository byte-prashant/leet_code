class Solution:
    def maxJump(self, stones: list[int]) -> int:

        all_stone = [ stone for stone in stones]
        all_stone.extend(stones[::-1][1:])
        print(all_stone)
        stones_used = {}
        ans = []
        def sol(pos,max_val):

            if pos == len(all_stone)-1:
                ans.append(max_val)
                return

            
            for possible_stone_index in  range(pos+1,len(all_stone)):
                possible_stone = all_stone[possible_stone_index]

                if possible_stone_index == 0 or possible_stone_index == len(all_stone)-1 or possible_stone not  in stones_used or stones_used[possible_stone]==0  :
                    stones_used[possible_stone] =1
                    sol(possible_stone_index,max(max_val,abs(all_stone[possible_stone_index]-all_stone[pos])))
                    stones_used[possible_stone] =0
            return

        sol(0,float("-inf"))
        print(ans)
        return min(ans)



class Solution:
    def maxJump(self, stones: list[int]) -> int:

        n = len(stones)

        all_stone = stones + stones[-2::-1]

        stones_used = set()
        ans = []

        def sol(pos, max_val):

            if pos == len(all_stone) - 1:
                ans.append(max_val)
                return

            # Before reaching the last stone,
            # stay in the forward portion.
            if pos < n - 1:
                possible_positions = range(pos + 1, n)

            # After reaching the last stone,
            # move through the reverse portion.
            else:
                possible_positions = range(pos + 1, len(all_stone))

            for nxt in possible_positions:

                stone = all_stone[nxt]

                is_end = nxt == len(all_stone) - 1

                if not is_end and stone in stones_used:
                    continue

                if not is_end:
                    stones_used.add(stone)

                sol(
                    nxt,
                    max(max_val, abs(all_stone[nxt] - all_stone[pos]))
                )

                if not is_end:
                    stones_used.remove(stone)

        sol(0, 0)

        return min(ans)





                
class Solution:
    def maxJump(self, stones: list[int]) -> int:

        ans = stones[1] - stones[0]

        for i in range(2, len(stones)):

            ans = max(ans, stones[i] - stones[i-2])

        return ans


        
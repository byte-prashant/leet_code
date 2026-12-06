class Solution:
    def countNicePairs(self, nums: list[int]) -> int:

        def rev(val):
            str_int = str(val)
            return int(str_int[::-1])


        from collections import defaultdict

        hash_map = defaultdict(int)
        nice_pairs = 0
        for pos in range(len(nums)):

            val = rev(nums[pos]) - nums[pos]

            if val in hash_map:
                nice_pairs+=hash_map[val]

            hash_map[val]+=1

        return nice_pairs %(10 ** 9 + 7)



        
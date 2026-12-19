class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:

        # first try bruteforce, n2
        # finding window having k elems
        # then follow following algo
        # total_subarray_including_window = element_on_left*elements_on_right
        
        arr = []
        max_num = max(nums)
        for i in range(len(nums)):
            if nums[i] == max_num:
                arr.append(i)
        if len(arr) < k:
            return 0
        lip = -1
        count = 0
       
        for i in range(len(arr) - k + 1):
            li = arr[i]
            ri = arr[i + k - 1]
            subs = (li - lip) * (len(nums) - ri)
            count += subs
            lip = li
            
        return count


    def countSubarrays(self, nums: List[int], k: int) -> int:
        "the idea is all the array , larger than the current window[ staifying condition] or containing valid window, will also be valid subaarays"
        # no of subarrays , containing current window, will be equal to len_of_array- right_pointer _of_window,[ starting from start point of window]
        arrayLength = len(nums)
        maxElement = max(nums)
        leftIndex = 0
        rightIndex = 0
        maxElementCount = 0
        subarrayCount = 0

        while rightIndex < arrayLength:
            if nums[rightIndex] == maxElement:
                maxElementCount += 1
            if maxElementCount >= k:
                while maxElementCount >= k:
                    subarrayCount += arrayLength - rightIndex
                    if nums[leftIndex] == maxElement:
                        maxElementCount -= 1
                    leftIndex += 1
            rightIndex += 1



        return subarrayCount


    def countSubarrays(self, nums: List[int], k: int) -> int:
        l, count, maxnum, maxcount,  = 0, 0, max(nums), 0
        for num in nums:
            if num == maxnum:
                maxcount += 1
            
            while maxcount == k:
                if nums[l] == maxnum:
                    maxcount -= 1
                l += 1
            
            count += l
           
        return count


    def countSubarrays(self, nums: List[int], k: int) -> int:
        # copied , just for learning
        # get max element in `nums`, and init counter to track frequency of this max element
        m, m_cnt = max(nums), 0

        # we'll use a sliding window to track the count of subarrays that
        # contain strictly less than k occurrences of the max element
        lt_k_cnt, a, b = 0, 0, 0

        # iterate through each element of nums, while maintaining the invariant that at the end of each
        # iteration, the sliding window is equal to the longest subarray ending at the current element,
        # which also satisfies the condition of containing strictly less than k counts of the max element
        for n in nums:
            if n == m: m_cnt += 1   # increment count of the max element if current num equals `m`
            b += 1                  # increase the right boundary of the sliding window at each iteration

            # shrink the sliding window at its left boundary until it contains <k counts of the max element
            while m_cnt >= k:
                if nums[a] == m: m_cnt -= 1
                a += 1
            
            # the count of subarrays containing strictly less than k counts of the max element
            # ending at the current `n` is equivalent to the size of the current sliding window
            lt_k_cnt += b - a

        # subtract `lt_k_cnt` from the total number of nonempty subarrays to get the answer
        return sum(range(len(nums) + 1)) - lt_k_cnt
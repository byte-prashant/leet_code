class Solution:
    def longestObstacleCourseAtEachPosition(
        self, obstacles: list[int]
    ) -> list[int]:

        import heapq

        ans = []
        heap = []

        for num in obstacles:

            rem = []

            while heap and heap[0][1] > num:
                rem.append(heapq.heappop(heap))

            prev_val = -heap[0][0] if heap else 0

            heapq.heappush(heap, (-(prev_val + 1), num))

            while rem:
                heapq.heappush(heap, rem.pop())

            ans.append(prev_val + 1)

        return ans

class Solution:
    def longestObstacleCourseAtEachPosition(
        self, obstacles: list[int]
    ) -> list[int]:

        from bisect import bisect_right

        tails = []
        ans = []

        for num in obstacles:

            pos = bisect_right(tails, num)

            if pos == len(tails):
                tails.append(num)
            else:
                tails[pos] = num

            ans.append(pos + 1)

        return ans
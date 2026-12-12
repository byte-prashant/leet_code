import heapq

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:

        max_window = []
        window = []

        for right, num in enumerate(nums):

            heapq.heappush(window, (-num, right))
            while window and window[0][1] <= right - k:
                heapq.heappop(window)
            if right >= k - 1:
                max_window.append(-window[0][0])

        return max_window
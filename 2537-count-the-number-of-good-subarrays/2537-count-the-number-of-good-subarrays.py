class Solution:
    def countGood(self, nums: List[int], k: int) -> int:
        n = len(nums)
        same, right = 0, -1
        cnt = Counter()
        ans = 0
        for left in range(n):
            while same < k and right + 1 < n:
                right += 1
                same += cnt[nums[right]]
                cnt[nums[right]] += 1
            if same >= k:
                ans += n - right
                print(ans, n-right)
            cnt[nums[left]] -= 1
            same -= cnt[nums[left]]

            print(cnt)
        return ans


class Solution(object):
    def countGood(self, nums, k):
        n = len(nums)
        left = 0
        ans = 0
        cnt = {}
        cur = 0

        for right in range(n):
            x = nums[right]

           
            cur += cnt.get(x, 0)
            cnt[x] = cnt.get(x, 0) + 1

           
            while cur >= k:

                # All extensions to the right are also valid
                ans += n - right

                # Remove leftmost element
                cnt[nums[left]] -= 1

                cur -= cnt[nums[left]]

                left += 1

        return ans
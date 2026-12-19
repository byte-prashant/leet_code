class Solution:
    def maximumRemovals(self, s: str, p: str, removable: list[int]) -> int:

        def is_sub(a, b, k):
            pos = 0
            invalied_pos = removable[:k]
            for index, ch in enumerate(b):
                if index in  invalied_pos:
                    continue
                if pos<len(a) :
                    if ch == a[pos]:
                        pos+=1
                        continue
            if pos== len(a):
                return True
            return False


        left = 0
        right = len(removable)

        ans = 0
        while left<=right:

            mid = left + (right-left)//2

            if is_sub(p,s,mid):
                left= mid+1
                ans = mid


            else:
                right = mid-1

        return ans

class Solution:
    def maximumRemovals(self, s: str, p: str, removable: list[int]) -> int:

        def is_sub(a, b, k):
            pos = 0
            invalid_pos = set(removable[:k])  # Change 1

            for index, ch in enumerate(b):
                if index in invalid_pos:
                    continue

                if pos < len(a):
                    if ch == a[pos]:
                        pos += 1

            return pos == len(a)

        left = 0
        right = len(removable)
        ans = 0

        while left <= right:                 
            mid = left + (right - left) // 2

            if is_sub(p, s, mid):
                left = mid + 1
                ans = mid
            else:
                right = mid - 1

        return ans



                    

        
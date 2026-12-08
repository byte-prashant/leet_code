class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        if len(nums) < 3:
            return False
        stack = []
        min_array = [-1] * len(nums)
        min_array[0] = nums[0]
        for i in range(1, len(nums)):
            min_array[i] = min(min_array[i - 1], nums[i])

        for j in range(len(nums) - 1, -1, -1):
            
            if nums[j] <= min_array[j]:
                continue
            while stack and stack[-1] <= min_array[j]:
                stack.pop()
            if stack and stack[-1] < nums[j]:
                return True
            stack.append(nums[j])
        return False


class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        if len(nums) < 3:
            return False
        stack = []
        min_array = [-1] * len(nums)
        min_array[0] = nums[0]
        for i in range(1, len(nums)):
            min_array[i] = min(min_array[i - 1], nums[i])

        for j in range(len(nums)):
            
            is_right_boundary = False
            while stack and stack[-1] > nums[j]:
                stack.pop()
                is_right_boundary = True

            #print(stack,nums[j])
            if stack and is_right_boundary and stack[-1] < nums[j] :
                return True


            stack.append(nums[j])
        return False



class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        if len(nums) < 3:
            return False

        stack = []
        second = float('-inf')

        for num in reversed(nums):

            if num < second:
                return True

            while stack and stack[-1] < num:
                second = stack.pop()

            stack.append(num)

        return False
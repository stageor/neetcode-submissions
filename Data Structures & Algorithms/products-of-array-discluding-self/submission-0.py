class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n
        run = 1
        for i in range(n):
            result[i] = run
            run *= nums[i]
        run = 1
        for i in range(n - 1, -1, -1):
            result[i] *= run
            run *= nums[i]
        return result
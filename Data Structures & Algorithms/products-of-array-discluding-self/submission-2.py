class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ret_array = [0]*len(nums)

        prefix = 1
        for i in range(len(nums)):
            ret_array[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums) -1, -1, -1):
            ret_array[i] *= postfix
            postfix *= nums[i]

        return ret_array

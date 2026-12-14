class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        ret_array = []

        for i in range(len(nums) - 1):



            cur_num = nums[i]

            if i > 0 and cur_num == nums[i - 1]:
                continue

            start = i+1
            end = len(nums) - 1

            while start < end:
                if cur_num + nums[start] + nums[end] == 0:
                    ret_array.append([cur_num, nums[start], nums[end]])
                    start += 1
                    end -= 1
                    while start < end and nums[start] == nums[start - 1]:
                        start += 1
                elif cur_num + nums[start] + nums[end] < 0:
                    start += 1
                elif cur_num + nums[start] + nums[end] > 0:
                    end -= 1
        return ret_array
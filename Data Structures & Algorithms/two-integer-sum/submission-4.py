class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 0:
            return None


        diff_map = {}

        for i in range(len(nums)):
            diff = target - nums[i]

            if diff in diff_map.keys():
                ret_array = [diff_map.get(diff), i]
                return ret_array
            
            diff_map[nums[i]] = i
        
        return None

class Solution:
    def findMin(self, nums: List[int]) -> int:
        min_num = nums[-1]

        return self.binary_search(0, len(nums) - 1, nums, min_num)
    
    def binary_search(self, l, r, nums, cur_min):
        if l > r:
            return cur_min

        m = l + (r - l) // 2

        # If current mid point is less than the last element in the array we are in the ascending
        # part of the array (i.e, [1, 2, 3, 4,5])
        if nums[m] <= nums[-1]:
            return self.binary_search(l, m-1, nums, nums[m])
        return self.binary_search(m+1, r, nums, cur_min)

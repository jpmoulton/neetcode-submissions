class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.binary_search(0, len(nums) - 1, nums, target)
    
    def binary_search(self, l, r, nums, target):
        if l > r:
            return -1
        
        m = l + (r - l) // 2

        if nums[m] == target:
            return m
        


        if nums[l] <= nums[m]:
            if target < nums[m] and target >= nums[l]:
                return self.binary_search(l, m-1, nums, target)
            return self.binary_search(m+1, r, nums, target)
        if target > nums[m] and target <= nums[r]:
            return self.binary_search(m+1, r, nums, target)
        return self.binary_search(l, m-1, nums, target)
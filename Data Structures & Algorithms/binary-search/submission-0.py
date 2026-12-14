class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.binary_search(0, len(nums) - 1, nums, target)
        

    def binary_search(self, l: int, r: int, nums: list[int], target: int):
        # If we cross pointers the shit is fucked and return -1
        if l > r:
            return -1
        m = l + (r - l) // 2
        # We have the answer
        if nums[m] == target:
            return m
        # The current number at M is smaller than target so we 
        if nums[m] < target:
            return self.binary_search(m+1, r, nums, target)
        return self.binary_search(l, m - 1, nums, target)



class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for cur_list in matrix:
            if cur_list and cur_list[-1] >= target:
                if cur_list[-1] == target:
                    return True
                return self.binary_search(0, len(cur_list) - 1, cur_list, target)
        return False

    def binary_search(self, l: int, r: int, nums: list[int], target: int):
        if l > r:
            return False
        m = l + (r - l) // 2

        if nums[m] == target:
            return True
        if nums[m] < target:
            return self.binary_search(m+1, r, nums, target)
        return self.binary_search(l, m-1, nums, target)

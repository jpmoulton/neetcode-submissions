class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # KEY: Exactly 1 greater than the previous element.
        # Difference has to be 1 between them

        if len(nums) == 0:
            return 0

        cur_max_run = 1
        num_set = set(nums)

        for num in num_set:
            # Then this number is the start of a run
            if num - 1 not in num_set:
                cur_run = 1
                cur_num = num
                while(cur_num + 1 in num_set):
                    cur_run += 1
                    cur_num += 1
                cur_max_run = max(cur_run, cur_max_run)
        return cur_max_run

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)

        stack = [] # Temp, index

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                old_temp, old_i = stack.pop()

                res[old_i] = (i - old_i)
            stack.append([t, i])
        return res


class Solution:
    def maxArea(self, heights: List[int]) -> int:
        cur_max = 0

        start = 0
        end = len(heights) - 1

        while start < end:
            h1 = heights[start]
            h2 = heights[end]

            diff = end - start

            vol = min(h1, h2) * diff

            cur_max = max(cur_max, vol)

            if h1 < h2:
                start += 1
            elif h1 > h2:
                end -= 1
            else:
                start += 1
                end -= 1
        return cur_max
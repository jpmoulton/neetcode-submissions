class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        min_k = max(piles)
        min_k = self.binary_search(1, min_k, piles, h, min_k)

        return min_k


    def binary_search(self, l: int, r: int, piles: list[int], h: int, min_k: int) -> int:
        
        if l > r:
            return min_k
        
        cur_k = l + (r - l) // 2
        hours = 0
        for p in piles:
            hours += math.ceil(p / cur_k)
        if hours <= h:
            return self.binary_search(l, cur_k - 1, piles, h, cur_k)
        return self.binary_search(cur_k + 1, r, piles, h, min_k)
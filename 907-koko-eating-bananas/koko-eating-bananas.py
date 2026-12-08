import math

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = float("-inf")
        ans = float("inf")
        for num in piles:
            high = max(high, num)
        

        while low <= high:
            mid = (low + high) // 2
            total = 0
            for pile in piles:
                total += math.ceil(pile / mid)
            

            if total <= h:
                ans = mid
                high = mid - 1
            
            else:
                low = mid + 1
        

        return ans

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        
        while l < r : 

            k = (l + r) // 2

            count = 0 
            for banana in piles : 
                count += (banana + k - 1) // k

            if count > h : 
                l = k + 1 
            else : 
                r = k 
        
        return l
        



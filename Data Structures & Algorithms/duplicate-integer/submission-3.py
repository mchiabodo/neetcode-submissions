class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n = len(nums)
        s = set()

        for i in range(n) : 
            s.add(nums[i])
        
        return n != len(s)
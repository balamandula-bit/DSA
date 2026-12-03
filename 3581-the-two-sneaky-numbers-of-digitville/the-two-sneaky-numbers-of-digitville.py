class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        comp = ()
        ans = []
        for num in nums:
            if num not in comp:
                comp = comp + (num,)
            else:
                ans.append(num)
            
            if len(ans) == 2:
                return ans

        
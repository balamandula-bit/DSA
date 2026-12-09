class Solution:
    def findMin(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        left = 0
        right = len(nums) - 1 
        ans = float("inf")

        while left < right:
            mid = (left + right) // 2
            if nums[mid] < nums[right]:
                right = mid - 1
            
            elif nums[mid] > nums[right]:
                left = mid + 1

            ans = min(ans,nums[left],nums[mid])
        
        return ans
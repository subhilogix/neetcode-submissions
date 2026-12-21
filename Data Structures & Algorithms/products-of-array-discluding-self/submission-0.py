class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans=[1]*len(nums)
        left_pro=1
        right_pro=1
        for i in range(len(nums)):
            ans[i]=left_pro
            left_pro*=nums[i]
        for j in range(len(nums)-1,-1,-1):
            ans[j]*=right_pro
            right_pro*=nums[j]
        return ans
        
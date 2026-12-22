class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d=Counter(nums)
        ans=sorted(d.keys(),key=lambda i:d[i],reverse=True)
        return ans[0]
            
        
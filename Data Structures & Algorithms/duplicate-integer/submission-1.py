class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d={}
        for item in nums:
            d[item]=d.get(item,0)+1
        for freq in d.values():
            if freq>=2:
                return True
        return False
        
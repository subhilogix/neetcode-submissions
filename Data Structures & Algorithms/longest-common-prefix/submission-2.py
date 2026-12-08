class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for l in range(len(strs[0])):
            for w in range(1,len(strs)):
                if l==len(strs[w]) or strs[0][l]!=strs[w][l]:
                    return strs[0][:l]
        return strs[0]
            
        
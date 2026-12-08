class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s=""
        for x in s:
            if x.isalnum():
                new_s+=x.lower()   
        if len(new_s)==0:
            return True
        l,r=0,len(new_s)-1
        while l<=r:
            if new_s[l]!=new_s[r]:
                return False
            l+=1
            r-=1
        return True
        
        
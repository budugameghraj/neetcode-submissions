class Solution:
    def validPalindrome(self, s: str) -> bool:
        s.strip().lower()
        count=0
        i=0
        j=len(s)-1
        while i<=j:
            if count>1:
                return False
            if s[i].isalnum()==False:
                i+=1
                continue
            if s[j].isalnum()==False:
                j-=1
                continue
            if s[i].isalnum() and s[j].isalnum() and s[i]==s[j]:
                i+=1
                j-=1
                continue
            if s[i].isalnum() and s[j].isalnum() and s[i]!=s[j]:
                if s[j-1]==s[i] and s[i+1]==s[j-2]:
                    j-=1
                elif s[i+1]==s[j] and s[j-1]==s[i+2]:
                    i+=1
                else:
                    j-=1
                count+=1
        return True
            
        
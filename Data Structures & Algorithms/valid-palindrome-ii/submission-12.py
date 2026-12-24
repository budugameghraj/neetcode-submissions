class Solution:
    def validPalindrome(self, s: str) -> bool:
        i=0
        j=len(s)-1
        while i<j:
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
                candidate1=s[i+1:j+1]
                candidate2=s[i:j]
                if candidate1==candidate1[::-1] or candidate2==candidate2[::-1]:
                    return True
                else:
                    return False
        return True
            
        
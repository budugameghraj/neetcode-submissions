class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.strip().lower()
        i=0
        j=len(s)-1
        while i<j:
            if s[i].isalnum()==False:
                i+=1
                continue
            if s[j].isalnum()==False:
                j-=1
                continue
            if s[i]==s[j] and s[i].isalnum() and s[j].isalnum():
                i+=1
                j-=1
            else:
                return False
        return True


        
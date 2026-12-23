class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.strip().lower()
        i=0
        j=len(s)-1
        while i<j:
            flag=0
            if s[i].isalnum()==False:
                i+=1
                flag=1
            if s[j].isalnum()==False:
                j-=1
                flag=1
            if flag==1:
                continue
            if s[i]==s[j]:
                i+=1
                j-=1
            else:
                return False
        return True


        
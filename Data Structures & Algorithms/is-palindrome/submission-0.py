class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.strip().lower()
        str=""
        for k in s:
            if k.isalnum()==True:
                str+=k
        i=0
        j=len(str)-1
        while i<j:
            if str[i]==str[j]:
                i+=1
                j-=1
            else:
                return False
        return True


        
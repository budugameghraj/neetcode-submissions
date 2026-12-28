class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        check1={}
        check2={}
        for i in s:
            if i not in check1:
                check1[i]=0
            check1[i]+=1
        for i in t:
            if i not in check2:
                check2[i]=0
            check2[i]+=1
        return check1==check2
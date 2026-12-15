class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        check={}
        a=[]
        for i in nums:
            if i not in check:
                check[i]=0
            check[i]+=1
        while len(a)<k:
            maxf=0
            maxk=None
            for key,val in check.items():
                if val>maxf and key not in a:
                    maxf=val
                    maxk=key
            a.append(maxk)
        return a

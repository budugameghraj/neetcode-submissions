class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res=[]
        check={}
        for i in nums:
            if i not in check:
                check[i]=0
            check[i]+=1
        for key,val in check.items():
            if val>len(nums)//3:
                res.append(key)
        return res
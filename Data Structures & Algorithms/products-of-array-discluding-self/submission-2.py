class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[]
        left=[1]
        right=[1]
        res1=1
        res2=1
        for i in range(1,len(nums)):
            res1*=nums[i-1]
            left.append(res1)
        for i in range(len(nums)-2,-1,-1):
            res2*=nums[i+1]
            right.append(res2)
        right=right[::-1]
        j=0
        while j<len(left):
            res.append(left[j]*right[j])
            j+=1
        return res


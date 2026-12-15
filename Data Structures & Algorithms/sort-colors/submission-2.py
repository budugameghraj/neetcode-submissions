class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i=0
        j=0
        k=0
        l=0
        while i<len(nums):
            if nums[i]!=2:
                temp=nums[i]
                nums[i]=nums[j]
                nums[j]=temp
                j+=1
            i+=1
        while k<j:
            if nums[k]!=1:
                temp2=nums[k]
                nums[k]=nums[l]
                nums[l]=temp2
                l+=1
            k+=1

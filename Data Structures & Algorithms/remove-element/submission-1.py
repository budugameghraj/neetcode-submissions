class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        r=0
        w=0
        count=0
        while r<len(nums):
            if nums[r]!=val:
                temp=nums[r]
                nums[r]=nums[w]
                nums[w]=temp
                w+=1
            r+=1
        return w
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        r=0
        w=0
        while r<len(nums):
            if nums[w]!=nums[r]:
                w+=1
                nums[w]=nums[r]
            r+=1
        return w+1
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        r=0
        w=0
        count=1
        while r<len(nums):
            if nums[w]!=nums[r]:
                w+=1
                nums[w]=nums[r]
                count+=1
            r+=1
        return count
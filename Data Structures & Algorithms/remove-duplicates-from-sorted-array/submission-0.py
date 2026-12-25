class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        r=0
        w=0
        count=0
        while r<len(nums):
            if nums[w]==nums[r]:
                r+=1
            else:
                w+=1
                nums[w]=nums[r]
                r+=1
                count+=1
        return count+1
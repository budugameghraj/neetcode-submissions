class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i=m-1
        j=len(nums1)-1
        k=len(nums2)-1
        while i>=0 and k>=0:
            if nums1[i]>nums2[k]:
                nums1[j]=nums1[i]
                i-=1
            else:
                nums1[j]=nums2[k]
                k-=1
            j-=1
        while k>=0:
            nums1[k]=nums2[k]
            k-=1
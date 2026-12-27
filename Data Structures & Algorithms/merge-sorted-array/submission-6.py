class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead
        """
        i=0
        print(len(nums2))
        while i<=len(nums2)-1:
            nums1[m+i]=nums2[i]
            i=i+1 
        nums1.sort()  
        

        
        

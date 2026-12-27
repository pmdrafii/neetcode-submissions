class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res=[-1]*len(nums1)
        for i in range(len(nums1)):
            start=len(nums2)
            for j in range(len(nums2)):
                if nums2[j]==nums1[i]:
                    start=j
                    # print(start)
            for k in range(start+1,len(nums2)):
                if nums2[k]>nums1[i]:
                    res[i]=nums2[k]
                    break
        return res                    
        
    
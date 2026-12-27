class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # intersection = list(set(nums1) & set(nums2))
        # return(intersection)
        nums1.sort()
        nums2.sort()
        res=[]
        l=0
        r=0
        while l<len(nums1) and r<len(nums2):
            if nums1[l]==nums2[r]:
                if not res or res[-1]!=nums1[l]:
                    res.append(nums1[l])
                l+=1
                r+=1
            elif nums1[l]<nums2[r]:
                l+=1
            else:
                r+=1
        return res
    

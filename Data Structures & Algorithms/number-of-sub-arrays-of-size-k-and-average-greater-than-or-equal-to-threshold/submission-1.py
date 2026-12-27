class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        total=0
        count=0
        for i in range(k):
            total=total+arr[i]
            avg=total//k
        if avg>=threshold:
            count+=1
        left=0
        right=k
        while right<len(arr):
            total=total-arr[left]
            total=total+arr[right]
            avg=total//k
            left+=1
            right+=1
            if avg>=threshold:
                count+=1
        return count        
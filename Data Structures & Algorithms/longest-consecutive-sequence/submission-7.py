class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        # res = 0
        # store = set(nums)

        # for num in nums:
        #     streak, curr = 0, num
        #     while curr in store:
        #         streak += 1
        #         curr += 1
        #     res = max(res, streak)
        # return res
        # num=list(set(nums))
        # if not num:
        #     return 0
        # count=1
        # for i in range(len(num)-1):
        #     diff=(abs(num[i+1]-num[i]))
        #     if diff==1:
        #         count=count+1
        # return count
    
        if not nums:
            return 0

        num = sorted(set(nums))   # sort + remove duplicates

        max_count = 1
        count = 1

        for i in range(len(num) - 1):
            if num[i+1] - num[i] == 1:
                count += 1
                max_count = max(max_count, count)
            else:
                count = 1

        return max_count
class Solution:
    def arrangeCoins(self, n: int) -> int:
        res = 0
        # for i in range(1,n+1):
        #     total = i*(i+1)//2
        #     if total > n:
        #         break
        #     res = max(res,i)
        l = 1
        r = n
        while l <= r:
            m = (l+r)//2
            n1 = m*(m+1)//2
            if n1 <= n:
                res = max(res,m)
                l = m + 1
            else:
                r = m - 1

                
        return res
class Solution:
    def arrangeCoins(self, n: int) -> int:
     
        i = 1
        res = 0
        for i in range(1,n+1):
            total = i*(i+1)//2
            if total > n:
                break
            
            res = max(res,i)
        # while i * (i + 1) // 2 <= n:
        #     res = i
        #     i += 1

        return res
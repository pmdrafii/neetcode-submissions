class Solution:
    def arrangeCoins(self, n: int) -> int:
     
        i = 1
        res = 0

        while i * (i + 1) // 2 <= n:
            res = i
            i += 1

        return res
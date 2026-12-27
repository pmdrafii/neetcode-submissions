class Solution:
    def arrangeCoins(self, n: int) -> int:
        i = 1
        res = 0

        while True:
            num = i * (i + 1) // 2

            if num <= n:
                res = i
                i += 1
            else:
                break

        return res
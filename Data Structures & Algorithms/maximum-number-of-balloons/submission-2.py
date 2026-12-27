class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        countertext=Counter(text)
        counterbal=Counter("balloon")
        res=len(text)
        for c in "balloon":
            res=min(res,countertext[c]//counterbal[c])
        return res       
        
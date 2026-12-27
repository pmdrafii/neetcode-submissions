import math
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        squarenum=int(math.sqrt(num))
        print(squarenum)
        return num==squarenum*squarenum
             
        
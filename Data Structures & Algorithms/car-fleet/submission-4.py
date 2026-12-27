class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack=[]
        fleet=0
        cars=list(zip(position,speed))
        cars.sort(reverse=True)
        for position,speed in cars:
            time=(target-position)/speed
            if not stack:
                stack.append(time)
                fleet=fleet+1

            elif time>stack[-1]:
                stack.append(time)
                fleet=fleet+1

                
     
        return fleet    



        
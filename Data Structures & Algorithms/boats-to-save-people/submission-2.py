class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        count=0
        l=0
        people.sort()
        r=len(people)-1
        while l<=r:
            if people[l]+people[r]<=limit:
                count+=1
                l+=1
                r-=1                           
            else:
                r-=1
                count+=1
        return count

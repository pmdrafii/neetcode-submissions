class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        count=0
        for word in words: 
            cond=True
            for ch in word:
                if ch not in allowed:
                    cond=False
                else:
                    cond==True
            if cond:
                count+=1
        return count

 
        
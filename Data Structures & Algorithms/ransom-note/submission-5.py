class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magcount=Counter(magazine)
        rancount=Counter(ransomNote)
        cond=True
        print(magcount,rancount)
        for ch in ransomNote:
            print(magcount[ch],rancount[ch])
            if rancount[ch]>magcount[ch]  :
                return False
        return True

      
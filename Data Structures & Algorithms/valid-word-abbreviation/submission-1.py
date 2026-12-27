class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i=0
        j=0
        print(len(word))
        while i<len(word) and j<len(abbr):
            if word[i]==abbr[j]:
                i,j=i+1,j+1
            elif abbr[j].isalpha() or abbr[j]=='0':
                return False
            else:
                skiplen=0
                while j<len(abbr) and not abbr[j].isalpha():
                    skiplen=skiplen*10+int(abbr[j])
                    j=j+1
                i=i+skiplen
        return i==len(word) and j==len(abbr)         

        
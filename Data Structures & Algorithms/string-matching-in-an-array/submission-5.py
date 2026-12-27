class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        arr1=[]
        for word in words:
            for wr in words:
                if len(word)!=len(wr) and (word in wr):
                    arr1.append(word)
                    break
        return arr1
        
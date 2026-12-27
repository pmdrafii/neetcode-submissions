class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        res=[]
        for i,word in enumerate(words):
            for j,word2 in enumerate(words):
                if i!=j:
                    if word in word2:
                        res.append(word)
                        break
        return res
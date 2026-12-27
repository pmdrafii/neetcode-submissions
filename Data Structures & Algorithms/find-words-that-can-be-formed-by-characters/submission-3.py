class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        count=Counter(chars.lower())
        print(count)
        print(count)
        res=0
        for word in words:
            count1=Counter(word.lower())
            if count1<=count:
                res=res+len(word)
                print(res)
        return res

        
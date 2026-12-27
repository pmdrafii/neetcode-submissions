class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        count=Counter(chars)
        print(count)
        res=0
        for word in words:
            count1=Counter(word)
            print(count1)
            checking=True
            for key,val in count1.items():
                if count1[key]>count[key]:
                    checking=False
                    break
            if checking:
                res=res+len(word)
                print(res)
        return res

        
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        string1=s.split()
        return len(string1[-1])

        
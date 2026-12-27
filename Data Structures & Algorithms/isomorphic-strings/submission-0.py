class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:

        first = {}
        second = {}

        for i in range(len(s)):

            if (s[i] in first and first[s[i]] != t[i]) or  (t[i] in second and second[t[i]] != s[i]):
                return False

            first[s[i]] = t[i]
            second[t[i]] = s[i]

        return True   
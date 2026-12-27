class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        hs = set()
        for email in emails:
            proc = ""
            isPlusFound = False
            for i,c in enumerate(email):
                if c =="+":
                    idx = i
                    while email[idx]!="@":
                        idx += 1
                    proc += email[idx:]
                    break
                if c == "@":
                    proc += email[i:]
                if c == ".":
                    continue
                if c.isalnum():
                    proc += c
            hs.add(proc)
        return len(hs)
                
                

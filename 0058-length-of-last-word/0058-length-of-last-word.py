class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        p = s.split()
        leng=len(p)
        return len(p[leng-1])
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        c = 0
        l = 0
        r = 0
        mc = 0
        while r < len(s):
            if s[r] == "a" or s[r] == "e" or s[r] == "i" or s[r] == "o" or s[r] == "u":
                c += 1
            if r - l + 1 == k:
                mc = max(mc, c)
                if s[l] in 'aeiou':
                    c-=1
                l+=1
            r += 1
        return mc

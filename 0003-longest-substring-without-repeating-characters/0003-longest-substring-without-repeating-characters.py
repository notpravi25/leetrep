class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        r=0
        maxi=0
        mp={}
        while r<len(s):
            while s[r] in mp:
                del mp[s[l]]
                l+=1
            mp[s[r]] = mp.get(s[r],0)+1
            maxi = max(maxi,r-l+1)
            r+=1
        return maxi
        






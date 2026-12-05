class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq={}
        preq={}
        for i in s:
            freq[i] = freq.get(i,0)+1
        for j in t:
            preq[j] = preq.get(j,0)+1
        if preq==freq:
            return True
        else:
            return False
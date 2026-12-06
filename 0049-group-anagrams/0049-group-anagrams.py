class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        lst = list(strs)
        for i in range(len(lst)):
            lst[i] = ''.join(sorted(lst[i]))
        dct ={}
        for i, n in enumerate(lst):
            if n in dct:
                dct[n].append(strs[i])
            else:
                dct[n] = []
                dct[n].append(strs[i])
        return list(dct.values())
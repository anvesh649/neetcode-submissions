from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagram=defaultdict(list)

        for i in strs:
            curr = [0]*26
            for j in i:
                curr[ord(j)-ord('a')]+=1
            anagram["#".join(list(map(str, curr)))].append(i)
        res=[]
        for curr in anagram.values():
            res.append(curr)
        return res
            

        
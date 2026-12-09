from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagram=defaultdict(list)

        for i in strs:
            curr = ["0"]*26
            for j in i:
                curr[ord(j)-97]="1"
            anagram["#".join(curr)].append(i)
        res=[]
        for curr in anagram.values():
            res.append(curr)
        return res
            

        
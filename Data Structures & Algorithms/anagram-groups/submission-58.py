class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = dict()
        keylist = list()
        count = 0
        for x in strs:
            count = [0]*26
            for y in x:
                count[ord(y)-ord('a')] += 1
            
            key = tuple(count)
            if key in ans:
                ans[key].append(x)
            else:
                ans[key] = []
                ans[key].append(x)
        return list(ans.values())
                


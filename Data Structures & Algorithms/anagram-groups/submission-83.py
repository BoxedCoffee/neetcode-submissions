class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = dict()
        for x in strs:
            char = [0]*26
            for y in x:
                char[ord(y) - ord('a')] += 1
            key = tuple(char)
            if key in ans:
                ans[key].append(x)
            else:
                ans[key] = [x]
        return list(ans.values())

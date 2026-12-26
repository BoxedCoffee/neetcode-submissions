class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = dict()
        for x in nums:
            if x in ans:
                ans[x] += 1
            else:
                ans[x] = 1
        top_k = sorted(ans.items(), key = lambda item: item[1], reverse = True)[:k]
        final = [num for num, _ in top_k]
        return final
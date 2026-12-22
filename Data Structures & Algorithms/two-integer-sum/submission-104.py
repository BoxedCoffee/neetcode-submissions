class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seenmap = dict()
        for index,x in enumerate(nums):
            ans = target - x
            if ans in seenmap:
                #print(x,'already in there')
                return[seenmap[ans],index]
            else:
                seenmap[x] = index


        print(seenmap)
            
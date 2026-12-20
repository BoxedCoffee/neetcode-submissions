class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for index,currentNum in enumerate(nums):
            ans = target - currentNum
           # print(index,currentNum,ans)
            temp = index,nums.pop(index)
            if ans in nums:
                return([temp[0],(nums.index(ans)+1)])
            nums.insert(index,temp[1])
            #print(nums)
             
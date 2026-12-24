class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        dic = {}
        ans = []
        for i in range(n):
            diff  = target - nums[i]
            if diff not in dic:
                dic[nums[i]] = i
            else:
                ans.append(i)
                ans.append(dic[diff])
                break
            
        return ans
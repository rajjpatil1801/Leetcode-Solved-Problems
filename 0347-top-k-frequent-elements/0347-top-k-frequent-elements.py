class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        dic = {}
        for i in range(n):
            if nums[i] not in dic:
                dic[nums[i]] = 1
            else:
                dic[nums[i]]+=1
        ans = []
        
        while(k>0):
            maxf = 0
            maxn = 0
            for i in dic:
                if dic[i]>maxf:
                    maxf = dic[i]
                    maxn = i
            ans.append(maxn)
            del dic[maxn] 
            k -= 1
        return ans
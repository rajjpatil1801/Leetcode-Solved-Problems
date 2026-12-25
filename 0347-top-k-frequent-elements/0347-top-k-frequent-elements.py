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
        
        bucket = [[] for _ in range(n+1)]
        for d in dic:
            fr = dic[d]
            bucket[fr].append(d)
        for i in range(n,0,-1):
            
            for num in bucket[i]:
                if k == 0:
                    break
                ans.append(num)
                k -= 1

            if k == 0:
                break    
                
        return ans
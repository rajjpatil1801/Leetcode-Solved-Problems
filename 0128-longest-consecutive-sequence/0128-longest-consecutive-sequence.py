class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        n = len(nums)-1
       
        s = set(nums)
        start = []
        for num in s:
            if num-1 not in s:
                start.append(num)
            
        maxlen = 0
        for i in range(len(start)):
            dig = start[i]+1
            leng = 1
            while(dig in s):
                leng+=1
                dig+=1
            maxlen = max(maxlen,leng)
        return maxlen
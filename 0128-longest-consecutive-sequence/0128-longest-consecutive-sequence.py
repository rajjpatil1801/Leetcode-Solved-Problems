class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
       
        
        s = set(nums)
        maxlen = 0

        for num in s:
            if num-1 not in s:
                 
                num +=1
                leng = 1
                while(num in s):
                    leng+=1
                    num+=1
                maxlen = max(maxlen,leng)
            
        
        
        return maxlen
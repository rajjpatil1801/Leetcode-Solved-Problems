class Solution:
    def secondHighest(self, s: str) -> int:
        ans = []
        for ch in s:
            if ch.isnumeric():
                ans.append(int(ch))
        maxi = -1
        smaxi = -1
        
        for i in range(len(ans)):
            if(maxi<ans[i]):
                
                maxi = ans[i]
        for i in range(len(ans)):
            if(smaxi<maxi and smaxi<ans[i]):
                if maxi==ans[i]:
                    continue
                smaxi = ans[i]
           
    
        return smaxi
class Solution:
    def secondHighest(self, s: str) -> int:
        maxi = -1
        smaxi = -1
        for ch in s:
            if ch.isnumeric():
                dig = int(ch)
                if dig > maxi:
                    smaxi = maxi
                    maxi = dig
                elif dig>smaxi and dig!=maxi:
                    smaxi = dig
       
        
        
        
           
    
        return smaxi
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        ans = [0]*27
        for ch in s:
            ans[ord(ch)-ord('a')]+=1
        for ch in t:
            ans[ord(ch)-ord('a')]-=1
        for i in range(27):
            if ans[i]!=0:
                return False
        return True
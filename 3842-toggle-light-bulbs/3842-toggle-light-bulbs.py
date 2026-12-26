class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        n = len(bulbs)
        dic = {}
        for i in range(n):
            if bulbs[i] not in dic:
                dic[bulbs[i]] = 1
            else:
                dic[bulbs[i]]+=1
        ans = []
        for d in dic:
            if dic[d]%2!=0:
                ans.append(d)
        ans.sort()
        return ans
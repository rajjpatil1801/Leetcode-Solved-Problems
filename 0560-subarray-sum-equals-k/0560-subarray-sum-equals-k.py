class Solution:
    def subarraySum(self, arr: List[int], k: int) -> int:
        n = len(arr)
        dic = {0:1}
        sumi = 0
        cnt = 0
        for i in range(n):
            sumi += arr[i]
            if sumi-k in dic:
                cnt += dic[sumi-k]
            
            dic[sumi] = dic.get(sumi, 0) + 1
        return cnt
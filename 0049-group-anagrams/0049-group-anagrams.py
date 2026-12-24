class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dic = {}
        ans = []
        for word in strs:
            freq = [0]*26
            for ch in word:
                freq[ord(ch)-ord('a')]+=1
            key = tuple(freq)
            if key not in dic:
                dic[key] = [word]
            else:
                dic[key].append(word)
        for d in dic:
            ans.append(dic[d])
        return ans
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = len(nums)
        ans = set(nums)
        if len(ans)==n:
            return False
        return True

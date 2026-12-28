
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Mark existing bulb ranges
        for i in range(n):
            v = lights[i]

            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                diff[r + 1] -= 1

        # Step 2: Prefix sum and count dark positions
        s = 0
        cnt = 0
        ans = 0

        for i in range(n):
            s += diff[i]

            if s == 0:
                cnt += 1
            else:
                ans += (cnt + 2) // 3
                cnt = 0

        # Handle remaining dark positions
        ans += (cnt + 2) // 3

        return ans

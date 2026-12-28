
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        diff = [0] * (n + 1)

        # Mark positions illuminated by existing bulbs
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        covered = [False] * n
        count = 0
        active = 0

        for i in range(n):
            active += diff[i]

            if active > 0:
                covered[i] = True

        # Install additional bulbs wherever necessary
        for i in range(n):
            if not covered[i]:
                pos = min(i + 1, n - 1)

                left = max(0, pos - 1)
                right = min(n - 1, pos + 1)

                for j in range(left, right + 1):
                    covered[j] = True

                count += 1

        return count

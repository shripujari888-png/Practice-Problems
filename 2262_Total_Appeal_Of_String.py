class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_seen = {}
        total = 0

        for i in range(n):
            ch = s[i]

            prev = last_seen.get(ch, -1)

            total += (i - prev) * (n - i)

            last_seen[ch] = i

        return total
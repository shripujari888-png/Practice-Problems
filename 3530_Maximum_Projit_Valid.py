
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        # Step 1: Store prerequisites using bitmasks
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        # Step 2: Create DP array
        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        # Step 3: Process every possible subset
        for mask in range(size):

            if dp[mask] == -1:
                continue

            # Next position in the ordering
            pos = mask.bit_count() + 1

            # Step 4: Try every unprocessed node
            for i in range(n):

                if (mask & (1 << i)) != 0:
                    continue

                # Check whether all prerequisites are processed
                if (mask & pre[i]) == pre[i]:

                    new_mask = mask | (1 << i)

                    profit = dp[mask] + score[i] * pos

                    dp[new_mask] = max(
                        dp[new_mask],
                        profit
                    )

        # Step 5: Return maximum profit
        return dp[size - 1]

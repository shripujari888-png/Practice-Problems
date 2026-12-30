class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:

        count = {}

        # Step 1: Count frequency of each string
        for s in arr:
            if s in count:
                count[s] += 1
            else:
                count[s] = 1

        # Step 2: Find kth distinct string
        for s in arr:
            if count[s] == 1:
                k -= 1

                if k == 0:
                    return s

        return ""
class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)

        pre = [[0, 0] for _ in range(n)]
        suf = [[0, 0] for _ in range(n)]

        # Prefix: [length, difference]
        pre[0] = [1, 0]
        ans = 1

        for i in range(1, n):
            d = nums[i] - nums[i - 1]

            if i > 1 and pre[i - 1][1] == d:
                pre[i] = [pre[i - 1][0] + 1, d]
            else:
                pre[i] = [2, d]

            ans = max(ans, pre[i][0])

        if ans == n:
            return n

        # One replacement can always extend an existing subarray
        ans += 1

        # Suffix: [length, difference]
        suf[n - 1] = [1, 0]

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]

            if i < n - 2 and suf[i + 1][1] == d:
                suf[i] = [suf[i + 1][0] + 1, d]
            else:
                suf[i] = [2, d]

        # Try replacing every middle element
        for i in range(1, n - 1):
            d = nums[i + 1] - nums[i - 1]

            if d % 2 != 0:
                continue

            diff = d // 2

            # Case 1: Extend left
            if pre[i - 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + 2)

            # Case 2: Extend right
            if suf[i + 1][1] == diff:
                ans = max(ans, suf[i + 1][0] + 2)

            # Case 3: Join both sides
            if (pre[i - 1][1] == diff and
                suf[i + 1][1] == diff):

                ans = max(
                    ans,
                    pre[i - 1][0] + suf[i + 1][0] + 1
                )

        return ans
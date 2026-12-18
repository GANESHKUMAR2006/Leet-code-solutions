from collections import deque

class Solution:
    def minimumCost(self, nums, cost, k):
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]
        INF = float('inf')
        prev = [INF] * (n + 1)
        prev[0] = 0
        ans = INF
        for j in range(1, n + 1):
            curr = [INF] * (n + 1)
            hull = deque()
            for i in range(j, n + 1):
                p = i - 1
                if prev[p] != INF:
                    m = -C[p]
                    b = prev[p]
                    while len(hull) >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]
                        if ((b2 - b1) * (m2 - m) >=
                            (b - b2) * (m1 - m2)):
                            hull.pop()
                        else:
                            break
                    hull.append((m, b))
                x = P[i] + k * j
                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]
                    if m1 * x + b1 >= m2 * x + b2:
                        hull.popleft()
                    else:
                        break
                if hull:
                    m, b = hull[0]
                    curr[i] = x * C[i] + m * x + b
            ans = min(ans, curr[n])
            prev = curr
        return ans
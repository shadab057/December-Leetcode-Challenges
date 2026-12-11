class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        if m > n:
            return False
        if m == 0:
            return True

        left = [-1] * m
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            left[i] = j
            j += 1

        if left[m - 1] != -1:
            return True

        right = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1

        for k in range(m):
            L = left[k - 1] if k > 0 else -1
            R = right[k + 1] if k < m - 1 else n

            if k > 0 and L == -1:
                continue
            if k < m - 1 and R == -1:
                continue

            if R - L > 1:
                return True

        return False
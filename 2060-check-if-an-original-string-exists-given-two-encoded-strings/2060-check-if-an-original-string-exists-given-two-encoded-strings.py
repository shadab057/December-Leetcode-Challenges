class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # Base case: reached the end of both strings
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1 has a digit and is behind or aligned -> expand s1
            if i < n1 and s1[i].isdigit() and diff <= 0:
                val = 0
                for k in range(i, min(n1, i + 3)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        return True
                return False

            # Case 2: s2 has a digit and is behind or aligned -> expand s2
            if j < n2 and s2[j].isdigit() and diff >= 0:
                val = 0
                for k in range(j, min(n2, j + 3)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        return True
                return False

            # Case 3: Both are aligned and pointing to letters
            if diff == 0:
                if i < n1 and j < n2 and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False

            # Case 4: s1 is behind (diff < 0) and s1[i] is a letter
            if diff < 0:
                return i < n1 and dfs(i + 1, j, diff + 1)

            # Case 5: s2 is behind (diff > 0) and s2[j] is a letter
            return j < n2 and dfs(i, j + 1, diff - 1)

        return dfs(0, 0, 0)
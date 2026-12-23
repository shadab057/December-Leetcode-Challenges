class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26
        answer = 0

        for i, ch in enumerate(s):
            index = ord(ch) - ord('a')
            prev = last[index]

            answer += (i - prev) * (n - i)
            last[index] = i
        
        return answer
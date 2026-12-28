class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        diff = [0] * (n +1)

        for i, radius in enumerate(lights):
            if radius > 0 :
                left = max(0, i - radius)
                right = min(n - 1, i + radius)

                diff[left] += 1
                diff[right + 1] -= 1
        
        active_lights = 0
        dark_streak = 0
        extra_bulbs = 0

        for i in range(n):
            active_lights += diff[i]
            if active_lights == 0 :
                dark_streak += 1
            else: 
                if dark_streak > 0:
                    extra_bulbs += (dark_streak + 2) // 3
                    dark_streak = 0
        
        if dark_streak > 0:
            extra_bulbs += (dark_streak + 2) // 3
        
        return extra_bulbs



        
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        n = len(heights)
        l = 0
        r = n - 1
        max_water = 0

        while l < r:
            height = min(heights[l],heights[r])
            width = r - l
            water = width * height
            max_water = max(max_water, water)

            if heights[l] < heights[r]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            else:
                # l += 1
                r -= 1
        return max_water 

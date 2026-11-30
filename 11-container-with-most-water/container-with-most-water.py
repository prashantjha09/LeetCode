class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        output = 0
        while left < right:
            output = max(output, min(height[left], height[right])*(right-left))
            if height[left] < height[right]:
                left+=1
            elif height[right] < height[left]:
                right-=1
            else:
                if height[left+1] > height[right-1]:
                    left+=1
                else:
                    right-=1
        return output        
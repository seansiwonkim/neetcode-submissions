class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxArea = (right-left)*min(heights[left], heights[right])
        while(left < right):
            if(heights[left] < heights[right]):
                curLeftValue = heights[left]
                left+=1
                while(left < right and curLeftValue > heights[left]):
                    left += 1
            elif(heights[left] > heights[right]):
                curRightValue = heights[right]
                right -= 1
                while(left < right and curRightValue > heights[right]):
                    right -= 1
            else:
                left += 1
                right -= 1
            maxArea = max(maxArea, (right-left)*min(heights[left], heights[right]))



        return maxArea
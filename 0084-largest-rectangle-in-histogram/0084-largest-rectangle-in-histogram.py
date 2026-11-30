class Solution(object):
    def largestRectangleArea(self, heights):
        
        heights.append(0)

        max_area=0
        stack=[]

        for i in range(len(heights)):

            while stack and heights[i]<heights[stack[-1]]:
                popped=stack.pop()

                right=i
                if stack:
                    left=stack[-1]
                else:
                    left = -1
                width=right-left-1

                area=heights[popped]*width

                max_area = max(max_area,area)

            
            stack.append(i)

        return max_area 
        
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        maxLeft = [0] * n
        maxRight = [0] * n
        
        # Build prefix max array (including current bar)
        leftMax = height[0]
        for i in range(n):
            leftMax = max(leftMax, height[i])
            maxLeft[i] = leftMax
            
        # Build suffix max array (including current bar)
        rightMax = height[-1]
        for i in range(n - 1, -1, -1):
            rightMax = max(rightMax, height[i])
            maxRight[i] = rightMax
            
        # Calculate trapped water
        total = 0
        for i in range(n):
            total += min(maxLeft[i], maxRight[i]) - height[i]
            
        return total

        


        


        
# Last updated: 12/8/2026, 7:45:47 AM
1class Solution:
2    def maxArea(self, height: list[int]) -> int:
3        n=len(height)
4        maxAre=0
5        left=0
6        right=n-1
7        while left<n and right<n:
8            area=(right-left)*(min(height[left],height[right]))
9            maxAre=max(maxAre,area)
10            if (min(height[left],height[right]))==height[left]:
11                left+=1
12            else:
13                right-=1
14        return maxAre
15
16        
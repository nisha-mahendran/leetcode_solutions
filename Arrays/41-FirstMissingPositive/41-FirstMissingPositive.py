# Last updated: 11/30/2026, 4:01:12 PM
1class Solution:
2    def firstMissingPositive(self, nums: list[int]) -> int:
3        n=len(nums)
4        i=0
5        while i<n:
6            correct=nums[i]-1
7            if 0<nums[i]<=n and nums[i]!=nums[correct]:
8                nums[i],nums[correct]=nums[correct],nums[i]
9            else:
10                i+=1
11        for i in range(n):
12            if nums[i]!=i+1:
13                return i+1
14        return n+1
15
16
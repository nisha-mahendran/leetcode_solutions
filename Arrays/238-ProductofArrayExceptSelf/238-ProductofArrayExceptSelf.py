# Last updated: 12/16/2026, 8:05:21 AM
1class Solution:
2    def productExceptSelf(self, nums: list[int]) -> list[int]:
3        op=[]
4        n=len(nums)
5        prefi=1
6        suffi=1
7        for num in nums:
8            op.append(prefi)
9            prefi*=num
10        for i in range(n-1,-1,-1):
11            op[i]*=suffi
12            suffi*=nums[i]
13        return op
14
15
16        
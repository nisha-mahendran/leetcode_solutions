# Last updated: 12/18/2026, 9:57:39 AM
1class Solution:
2    def maxSubArray(self, nums: list[int]) -> int:
3        sum=0
4        largest=max(nums)
5        for num in nums:
6            sum=max(num,sum+num)
7            largest=max(sum,largest)
8        return largest
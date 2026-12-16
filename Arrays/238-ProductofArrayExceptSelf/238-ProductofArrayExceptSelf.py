# Last updated: 12/16/2026, 7:59:16 AM
1class Solution:
2    def productExceptSelf(self, nums: list[int]) -> list[int]:
3        prefix=[]
4        suffix=[]
5        op=[]
6        n=len(nums)
7        prefi=1
8        suffi=1
9        for num in nums:
10            prefix.append(prefi)
11            prefi*=num
12        for i in range(n-1,-1,-1):
13            suffix.append(suffi)
14            suffi*=nums[i]
15        for i in range(n):
16            op.append(prefix[i]*suffix[n-i-1])
17        return op
18
19
20        
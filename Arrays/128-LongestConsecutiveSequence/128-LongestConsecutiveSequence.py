# Last updated: 12/6/2026, 10:22:21 AM
1class Solution:
2    def longestConsecutive(self, nums: list[int]) -> int:
3        numsSet=set(nums)
4        lcs=0
5        for num in numsSet:
6            if num-1 not in numsSet:
7                count=1
8                while num+1 in numsSet:
9                    count+=1
10                    num+=1
11                lcs=max(lcs,count)
12        return lcs
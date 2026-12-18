# Last updated: 12/18/2026, 11:25:27 AM
1class Solution:
2    def searchRange(self, nums: list[int], target: int) -> list[int]:
3        n=len(nums)
4        left=0
5        right=n-1
6        first=-1
7        last=-1
8        while left<=right:
9            mid=(left+right)//2
10            if target == nums[mid]:
11                first=mid
12                right=mid-1
13            elif target<nums[mid]:
14                right=mid-1
15            else:
16                left=mid+1
17        left=0
18        right=n-1
19        while left<=right:
20            mid=(left+right)//2
21            if target == nums[mid]:
22                last=mid
23                left=mid+1
24            elif target<nums[mid]:
25                right=mid-1
26            else:
27                left=mid+1       
28        return [first,last]
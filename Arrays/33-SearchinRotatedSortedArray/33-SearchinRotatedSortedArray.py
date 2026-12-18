# Last updated: 12/18/2026, 12:34:15 PM
1class Solution:
2    def search(self, nums: list[int], target: int) -> int:
3        n=len(nums)
4        left=0
5        right=n-1
6        while left<=right: 
7            mid=(left+right)//2 
8            if target == nums[mid]:
9                return mid 
10            elif nums[left]<=nums[mid]:
11                if nums[left]<=target<nums[mid]:
12                    right=mid-1
13                else:
14                    left=mid+1
15            else:
16                if nums[mid]<target<=nums[right]:
17                    left=mid+1 
18                else:
19                    right=mid-1
20        return -1
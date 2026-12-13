# Last updated: 12/13/2026, 9:10:30 AM
1class Solution:
2    def sortColors(self, nums: list[int]) -> None:
3        """
4        Do not return anything, modify nums in-place instead.
5        """
6        n=len(nums)
7        low=0
8        mid=0
9        high=n-1
10        while mid<=high:
11            if nums[mid]==0:
12                (nums[low],nums[mid])=(nums[mid],nums[low])
13                low+=1
14                mid+=1
15            elif nums[mid]==1:
16                mid+=1
17            else:
18                (nums[mid],nums[high])=(nums[high],nums[mid])
19                high-=1
20
21
22
23
24        
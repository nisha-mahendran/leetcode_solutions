# Last updated: 11/29/2026, 9:28:01 AM
1class Solution:
2    def productExceptSelf(self, nums: list[int]) -> list[int]:
3        pre=1
4        suc=1
5        answer=[]
6        n=len(nums)
7        for i in range(n):
8            answer.append(pre)
9            pre*=nums[i]
10        for i in range(n-1,-1,-1):
11            answer[i]*=suc
12            suc*=nums[i]
13        return answer 
14
15            
16
17
18        
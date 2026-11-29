# Last updated: 11/29/2026, 9:13:27 AM
1class Solution:
2    def productExceptSelf(self, nums: list[int]) -> list[int]:
3        pre=1
4        preL=[]
5        suc=1
6        sucL=[]
7        answer=[]
8        n=len(nums)
9        for i in range(n):
10            preL.append(pre)
11            pre*=nums[i]
12        for i in range(n-1,-1,-1):
13            sucL.append(suc)
14            suc*=nums[i]
15        for i in range(n):
16            ans=preL[i]*sucL[n-i-1]
17            answer.append(ans)
18        return answer
19
20            
21
22
23        
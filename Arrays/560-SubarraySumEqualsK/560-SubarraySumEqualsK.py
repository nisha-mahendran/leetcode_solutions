# Last updated: 12/18/2026, 8:47:57 AM
1class Solution:
2    def subarraySum(self, nums: List[int], k: int) -> int:
3        sum=0
4        count=0
5        hashmap={0:1}
6        for num in nums:
7            sum+=num
8            if sum-k in hashmap:
9                count+=hashmap[sum-k]
10            if sum not in hashmap:
11                hashmap[sum]=1
12            else:
13                hashmap[sum]+=1 
14        return count 
15
16
17
18
19
20        
21
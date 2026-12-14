# Last updated: 12/14/2026, 7:17:22 PM
1class Solution:
2    def lengthOfLongestSubstring(self, s: str) -> int:
3        longest=0
4        count=0
5        n=len(s)
6        current=set()
7        j=0
8        for i in range(n):
9            while i+j<n and s[i+j] not in current:
10                current.add(s[i+j])
11                count+=1
12                j+=1
13            longest=max(count,longest)
14            count=0 
15            j=0
16            current=set()
17        return longest 
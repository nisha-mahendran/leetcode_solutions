# Last updated: 12/15/2026, 6:41:52 AM
1class Solution:
2    def lengthOfLongestSubstring(self, s: str) -> int:
3        n=len(s)
4        current=set()
5        longest=0
6        i=0
7        j=0
8        while j<n and i<=j :
9            if s[j] not in current:
10                current.add(s[j])
11            else:
12                while s[j] in current:
13                    current.remove(s[i])
14                    i+=1
15                current.add(s[j])
16            longest=max(longest,j-i+1)
17            j+=1
18        return longest 
19
20
21
# Last updated: 11/30/2026, 5:52:03 PM
1class Solution:
2    def isSubsequence(self, s: str, t: str) -> bool:
3        i=0
4        j=0
5        ans=False
6        if s=="":
7            return True
8        if t=="":
9            return False
10        while i<len(s) and j<len(t):
11            if s[i]==t[j]:
12                if i==len(s)-1:
13                    ans=True
14                i+=1
15                j+=1
16            else:
17                j+=1
18        return ans
19        
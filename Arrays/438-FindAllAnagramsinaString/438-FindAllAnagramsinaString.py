# Last updated: 12/14/2026, 4:01:24 PM
1class Solution:
2    def findAnagrams(self, s: str, p: str) -> list[int]:
3        P={}
4        SW={}
5        op=[]
6        n=len(s)
7        m=len(p)
8        i=0
9        j=m-1
10        if n<m:
11            return []
12        for char in p:
13            if char not in P:
14                P[char]=1
15            else:
16                P[char]+=1
17        for k in range(m):
18            if s[k] in P and s[k] not in SW:
19                SW[s[k]]=1
20            elif s[k] in P and s[k] in SW:
21                SW[s[k]]+=1
22        while j<n:
23            if P==SW:
24                op.append(i)
25            if s[i] in SW:
26                SW[s[i]]-=1
27            i+=1
28            j+=1
29            if j<n:
30                if s[j] in P and s[j] in SW:
31                    SW[s[j]]+=1
32                elif s[j] in P and s[j] not in SW:
33                    SW[s[j]]=1
34        return op
35
36
37
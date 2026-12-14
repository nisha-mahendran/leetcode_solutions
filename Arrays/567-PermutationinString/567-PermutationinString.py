# Last updated: 12/14/2026, 6:27:10 PM
1class Solution:
2    def checkInclusion(self, s1: str, s2: str) -> bool:
3        S1={}
4        SW={}
5        n=len(s2)
6        m=len(s1)
7        i=0
8        j=m-1
9        if m>n:
10            return False 
11        if n<m:
12            return []
13        for char in s1:
14            if char not in S1:
15                S1[char]=1
16            else:
17                S1[char]+=1
18        for k in range(m):
19            if s2[k] in S1 and s2[k] not in SW: #!!!!!!!!!!!!!!!!
20                SW[s2[k]]=1
21            elif s2[k] in S1 and s2[k] in SW:
22                SW[s2[k]]+=1
23        while j<n: #takes O(n)
24            if S1==SW: #takes O(m)
25                return True 
26            if s2[i] in SW:
27                SW[s2[i]]-=1
28            i+=1
29            j+=1
30            if j<n:
31                if s2[j] in S1 and s2[j] in SW:
32                    SW[s2[j]]+=1
33                elif s2[j] in S1 and s2[j] not in SW:
34                    SW[s2[j]]=1
35        return False
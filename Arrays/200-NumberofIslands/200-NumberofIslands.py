# Last updated: 12/22/2026, 7:56:39 AM
1class Solution:
2    def numIslands(self, grid: List[List[str]]) -> int:
3        m=len(grid)
4        n=len(grid[0])
5        def dfs(i,j):
6            if i<0 or i>=m or j<0 or j>=n:
7                return 
8
9            if grid[i][j]=="0":
10                return 
11
12            grid[i][j]="0"
13
14            dfs(i-1,j)
15            dfs(i+1,j)
16            dfs(i,j-1)
17            dfs(i,j+1) 
18
19        count=0
20        for i in range(m):
21            for j in range(n):
22                if grid[i][j]=="1":
23                    count+=1
24                    dfs(i,j)
25        return count 
26
27
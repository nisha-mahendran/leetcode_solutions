# Last updated: 12/23/2026, 7:59:35 AM
1"""
2# Definition for a Node.
3class Node:
4    def __init__(self, val = 0, neighbors = None):
5        self.val = val
6        self.neighbors = neighbors if neighbors is not None else []
7"""
8
9from typing import Optional
10class Solution:
11    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
12        visited={}
13        if not node:
14            return None
15        def dfs(node):
16            if node in visited:
17                return visited[node]
18            clone=Node(node.val)
19            visited[node]=clone
20            for neighbour in node.neighbors:
21                clone.neighbors.append(dfs(neighbour))
22            return clone
23        return dfs(node)
24            
25        
26
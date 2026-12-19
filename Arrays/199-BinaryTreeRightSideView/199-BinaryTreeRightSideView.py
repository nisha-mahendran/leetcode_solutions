# Last updated: 12/19/2026, 2:28:13 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def rightSideView(self, root: TreeNode | None) -> list[int]:
9        from collections import deque 
10        if not root:
11            return []
12
13        q=deque([root])
14        op=[]
15
16        while q:
17            n=len(q)
18            for i in range(n):
19                node=q.popleft() 
20                
21                if node.left :
22                    q.append(node.left)
23                if node.right:
24                    q.append(node.right)
25            op.append(node.val)
26
27        return op
28
29
30
31        
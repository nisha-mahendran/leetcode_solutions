# Last updated: 12/19/2026, 2:14:13 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
9        from collections import deque 
10        if not root:
11            return []
12
13        queue=deque([root])
14        op=[]
15
16        while queue:
17            n=len(queue)
18            level=[]
19            for i in range(n):
20                node=queue.popleft()
21                level.append(node.val)
22                if node.left:
23                    queue.append(node.left)
24                if node.right:
25                    queue.append(node.right)
26            op.append(level)
27        return op
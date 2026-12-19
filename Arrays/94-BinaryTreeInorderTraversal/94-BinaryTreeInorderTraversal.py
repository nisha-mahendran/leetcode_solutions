# Last updated: 12/19/2026, 11:03:26 AM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
9        result=[]
10        def dfs(node):
11            if not node:
12                return 
13
14            dfs(node.left)
15            result.append(node.val)
16            dfs(node.right)
17
18        dfs(root)
19        return result 
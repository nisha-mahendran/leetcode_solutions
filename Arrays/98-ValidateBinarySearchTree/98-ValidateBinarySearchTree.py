# Last updated: 12/20/2026, 10:18:52 AM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def isValidBST(self, root: TreeNode | None) -> bool:
9        def dfs(node,low,high):
10            if not node:
11                return True
12
13            if node.val<=low or node.val>=high:
14                return False
15
16            return (dfs(node.left,low,node.val) and dfs(node.right,node.val,high))
17
18        return dfs(root,-inf,inf)
19    
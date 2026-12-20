# Last updated: 12/20/2026, 11:19:44 AM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
9        result=[]
10        def dfs(node):
11            if not node:
12                return 0
13
14            dfs(node.left)
15            result.append(node.val)
16            dfs(node.right)
17
18        dfs(root)
19        return result[k-1]
20    
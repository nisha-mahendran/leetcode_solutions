# Last updated: 12/19/2026, 11:48:10 AM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
9        count = 0 
10
11        def countPath(node,currSum):
12            nonlocal count
13
14            if not node :
15                return 
16
17            currSum+=node.val
18            if currSum==targetSum:
19                count+=1
20
21            countPath(node.left,currSum)
22            countPath(node.right,currSum)
23
24        def dfs(node):
25            if not node:
26                return 
27
28            countPath(node,0)
29
30            dfs(node.left)
31            dfs(node.right)
32
33        dfs(root)
34        return count 
35            
36
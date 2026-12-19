# Last updated: 12/19/2026, 12:18:56 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
9        hashMap={0:1}
10        count=0
11        def dfs(node,currSum):
12            nonlocal count
13            if not node:
14                return 
15            
16            currSum+=node.val
17
18            if currSum-targetSum in hashMap:
19                count+=hashMap[currSum-targetSum]
20
21            if currSum in hashMap:
22                hashMap[currSum]+=1
23            else:
24                hashMap[currSum]=1
25
26            dfs(node.left,currSum)
27            dfs(node.right,currSum)
28
29            hashMap[currSum]-=1
30            
31        dfs(root,0)
32        return count
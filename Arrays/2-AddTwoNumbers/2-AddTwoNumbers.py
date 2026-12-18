# Last updated: 12/18/2026, 3:47:06 PM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
8        dummy=ListNode(0)
9        carry=0
10        curr=dummy
11
12        while l1 or l2 or carry:
13            if l1:
14                val1=l1.val
15            else:
16                val1=0
17            if l2:
18                val2=l2.val
19            else:
20                val2=0
21
22            total=val1+val2+carry
23            carry=total//10
24            digit=total%10
25
26            curr.next=ListNode(digit)
27            curr=curr.next
28
29            if l1:
30                l1=l1.next
31            if l2:
32                l2=l2.next
33            
34        return dummy.next 
35
36
37
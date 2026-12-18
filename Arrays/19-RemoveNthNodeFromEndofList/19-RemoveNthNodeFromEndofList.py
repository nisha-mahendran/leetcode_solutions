# Last updated: 12/18/2026, 6:17:45 PM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
8        dummy=ListNode(0)
9        dummy.next=head
10        slow=dummy
11        fast=dummy
12        i=0
13        while i<n:
14            fast=fast.next 
15            i+=1
16
17        while fast.next:
18            slow=slow.next
19            fast=fast.next
20
21        slow.next=slow.next.next
22
23        return dummy.next
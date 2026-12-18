# Last updated: 12/18/2026, 3:20:38 PM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6class Solution:
7    def swapPairs(self, head: ListNode | None) -> ListNode | None:
8        dummy=ListNode(0)
9        dummy.next=head
10        prev=dummy
11
12        while prev.next and prev.next.next:
13            first=prev.next
14            second=first.next
15
16            first.next=second.next
17            second.next=first
18            prev.next=second
19
20            prev=first
21        
22        return dummy.next
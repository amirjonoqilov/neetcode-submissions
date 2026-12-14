# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        yod = 0
        dummy = ListNode()
        cur = dummy

        while l1 or l2 or yod != 0:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            total = v2 + v1 + yod
            num = total % 10
            yod = total // 10
            cur.next = ListNode(num)
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            cur = cur.next

        return dummy.next
            

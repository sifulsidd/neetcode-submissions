# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        d1 = dummy
        plusOne = False
        while l1 or l2 or plusOne:
            first = l1.val if l1 else 0
            second = l2.val if l2 else 0
            res = 0
            if plusOne:
                res += 1
                plusOne = False 
            res += first + second
            if res >= 10:
                plusOne = True
                res -= 10
            d1.next = ListNode(res)
            d1 = d1.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next


            
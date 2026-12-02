# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        nums=[]
        while head:
            nums.append(head.val)
            head=head.next
        nums.pop(len(nums)-n)
        dummy=ListNode()
        tail=dummy
        for num in nums:
            tail.next=ListNode(num)
            tail=tail.next
        return dummy.next
        
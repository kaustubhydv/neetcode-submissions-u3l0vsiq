# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        array = []
        tmp = head
        while tmp is not None:
            array.append(tmp.val)
            tmp = tmp.next
        arr = array[left-1 : right]
        rvr = arr[::-1]
        array = [*array[:left-1], *rvr, *array[right:]]
        dummy = ListNode()
        tmp = dummy
        for val in array:
            dummy.next = ListNode(val)
            dummy = dummy.next
        return tmp.next
        
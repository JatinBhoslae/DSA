# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def oddEvenList(self, head):
        if head is None or head.next is None:       # If LL contain 0 or 1 elements then return directly head
            return head

        odd = head              # Assign head to odd to start the linklist  
        even = head.next        # Store first even element 
        evenHead = even         # for last odd LL element we have to add further all even LL elements, so we storing first even element 

        while even and even.next:       # At time we doing 2 operation, connect next odd elemetns to current odd and connect next even elments to current even and at the end moving odd and even pointers
            odd.next = even.next        # First we connect 1  to 3, i.e we are connecting 2nd odd elements ot the 1st odd element
            odd = odd.next              # And then moving odd pointer to the next element and that is 3 that we connect in previous stmt

            even.next = odd.next        # Then connect 2 to 4, i.e we are connectin 2nd even element to the 1st even element 
            even = even.next            # And same move even pointer to the next element and that i 4 that we connect in previous stmt

        odd.next = evenHead             # After sepration of odd and even LL, at the end we connect even LL first element to the last element of off LL

        return head


'''
Odd Even Linked List

Given the head of a singly linked list, group all the nodes with odd indices together followed by the nodes with even indices, and return the reordered list.
The first node is considered odd, and the second node is even, and so on.
Note that the relative order inside both the even and odd groups should remain as it was in the input.
You must solve the problem in O(1) extra space complexity and O(n) time complexity.

Example 1:
Input: head = [1,2,3,4,5]
Output: [1,3,5,2,4]

Example 2:
Input: head = [2,1,3,5,6,4,7]
Output: [2,3,6,7,1,5,4]
'''

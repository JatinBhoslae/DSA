#-----------------------------------------------
#? TWO PASS APPROCH
# ----------------------------------------------

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        curr = head
        length = 0
        while curr :            # First we calculate length of LL
            length += 1
            curr = curr.next
        
        if n == length :        # If the length and n is same that mean we have to remove first element from LL
            head = head.next
            return head 
    
        k = length - n + 1      # Check which element we have to remove from front
        curr = head
        pos = 1                 # To verify with k

        while curr.next :       # We are stoping before removable node
            pos += 1            # inc pos
            if k == pos :       # check k is eual to pos
                curr.next = curr.next.next      # IF  yes then we just assign next to next address to the current 
                break           # Now we remove the element so no need to check further loop 
            curr = curr.next    
        return head

# You're using the two-pass approach:
# 1. First pass: Calculate the total length.
# 2. Second pass: Find the node just before the node to delete and update its next pointer.

#-----------------------------------------------
#? SLOW AND FAST APPROCH
# ----------------------------------------------

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        slow = head
        fast = head

        # Step 1: Move fast n steps ahead
        for i in range(n):
            fast = fast.next

        # Step 2: If fast becomes None, remove head
        if fast is None :
            head = head.next
            return head

        # Step 3: Move both pointers together
        while fast.next :
            slow = slow.next
            fast = fast.next

        # Step 4: Delete the required node
        slow.next = slow.next.next

        return head
    
    
'''
Remove Nth Node From End of List

Given the head of a linked list, remove the nth node from the end of the list and return its head.

Example 1:
Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]

Example 2:
Input: head = [1], n = 1
Output: []

Example 3:
Input: head = [1,2], n = 1
Output: [1]
'''

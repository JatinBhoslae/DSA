# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseList(self, head):
        current = head                 # Start traversing from the head
        prev = None                    # Previous node is initially None

        while current:                 # Continue until current becomes None
            nextNode = current.next    # Save the next node before changing the link cz use this to move further in Linked List
            current.next = prev        # Reverse the current node's next pointer
            prev = current             # Move prev to the current node --> this prev will get assign to current.next in next iteration
            current = nextNode         # Move current to the original next node --> For traversing

        return prev                    # Return prev as the new head

# They want us to reverse a singly linked list. The last node should become the new head, 
# and every node's next pointer should point to the previous node instead of the next node.

# Approach
# 1.Initialize pointers: Set current = head to start traversal and prev = None because the new last node must point to None.
# 2.Traverse the list: Use while current to process every node.
# 3.Save the next node: nextNode = current.next before changing the pointer, so we do not lose access to the remaining list.
# 4.Reverse the link: current.next = prev to make the current node point backward.
# 5.Move prev forward: prev = current, so the current node becomes the previous node for the next iteration.
# 6.Move current forward: current = nextNode to continue traversing the original list.
# 7.Return the new head: return prev, because after the loop prev points to the original last node, which is now the new head.

'''
Reverse Linked List

Given the head of a singly linked list, reverse the list, and return the reversed list. 

Example 1:
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]

Example 2:
Input: head = [1,2]
Output: [2,1]

Example 3:
Input: head = []
Output: []
'''


class Solution:
    def reverseList(self, head):

        # Base condition
        if head is None or head.next is None:
            return head

        # Recursive call
        newHead = self.reverseList(head.next)

        # Reverse the link
        head.next.next = head
        head.next = None

        return newHead
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):

        current = head                     # Start traversing from the head
        length = 0                         # Store the length of the linked list

        while current:                     # Traverse until current becomes None
            length += 1                    # Increase the length by 1
            current = current.next         # Move to the next node

        mid = length // 2                  # Find the middle index

        current = head                     # Start again from the head

        for i in range(mid):               # Move current to the middle position
            current = current.next         # Move one node forward

        return current                     # Return the middle node

# Approach
# 1.Assign head to current: current = head so we can traverse the linked list without changing the original head.
# 2.Find the length: Use while current to traverse every node and increase length using length += 1.
# 3.Find the middle position: Calculate mid = length // 2. 
# This gives the correct index for the middle node, including the second middle node for an even-length list.
# 4.Start from the head again: current = head because the first traversal has already moved current to None.
# 5.Move to the middle: Use for i in range(mid) and move current = current.next until it reaches the middle node.
# 6.Return the middle node: return current. 
# Since the node is still connected to the remaining nodes through .next, all nodes after the middle are also accessible.

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):

        slow, fast = head, head            # Initialize both pointers at the head

        while fast and fast.next:          # Continue while fast can move two steps
            slow = slow.next               # Move slow one step
            fast = fast.next.next          # Move fast two steps

        return slow                        # Return the middle node

# They want us to find and return the middle node of a singly linked list. 
# If the list has an odd number of nodes, return the exact middle node; 
# if it has an even number of nodes, return the second middle node. 
# We should return the node itself, not just its value, 
# so all the nodes after it remain connected and can still be traversed.

# Approach
# 1.Initialize both pointers at the head: slow, fast = head, head.
# 2.Run the loop while fast and fast.next exist: while fast and fast.next.
# 3.Move slow one step: slow = slow.next.
# 4.Move fast two steps: fast = fast.next.next.
# 5.When fast reaches the end, slow is at the middle node.
# 6.Return slow: return slow, which returns the middle node along with all remaining nodes connected through .next.

'''
Middle of the Linked List

Given the head of a singly linked list, return the middle node of the linked list.
If there are two middle nodes, return the second middle node.

Example 1:
Input: head = [1,2,3,4,5]
Output: [3,4,5]
Explanation: The middle node of the list is node 3.

Example 2:
Input: head = [1,2,3,4,5,6]
Output: [4,5,6]
Explanation: Since the list has two middle nodes with values 3 and 4, we return the second one.
'''

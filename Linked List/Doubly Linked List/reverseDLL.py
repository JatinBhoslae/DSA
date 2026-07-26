class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val      # Store the value of the node
        self.next = next    # Store the reference to the next node
        self.prev = prev    # Store the reference to the previous node

class Solution(object):
    def ReverseDLL(self, head):
        current = head          # Start traversing from the head
        newHead = None          # Store the new head of the reversed linked list

        while current:          # Traverse through every node
            newHead = current   # Store the current node as the latest new head
            current.next, current.prev = current.prev, current.next     # Swap the next and previous pointers
            current = current.prev  # Move to the original next node
                                    # After swapping, the original next node is now in current.prev
        return newHead          # Return the original last node as the new head

# Create the linked list
values = [20,30,40]
head = ListNode(10)

current = head
for value in values:
    current.next = ListNode(value)      # Create a Node and assign to current.next
    current.next.prev = current         # The new node points back to the current node
    current = current.next              # Move current to the new node

# Reverse the Linked List
s = Solution()
head = s.ReverseDLL(head)

# Print the linked list
current = head
print("None", end = " -> ")
while current:
    print(current.val, end = " -> ")
    current = current.next

print("None")

# They want us to reverse the direction of a doubly linked list. 
# The first node should become the last node, the last node should become the new head, 
# and every node's next and prev connections must be swapped.

# Approach
# 1.Start from the head: Set current = head and initialize newHead = None to store the new head of the reversed linked list.
# 2.Traverse the list: Use while current to process every node.
# 3.Store the current node: Set newHead = current, so the latest processed node can become the new head.
# 4.Swap the pointers: current.next, current.prev = current.prev, current.next.
# 5.After swapping, the original next node is stored in current.prev, so use current = current.prev.
# 6.Return the new head: After all nodes are processed, return newHead.

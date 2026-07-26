class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val      # Store the value of the node
        self.next = next    # Store the reference to the next node
        self.prev = prev    # Store the reference to the previous node

class Solution(object):
    def DeleteNode(self, head, value):
        
        if head.val == value:           # Check if the head node contains the value to delete
            head = head.next            # Move head to the next node
            if head:
                head.prev = None        # If a new head exists, remove its previous connection
            return head                 # Return the updated head
    
        current = head                              # Start traversing from the head
        while current.next :                        # Continue while a next node exists
            if current.next.val == value:           # Check if the next node contains the value to delete
                current.next = current.next.next    # Skip the node to be deleted
                if current.next:                    # If a next node exists, connect it back to current
                    current.next.prev = current
                return head                         # Return the updated head
            
            current = current.next                  # Move current to the next node
        return head                                 # Return the updated head

# Create the Linked List
values = [10,20,30]
head = ListNode(5)
current = head
for value in values:
    current.next = ListNode(value)      # Create a Node and assign to current.next
    current.next.prev = current         # The new node points back to the current node
    current = current.next              # Move current to the next node
    
# Delete a node from the Linked List
s = Solution()
head = s.DeleteNode(head, 10)

# Print the Linked List
current = head
while current:
    print(current.val, end = " -> ")
    current = current.next

print("None")

# Print the Linked List but in reverse direction
current = head
while current.next:
    current = current.next
    
while current:
    print(current.val, end = " -> ")
    current = current.prev

print("None")

# They want us to delete a node containing a given value from a doubly linked list. 
# If the value is in the head, update the head to the next node; otherwise, 
# Find the node and remove it while keeping both next and prev links correct.

# Approch
# 1.Check whether the head contains the value: if head.val == value → move head to head.next.
# 2.If a new head exists: if head → set head.prev = None because the new head has no previous node.
# 3.Assign the head to current: current = head so we can traverse the linked list.
# 4.Run the loop while a next node exists: while current.next.
# 5.Check whether the next node contains the value: if current.next.val == value.
# 6.Skip the node to delete: current.next = current.next.next.
# 7.If a next node exists, fix its previous link: if current.next → current.next.prev = current.
# 8.If the value is not found, move forward: current = current.next.
# 9.Return the updated head.
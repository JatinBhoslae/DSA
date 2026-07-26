class Solution(object):
    def lengthfLinkedList(self, head):
        length = 0                  # Used to count the number of nodes
        current = head              # Start traversing from the head node

        while current:              # Continue while current is not None
            length += 1             # Count the current node
            current = current.next  # Move current to the next node by assigning the next node's reference

        return length               # Return the total number of nodes    
    
# Count how many nodes are present in the linked list.

# Approach
# 1.Initialize length = 0 because initially, no nodes have been counted.
# 2.Start current at head to begin traversing from the first node.
# 3.While current is not None, count the current node using length += 1.
# 4.Move to the next node using current = current.next.
# 5.When current becomes None, traversal is complete, so return length.
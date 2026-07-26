class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val      # Store the value of the node
        self.next = next    # Store the reference to the next node

class Solution(object):
    def searchElementInLL (self,head,node):
        current = head      # Start traversing from the head node
        while current :     # Continue while current is not None
            if current.val == node:     # Check wether current.val is matching with node
                return True
            current = current.next      # Move current to the next node by assigning the next node's reference
        return False

values = [20, 30, 40]                        
head = ListNode(10)                            
current = head                                  

for value in values:                            
    current.next = ListNode(value)              
    current = current.next  

s = Solution()
print(s.searchElementInLL(head,20))
print(s.searchElementInLL(head,50))

# Search for a given value in the linked list. 
# Return True if the value exists in any node; otherwise, return False.

# Approach
# 1.Start current from head to begin traversing the linked list.
# 2.While will run till current is not None.
# 3.Compare current.val with node for each node.
# 4.If they match, immediately return True because the element has been found.
# 5.If they do not match, move to the next node using current = current.next.
# 6.If current becomes None, the entire list has been searched, so return False.
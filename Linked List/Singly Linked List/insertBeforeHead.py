# Definition of a Linked List Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val      # Store the value of the node
        self.next = next    # Store the reference to the next node

# --------------------------------------------------
# Insert a new node at the beginning of the linked list
# --------------------------------------------------

class Solution(object):
    def insertAtHead(self, head, val):          # Insert a new node at the beginning of the linked list
        newNode = ListNode(val)                 # Create a new node with the given value
        newNode.next = head                     # Connect the new node to the current head
        return newNode

# ---------------------------------------------------------
# Insert a new node after the given node of the linked list
# ---------------------------------------------------------
class Solution(object):
    def insertAfterNode(self,head,val,node):    # Insert a new node after the given node of the linked list
        curr = head
        while curr :
            if curr.val == node :
                newNode = ListNode(val)
                newNode.next = curr.next
                curr.next = newNode
                return "success"
            curr = curr.next
        return "Failure"

# --------------------------------------------------
# Insertion at the tail of Linked List
# --------------------------------------------------

class Solution:
    def insertAtTail(self, head, val):          # Insert at the tail of Linked List
        if head == None:                        # If Linked List is empty
            newNode = ListNode(val)
            head = newNode
            return head
        curr = head                             # If the Linked List is not empty
        while curr.next :                       # First reach to the last node of LL
            curr = curr.next
        newNode = ListNode(val)                 # Simply create newNode and give value 
        curr.next = newNode                     # and final assign newNode address to the curr.next
        return head 

# --------------------------------------------------
# Method 1: Creating nodes directly using .next
# --------------------------------------------------

# head = ListNode(10)
# head.next = ListNode(20)
# head.next.next = ListNode(30)

# --------------------------------------------------
# Method 2: Creating nodes using a current pointer
# --------------------------------------------------

# head = ListNode(10)                           # Create the first node
# current = head                                # Start the current pointer at the head

# current.next = ListNode(20)                   # Create and connect the second node
# current = current.next                        # Move current to the newly created node

# current.next = ListNode(30)                   # Create and connect the third node
# current = current.next                        # Move current to the newly created node


# --------------------------------------------------
# Method 3: Creating nodes using a for loop
# --------------------------------------------------

values = [20, 30, 40]                           # Store the values for the remaining nodes
head = ListNode(10)                             # Store the values for the remaining nodes
current = head                                  # Start the current pointer at the head

for value in values:                            # Traverse through every value in the list
    current.next = ListNode(value)              # Create a new node and connect it to the current node
    current = current.next                      # Move current to the newly created node


solution = Solution()
head = solution.insertAtHead(head, 5)


# --------------------------------------------------
# Traverse and print the linked list
# --------------------------------------------------

current = head                                  # Start traversing from the head

while current:                                  # Continue until current becomes None
    print(current.val, end=" -> ")              # Print the value of the current node
    current = current.next                      # Move to the next node

print("None")                                   # Print None to show the end of the linked list
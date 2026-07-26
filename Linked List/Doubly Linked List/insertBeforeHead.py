class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val      # Store the value of the node
        self.next = next    # Store the reference to the next node
        self.prev = prev    # Store the reference to the prev node

class Solution(object):
    def InsertNodeBeforeHead(self, head, value):
        NewNode = ListNode(value)       #  Create a new node
        NewNode.next = head             # New node points forward to the old head
        head.prev = NewNode             # Old head points backward to the new node
        return NewNode                  # New node becomes the new head

# Create the linked list
values = [20,30,40]
head = ListNode(10)

current = head
for value in values:
    current.next = ListNode(value)      # Create a Node and assign to current.next
    current.next.prev = current         # The new node points back to the current node
    current = current.next              # Move current to the new node

# Insert a node before the head
s = Solution()
head = s.InsertNodeBeforeHead(head,5)

# Print the linked list
current = head
while current:
    print(current.val, end = " -> ")
    current = current.next

print("None")

# Print the linked list but in reverse direction
current = head
while current.next:         # Move to the last node
    current = current.next

while current:              # Traverse backward
    print(current.val, end =" -> ")
    current = current.prev
    
print("None")

# They want us to insert a new node before the current head of a doubly linked list. 
# The new node should point to the old head using newNode.next = head, 
# and the old head should point back to the new node using head.prev = newNode. 
# Finally, the new node becomes the new head of the linked list.

# Approch
# 1.Create a new node: newNode = ListNode(value).
# 2.Connect the new node to the old head: newNode.next = head.
# 3.Connect the old head back to the new node: head.prev = newNode.
# 4.Return newNode because it becomes the new head.

# Definition of Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteMiddle(self, head):

        # If only one node exists, delete it
        if head.next is None:
            return None

        # Initialize slow and fast pointers
        slow = head
        fast = head
        prev = None

        # Find the middle node
        while fast and fast.next:
            prev = slow          # Store previous node
            slow = slow.next     # Move slow by one step
            fast = fast.next.next  # Move fast by two steps

        # Delete the middle node by skipping it
        prev.next = slow.next

        return head


# Take input
n = int(input("Enter number of nodes: "))

values = list(map(int, input("Enter node values: ").split()))

# Create linked list
if n > 0:
    head = ListNode(values[0])
    current = head

    for i in range(1, n):
        current.next = ListNode(values[i])
        current = current.next
else:
    head = None

# Delete middle node
obj = Solution()
head = obj.deleteMiddle(head)

# Print the updated linked list
current = head

if current is None:
    print("Linked list is empty")
else:
    while current:
        print(current.val, end=" ")
        current = current.next

'''
Given the head of a singly linked list, delete the middle node and return the updated linked list.

Examples:
- 1 → 2 → 3 → 4 → 5 → 1 → 2 → 4 → 5
- 1 → 2 → 3 → 4 → 1 → 2 → 4
Important:
- For an odd-length list, delete the exact middle node.
- For an even-length list, delete the second middle node.
- If there is only one node, return None.

## Logic / Approach - Slow and Fast Pointer

1. Initialize three pointers: slow, fast and prev.

2. Move slow one step and fast two steps in each iteration.
3. Before moving slow, update prev to store the previous node.
4. When fast reaches the end, slow points to the middle node and prev points to the node before it.

5. Delete the middle node by connecting prev directly to slow.next.
6. Return the updated head.

Important line:
prev.next = slow.next
This skips the middle node and removes it from the linked list.
'''
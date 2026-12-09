
# Definition of Node
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def getIntersectionNode(self, headA, headB):

        # Initialize two pointers
        curr1 = headA
        curr2 = headB

        # Traverse until both pointers meet
        while curr1 != curr2:

            # If curr1 reaches the end, switch to headB
            curr1 = curr1.next if curr1 else headB

            # If curr2 reaches the end, switch to headA
            curr2 = curr2.next if curr2 else headA

        # Return the intersection node or None
        return curr1

###########################################################
# INPUT
###########################################################
# Function to create a linked list
def createList(values):
    if not values:
        return None

    head = ListNode(values[0])
    current = head

    for value in values[1:]:
        current.next = ListNode(value)
        current = current.next

    return head


# Take input for both linked lists
valuesA = list(map(int, input("Enter List A: ").split()))
valuesB = list(map(int, input("Enter List B: ").split()))

headA = createList(valuesA)
headB = createList(valuesB)

# Take intersection position in List A (0-based index)
pos = int(input("Enter intersection position in List A (-1 for no intersection): "))

# Create actual intersection by connecting List B's last node
# to the selected node in List A
if pos != -1 and headA is not None and headB is not None:
    intersection = headA

    for i in range(pos):
        intersection = intersection.next

    current = headB
    while current.next:
        current = current.next

    current.next = intersection

# Find intersection
obj = Solution()
result = obj.getIntersectionNode(headA, headB)

if result:
    print("Intersection at node with value:", result.val)
else:
    print("No intersection")


'''
Given the heads of two singly linked lists, find the node where both linked lists intersect.

Return:
- The actual intersection node if an intersection exists.
- None if there is no intersection.
Important: Intersection means both lists share the same node in memory, not just nodes having equal values.

Example:
List A
4 -> 1 -> "8" -> 4 -> 5

List B
5 ->6 -> 1 -> "8" -> 4 -> 5

double inverterd comma nodes are shared nodes.

## Logic / Approach - Two Pointer Switching

1. Initialize two pointers: curr1 at the head of List A and curr2 at the head of List B.

2. Move both pointers one step at a time.
3. When curr1 reaches the end of List A, redirect it to the head of List B.
4. When curr2 reaches the end of List B, redirect it to the head of List A.

5. Both pointers now travel the same total distance. This compensates for the difference in the lengths of the two lists.
6. Eventually:
   - If an intersection exists, both pointers meet at the same node.
   - If no intersection exists, both become None and the loop stops.
   
Important code lines:
# curr1 = curr1.next if curr1 else headB
# curr2 = curr2.next if curr2 else headA
These lines switch the pointers to the other linked list when they reach the end.
'''
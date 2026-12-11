
# Definition of a Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val       # Store the node value
        self.next = next     # Store the address of the next node


class Solution(object):

    def sortList(self, head):

        # Base condition:
        # If the linked list is empty or has only one node,
        # it is already sorted, so return it.
        if head is None or head.next is None:
            return head

        # Step 1: Find the middle of the linked list.
        slow = head
        fast = head
        prev = None

        # Move slow by 1 step and fast by 2 steps.
        # prev keeps track of the node before slow.
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        # Step 2: Split the linked list into two halves.
        # Break the connection between prev and slow.
        prev.next = None

        # Step 3: Recursively sort both halves.
        # Sort the first half.
        left = self.sortList(head)

        # Sort the second half.
        right = self.sortList(slow)

        # Step 4: Merge both sorted halves.
        return self.merge(left, right)


    def merge(self, left, right):

        # Create a dummy node to start the sorted linked list.
        SortedLL = ListNode(0)

        # curr is used to connect nodes to the result.
        curr = SortedLL

        # Compare nodes while both linked lists have elements.
        while left and right:

            # If the left node has a smaller value,
            # connect that existing node to the result.
            if left.val < right.val:
                curr.next = left

                # Move left to its next node.
                left = left.next

            # Otherwise, connect the right node.
            else:
                curr.next = right

                # Move right to its next node.
                right = right.next

            # Move curr forward after connecting a node.
            curr = curr.next

        # If left still contains nodes,
        # attach all remaining left nodes.
        if left:
            curr.next = left

        # Otherwise, attach all remaining right nodes.
        else:
            curr.next = right

        # Return the actual sorted list, skipping the dummy node.
        return SortedLL.next


# ---------------- INPUT ----------------

# Take the number of nodes from the user.
n = int(input("Enter number of nodes: "))

# Take node values and convert them into integers.
values = list(map(int, input("Enter node values: ").split()))

# Initially, the linked list is empty.
head = None

# Create the linked list if n is greater than 0.
if n > 0:
    head = ListNode(values[0])
    curr = head

    # Create the remaining nodes and connect them.
    for i in range(1, n):
        curr.next = ListNode(values[i])
        curr = curr.next


# ---------------- SORTING ----------------

# Create Solution object and call sortList().
result = Solution().sortList(head)


# ---------------- OUTPUT ----------------

# Start from the sorted linked list's head.
curr = result

print("Sorted Linked List:")

# Print every node until the end of the linked list.
while curr:
    print(curr.val, end=" -> ")
    curr = curr.next

print("None")


'''
Given the head of a singly linked list, sort the linked list in ascending order and return its sorted head.

For example:
Before sorting
    4 -> 2 -> 1 -> 5 -> 3 -> None

After sorting
    1 -> 2 -> 3 -> 4 -> 5 -> None

We need to rearrange the nodes so their values are in increasing order.

## Logic / Approach
We use Merge Sort, which follows the Divide and Conquer technique.

1. Base condition: If the linked list is empty or contains only one node, it is already sorted. Return it.

2. Find the middle: Use two pointers:
- slow moves one node at a time.
- fast moves two nodes at a time.
- prev stores the node before slow.

3. Divide: Break the linked list into two halves using prev.next = None.

4. Recursively sort: Call sortList() on both halves until each half contains only one node.

5. Merge: Compare the values of both sorted halves and connect the smaller existing node to the result.

6. Attach remaining nodes: Once one list becomes empty, connect the remaining part of the other list.

7. Return SortedLL.next because SortedLL is only a dummy starting node.
'''


class Solution:
    def sortList(self, head):
        if not head:
            return None
        def get_vals(node):
            values = []
            while node:
                values.append(node.val)
                node = node.next
            return values
        sorted_vals = sorted(get_vals(head))
        curr = head
        for val in sorted_vals:
            curr.val = val
            curr = curr.next
        return head
# Definition for singly-linked list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def rotateRight(self, head, k):

        # If the list is empty, has only one node,
        # or k is 0, there is nothing to rotate.
        if head is None or head.next is None or k == 0:
            return head

        curr = head
        length = 0

        # Step 1: Calculate the total number of nodes.
        while curr:
            length += 1
            curr = curr.next

        # Step 2: Reduce k because rotating by the list length
        # gives the original list.
        k = k % length

        # If k becomes 0, the original list remains unchanged.
        if k == 0:
            return head

        curr = head

        # Step 3: Calculate the position of the new tail.
        # Example: length = 5, k = 2
        # New tail position = 5 - 2 = 3.
        tail = length - k

        count = 0
        temp = None
        newHead = None

        # Step 4: Find the new tail and new head.
        while curr.next:

            # Increase count for every node we visit.
            count += 1

            if tail == count:

                # Store the new tail node.
                temp = curr

                # The next node of the new tail becomes
                # the new head of our rotated list.
                newHead = curr.next

            else:
                # Continue moving towards the original tail.
                curr = curr.next

        # Step 5: Connect the original tail to the old head.
        # This moves the first part of the list to the end.
        curr.next = head

        # Step 6: Break the connection after the new tail.
        # This makes the linked list linear again.
        temp.next = None

        # Return the new head of the rotated list.
        return newHead

#####################################################

# Definition for singly-linked list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def rotateRight(self, head, k):

        # If the list is empty or contains only one node,
        # rotation will not change anything.
        if head is None or head.next is None:
            return head

        curr = head
        length = 1

        # Step 1: Find the length of the linked list
        # and move curr to the original last node.
        while curr.next:
            length += 1
            curr = curr.next

        # Step 2: Reduce k using modulo.
        # Example: length = 5, k = 7
        # 7 % 5 = 2, so we only need 2 rotations.
        k = k % length

        # If k is 0, no rotation is required.
        if k == 0:
            return head

        # Step 3: Connect the original tail to the head.
        # Now the linked list becomes circular.
        #
        # Before: 1 -> 2 -> 3 -> 4 -> 5 -> None
        # After:  1 -> 2 -> 3 -> 4 -> 5
        #          ^                   |
        #          |___________________|
        curr.next = head

        # Step 4: Move curr to find the new tail.
        # Number of steps required = length - k.
        #
        # Example: length = 5, k = 2
        # We move 3 steps from the original tail (node 5).
        for i in range(length - k):
            curr = curr.next

        # Step 5: The node after curr becomes the new head.
        newHead = curr.next

        # Step 6: Break the circular connection.
        # This makes the linked list linear again.
        curr.next = None

        # Return the new head.
        return newHead


# ---------------- INPUT CODE ----------------

# Take the number of nodes.
n = int(input("Enter number of nodes: "))

# Take node values.
values = list(map(int, input("Enter node values: ").split()))

# Create the linked list.
if n > 0:
    head = ListNode(values[0])
    curr = head

    for i in range(1, n):
        curr.next = ListNode(values[i])
        curr = curr.next
else:
    head = None

# Take the number of rotations.
k = int(input("Enter k: "))

# Call the function.
result = Solution().rotateRight(head, k)

# Print the rotated linked list.
curr = result

while curr:
    print(curr.val, end=" -> ")
    curr = curr.next

print("None")

'''
We are given a singly linked list and an integer k.
We have to rotate the linked list to the right by k positions.
This means the last node moves to the beginning, and all other nodes shift one position to the right.

Example:

Input:
Linked List: 1 → 2 → 3 → 4 → 5
k = 2
Output:
4 → 5 → 1 → 2 → 3

Explanation:
- 1st rotation: 5 → 1 → 2 → 3 → 4
- 2nd rotation: 4 → 5 → 1 → 2 → 3
So, after 2 right rotations, the final list becomes 4 → 5 → 1 → 2 → 3.

## Logic / Approach
There are two approaches you learned.

Approach 1 - Using count and temp

1. First, calculate the total number of nodes (length).

2. Use k = k % length to avoid unnecessary rotations.

3. Calculate the position of the ''new tail using length - k.''

4. Traverse the linked list and find the new tail using count. ''by checking condition of count == tail''

5. Store the new tail in temp and the next node in newHead.

6. Connect the original last node to the original head.
7. Set temp.next = None to break the list.

8. Return newHead.

## Approach 2 - Circular Linked List (simpler)

1. Calculate the length of the linked list and reach the original last node.
2. Apply k = k % length.
3. Connect the original last node to the original head, making the list circular.
4. Move length - k steps from the original tail to reach the new tail. usinf for loop
    - length - k is basicallt new tail
5. The next node of the new tail becomes the new head.
6. Set curr.next = None to break the circular connection.
7. Return the new head.
'''

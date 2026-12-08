# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution(object):
    def detectCycle(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """

        # Initialize slow and fast pointers
        slow = head
        fast = head

        # Step 1: Detect whether a cycle exists
        while fast and fast.next:

            # Slow moves one step
            slow = slow.next

            # Fast moves two steps
            fast = fast.next.next

            # If both pointers meet, a cycle exists
            if slow == fast:

                # Step 2: Reset slow to the head
                slow = head

                # Step 3: Move both pointers one step at a time
                while slow != fast:
                    slow = slow.next
                    fast = fast.next

                # Step 4: Return the cycle starting node
                return slow

        # No cycle exists
        return None

# Take input
n = int(input("Enter number of nodes: "))

if n > 0:
    values = list(map(int, input("Enter node values: ").split()))

    # Create linked list
    head = ListNode(values[0])
    current = head

    for i in range(1, n):
        current.next = ListNode(values[i])
        current = current.next

    # Take cycle position (-1 means no cycle)
    pos = int(input("Enter cycle position (-1 for no cycle): "))

    if pos != -1:
        cycle_node = head
        for i in range(pos):
            cycle_node = cycle_node.next

        current.next = cycle_node

else:
    head = None

# Detect cycle
obj = Solution()
result = obj.detectCycle(head)

if result:
    print("Cycle starts at node with value:", result.val)
else:
    print("No cycle")
    
'''
Given the head of a linked list, find the node where the cycle begins.

There are two possible cases:

Case 1: Cycle exists
1 → 2 → 3 → 4 → 5
        ↑       |
        ← ← ← ←
Node 5 connects back to node 3.
Return the actual node 3.

Case 2: No cycle exists
1 → 2 → 3 → NULL
Return None.

Important: They want the node itself, not its index, value, or True/False.

## Logic / Approach - Floyd's Cycle Detection Algorithm
We use two pointers:
- slow: Moves one step at a time.
- fast: Moves two steps at a time.

Step 1: Detect the cycle
Move both pointers until:
- They meet → Cycle exists.
- Fast reaches None → No cycle exists.

Step 2: Reset slow
When both pointers meet, move slow back to head.
Keep fast at its meeting position.

Step 3: Find the cycle starting node
Move both pointers one step at a time.
When they meet again, that node is the starting point of the cycle.

Step 4: Return the node
Return slow.
'''

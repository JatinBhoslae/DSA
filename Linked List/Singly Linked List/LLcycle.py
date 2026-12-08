class Solution(object):
    def hasCycle(self, head):
        
        # Initialize slow and fast pointers
        slow = head
        fast = head

        # Continue while fast can move two steps
        while fast and fast.next:

            # Slow moves one step
            slow = slow.next

            # Fast moves two steps
            fast = fast.next.next

            # If both pointers meet, cycle exists
            if slow == fast:
                return True

        # Fast reached the end, so no cycle exists
        return False

'''
Given the head of a linked list, determine whether the linked list contains a cycle.

A cycle exists when a node's next pointer connects back to a previous node instead of pointing to None.
- If a cycle exists, return True.
- If no cycle exists, return False.

## Logic / Approach (Floyd's Cycle Detection Algorithm)

We use two pointers:
1. Slow pointer: Moves one node at a time.
2. Fast pointer: Moves two nodes at a time.

Steps:
1. Initialize both slow and fast at head.
2. Run a loop while fast and fast.next exist.
3. Move slow one step using slow = slow.next.
4. Move fast two steps using fast = fast.next.next.
5. Check if both pointers are pointing to the same node.
    - If yes, return True because a cycle exists.
6. If fast reaches None, return False because no cycle exists.

Example 1:
Input: head = [3,2,0,-4], pos = 1
Output: true
Explanation: There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed).

Example 2:
Input: head = [1,2], pos = 0
Output: true
Explanation: There is a cycle in the linked list, where the tail connects to the 0th node.

Example 3:
Input: head = [1], pos = -1
Output: false
Explanation: There is no cycle in the linked list.

'''

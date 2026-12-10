class Solution(object):
    def mergeTwoLists(self, list1, list2):

        # Create a dummy node to simplify merging.
        head = ListNode(0)
        curr = head

        # Compare values while both lists have nodes.
        while list1 and list2:

            if list1.val < list2.val:
                # Connect the smaller existing node.
                curr.next = list1
                # Move list1 forward.
                list1 = list1.next

            else:
                # Connect the smaller existing node.
                curr.next = list2
                # Move list2 forward.
                list2 = list2.next

            # Move the result pointer forward.
            curr = curr.next

        # Attach whichever list still has remaining nodes.
        if list1:
            curr.next = list1
        else:
            curr.next = list2

        # Return the merged list, skipping the dummy node.
        return head.next

'''
We are given two linked lists that are already sorted in ascending order.
We need to merge them into one sorted linked list and return its head.

Example:
Input
List 1: 1 → 3 → 5
List 2: 2 → 4 → 6

Output
1 → 2 → 3 → 4 → 5 → 6

## Logic / Approach

1. Create a dummy node (head) to make it easier to build the result.
2. Keep curr pointing to the last node of the merged list.
    - intialize curr = head
    
3. Use while loop till both LL have element 
4. Compare the values of list1 and list2.
5. Connect the smaller node to curr.next.
6. Move the pointer of the selected list forward.
7. Move curr forward.

7. Repeat until one list becomes empty.

8. Attach the remaining part of the non-empty list directly.
9. Return head.next, because head is only a dummy node.
'''

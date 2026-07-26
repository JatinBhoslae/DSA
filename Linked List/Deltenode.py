# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def deleteNode(self, node):
        """
        :type node: ListNode
        :rtype: void Do not return anything, modify node in-place instead.
        """                             # Ex. 4 → 5 → 1 → 9
                                                # ↑
                                                # node
        node.val = node.next.val        # Copy the value of the next node into the current node
                                        # 4 → 1 → 1 → 9
                                            # ↑
                                            # node
                                        # We overwrote 5 with 1.
        node.next = node.next.next      # Skip the duplicate next node
                                        # The current node's next now points directly to the node containing 9:
                                        # 4 → 1 → 9

# Delete a given node from a singly linked list when only that node is provided, not the head of the list. 
# The node is guaranteed not to be the last node.

# Approach
# 1.Copy the value of the next node into the current node using --> node.val = node.next.val.
# 2.Skip the next node by connecting the current node to the node after it using node.next = node.next.next.
# 3.This makes the current node effectively contain the next node's data, while the original next node is removed from the chain.
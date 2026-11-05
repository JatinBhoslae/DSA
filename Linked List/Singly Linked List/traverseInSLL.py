# Definition of singly linked list:
# class ListNode:
#     def __init__(self, x=0, next=None):
#         self.data = x
#         self.next = next

class Solution:
    def LLTraversal(self, head):
        output = []
        curr = head
        while curr :
            output.append(curr.data)
            curr = curr.next
        return output
    
'''
Given the head of a singly Linked List. Traverse the entire Linked List and return its elements in an array in the order of their appearance.

Example 1:
Input: linkedList = [5, 4, 3, 1, 0]
Output: [5, 4, 3, 1, 0]
Explanation:
The nodes in the Linked List are 5 -> 4 -> 3 -> 1 -> 0, with the head pointing to node with value 5.

Example 2:
Input: linkedList = [1]
Output: [1]
Explanation:
Only one node (head) present in the list.
'''

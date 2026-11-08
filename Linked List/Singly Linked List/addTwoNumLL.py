# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        curr1 = l1          # For traversing LL 1
        curr2 = l2          # For traversing LL 1
        arr1 = []           # To storre elements of LL 1 
        arr2 = []           # To storre elements of LL 2 

        while curr1 :
            arr1.insert(0,curr1.val)    # Insert element at 0th index i.e LL elements save in reverse order
            curr1 = curr1.next
        while curr2 :
            arr2.insert(0,curr2.val)    # Insert element at 0th index i.e LL elements save in reverse order
            curr2 = curr2.next

        num1 = int("".join(map(str,arr1)))      # Join arr1 elements using map
        num2 = int("".join(map(str,arr2)))      # Join arr1 elements using map

        result = str(num1 + num2)               # Add that two number and again convert into str cz we want to cal length

        head = ListNode(int(result[len(result) - 1]))   # Result also must display in same order like input is given. So first assgin head as last element of result.
        curr = head
        for i in range(len(result)-2, -1, -1):          # Start loop with second last elment and continue till 1st element
            curr.next = ListNode(int(result[i]))        # Create node and assign it to curr.next
            curr = curr.next
        return head

'''
You are given two non-empty linked lists representing two non-negative integers. 
The digits are stored in reverse order, and each of their nodes contains a single digit. 
Add the two numbers and return the sum as a linked list.
You may assume the two numbers do not contain any leading zero, except the number 0 itself.

Example 1:
Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]
Explanation: 342 + 465 = 807.

Example 2:
Input: l1 = [0], l2 = [0]
Output: [0]

Example 3:
Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
Output: [8,9,9,9,0,0,0,1]
'''

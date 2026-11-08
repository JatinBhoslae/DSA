# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# =====================================================================
# Approach 1: Convert to Integer, Add, and Rebuild Linked List (Brute Force)
# =====================================================================
class Solution1(object):
    def addTwoNumbers(self, l1, l2):
        curr1 = l1          # For traversing LL 1
        curr2 = l2          # For traversing LL 2
        arr1 = []           # To store elements of LL 1 
        arr2 = []           # To store elements of LL 2 

        while curr1:
            arr1.insert(0, curr1.val)    # Insert element at 0th index i.e LL elements save in reverse order
            curr1 = curr1.next
        while curr2:
            arr2.insert(0, curr2.val)    # Insert element at 0th index i.e LL elements save in reverse order
            curr2 = curr2.next

        num1 = int("".join(map(str, arr1)))      # Join arr1 elements using map
        num2 = int("".join(map(str, arr2)))      # Join arr2 elements using map

        result = str(num1 + num2)                # Add that two number and again convert into str cz we want to cal length

        head = ListNode(int(result[len(result) - 1]))   # Result also must display in same order like input is given. So first assign head as last element of result.
        curr = head
        for i in range(len(result) - 2, -1, -1):        # Start loop with second last element and continue till 1st element
            curr.next = ListNode(int(result[i]))        # Create node and assign it to curr.next
            curr = curr.next
        return head

# Approach 1
# 1. Traverse both linked lists: Prepend each node's value to an array using insert(0, val) so that digits form the actual integer.
# 2. Convert to numbers: Join the array into a string and convert to int for both numbers.
# 3. Add and convert: Compute num1 + num2 and convert the sum back to string to access individual digits.
# 4. Rebuild the linked list: Create nodes starting from the end of the string (least significant digit) towards the beginning.
# 5. Limitations:
#    - Time Complexity: O(N^2 + M^2) because arr.insert(0, val) shifts all existing elements on every insert.
#    - Space Complexity: O(N + M) auxiliary space for arrays, strings, and big integers.
#    - Integer Overflow: While Python supports arbitrary-size integers, other languages (C++, Java) will overflow.


# =====================================================================
# Approach 2: Elementary Math with Carry & Dummy Node (Optimal)
# =====================================================================
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)            # Dummy head to easily return the result list
        curr = dummy                   # Pointer to construct the new linked list
        carry = 0                      # Initialize carry to 0

        while l1 or l2 or carry:       # Continue while there are digits to add or a leftover carry
            if l1:
                val1 = l1.val          # Extract digit from l1 
            else:
                val1 = 0               #(0 if l1 has reached the end)
            if l2:
                val2 = l2.val          # Extract digit from l2 
            else:
                val2 = 0               #(0 if l2 has reached the end)
                
            total = val1 + val2 + carry      # Add digits from both lists along with the carry
            carry = total // 10              # New carry for the next column (e.g. 15 // 10 = 1)
            curr.next = ListNode(total % 10) # Single digit to store in current node (e.g. 15 % 10 = 5)

            curr = curr.next           # Advance curr pointer
            if l1:
                l1 = l1.next           # Move to next node in l1
            if l2:
                l2 = l2.next           # Move to next node in l2

        return dummy.next              # Head of the newly formed linked list

# Approach 2
# 1. Dummy node initialization: dummy = ListNode(0) and curr = dummy. This simplifies list creation and eliminates special edge cases for creating the head.
# 2. Iterate while digits or carry exist: `while l1 or l2 or carry` ensures all digits from both lists are processed, including any final leftover carry.
# 3. Handle uneven lengths: If one list is shorter, replace missing values with 0 (val = node.val if node else 0).
# 4. Compute sum and carry:
#    - total = val1 + val2 + carry
#    - carry = total // 10 (passes carry to next iteration)
#    - curr.next = ListNode(total % 10) (creates node with the unit digit)
# 5. Move pointers: Advance curr, l1, and l2.
# 6. Return head: return dummy.next.
# 7. Complexity:
#    - Time Complexity: O(max(N, M)) where N and M are the lengths of l1 and l2 (single pass).
#    - Space Complexity: O(1) auxiliary space (excluding the output linked list).


'''
Add Two Numbers (LeetCode #2)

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

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val      # Store the value of the node
        self.next = next    # Store the reference to the next node

class Solution(object):
    def deleteNode(self, head, value):

        if head.val == value:           # If the head itself contains the value
            return head.next            # remove it by making the next node the new head

        current = head                  # Start traversing from the head
        while current.next:             #  Search for the node before the node to delete
            if current.next.val == value:   # Check whether the next node contains the value
                current.next = current.next.next        # Skip the node containing the value
                                                        # current.next now points to the node after it
                return head

            current = current.next      # Move current to the next node
        return head

values = [20, 30, 40]                        
head = ListNode(10)                            
current = head                                  

for value in values:                            
    current.next = ListNode(value)              
    current = current.next  

s = Solution()
head = s.deleteNode(head, 40)

current = head

while current:
    print(current.val, end=" → ")
    current = current.next

print("None")

# They want us to delete a node containing a given value from a linked list. 
# We are given the head and the value to delete. If the value is in the head, 
# we update the head; otherwise, we find the previous node and skip the node that contains the target value.

# Approach
# 1.Check the head: if head.val == value → return head.next to remove the first node.
# 2.Start traversal: current = head.
# 3.While loop will run till curren.next is not null.
# 3.Check the next node: if current.next.val == value.
# 4.Skip the target node: current.next = current.next.next.
# 5.Move forward: current = current.next and continue searching.
# 6.If the value is not found, return the original head.


# -----------------------------------
#* Deletion of tail of Linked List
# -----------------------------------


# Definition of singly linked list:
# class ListNode:
#     def __init__(self, x=0, next=None):
#         self.data = x
#         self.next = next

class Solution:
    def deleteTail(self, head):
        
        if head == None or head.next == None:       # Check the input LL in contain only 1 or 0 node
            return None

        curr = head

        while curr.next.next :          # Stop before the tail so we can easily disconnect last node
            curr = curr.next        
        curr.next = None                # Just by writing "curr.next = None"
        return head

# -----------------------------------
#* Deletion of the Kth element of Linked List
# -----------------------------------

# Definition of singly linked list:
# class ListNode:
#     def __init__(self, x=0, next=None):
#         self.data = x
#         self.next = next

class Solution:
    def deleteKthNode(self, head, k):
        
        if head == None or k <=0:       # If LL is empty i.e head is none or k is equal to 0 or less than , simply return head 
            return head

        if k == 1 :                     # If k = 1, means wants to remove first element just move head as "head = head.next"
            return head.next

        count = 1                       # Start count with 1 cz we already checked k is not equal to 1
        curr = head

        while curr.next :               # When k is greater than 1 and we are stopping before the kth element
            count += 1                  # Inc count when next node present in the LL
            if count == k :             # Check count is equal to k
                curr.next = curr.next.next  # If yes, then simply just move curr.next to curr.next.next
                break                   # Break the loop if we already delete kth element no need to unecessary traverse whole LL
            curr = curr.next           
        return head

# Definition of Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def isPalindrome(self, head):

        # If list is empty or has only one node
        if head is None or head.next is None:
            return True

        # Step 1: Find the middle using slow and fast pointers
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: Reverse the second half
        prev = None

        while slow:
            nextNode = slow.next       # Save next node
            slow.next = prev           # Reverse the link
            prev = slow                # Move prev forward
            slow = nextNode            # Move slow forward

        # After reversing, prev is the head of the reversed half
        head1 = prev

        # Step 3: Compare both halves
        while head and head1:
            if head.val != head1.val:
                return False

            head = head.next
            head1 = head1.next

        return True


# Take input
n = int(input("Enter number of nodes: "))

values = list(map(int, input("Enter node values: ").split()))

# Create linked list
head = ListNode(values[0])
current = head

for i in range(1, n):
    current.next = ListNode(values[i])
    current = current.next

# Check palindrome
obj = Solution()
result = obj.isPalindrome(head)

print(result)

'''
Given the head of a singly linked list, determine whether the linked list is a palindrome.
A palindrome is a sequence that reads the same forward and backward.

Examples:
- 1 → 2 → 2 → 1 → True
- 1 → 2 → 3 → 2 → 1 → True
- 1 → 2 → 3 → False
- 1 → 2 → False
Return:
- True if it is a palindrome.
- False otherwise.

## Logic / Approach
We use the Slow and Fast Pointer + Reverse Linked List approach.

Step 1: Find the middle

# slow = head
# fast = head
# while fast and fast.next:
#     slow = slow.next    
#     fast = fast.next.next
    
- slow moves one step.
- fast moves two steps.
- When the loop ends, slow reaches the middle or the start of the second half.

Step 2: Reverse the second half

# prev = None
# while slow:
#     nextNode = slow.next    
#     slow.next = prev    
#     prev = slow    
#     slow = nextNode

We reverse the linked list starting from slow.
After reversing, prev points to the second head of the reversed second half.

# head1 = prev

Step 3: Compare both halves

- head starts from the beginning.
- head1 starts from the reversed second half.
- Compare their values one by one.
- If any values differ, return False.
- If all values match, return True.
'''

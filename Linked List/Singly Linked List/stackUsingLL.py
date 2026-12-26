
class ListNode:
    def __init__(self, val):
        self.next = None  # Stores the address/reference of the next node
        self.val = val  # Stores the actual value


class LinkedListStack:
    def __init__(self):
        self.head = None  # Head always points to the top element of the stack

    def push(self, x):
        NewNode = ListNode(x)  # Create a new node containing x
        NewNode.next = self.head  # Connect the new node to the current top node
        self.head = NewNode  # Make the new node the top of the stack

    def pop(self):
        if self.isEmpty():  # Check whether the stack is empty
            return -1  # Return -1 if there is no element to remove

        value = self.head.val  # Store the value of the current top node
        self.head = self.head.next  # Move head to the next node, removing the old top
        return value  # Return the removed element

    def top(self):
        if self.isEmpty():  # Check whether the stack is empty
            return -1  # Return -1 if no top element exists

        return self.head.val  # Return the top element without removing it

    def isEmpty(self):
        return self.head is None  # Return True if head is None, otherwise False

n = int(input())  # Read the number of operations
stack = LinkedListStack()  # Create a stack

for _ in range(n):
    operation = input().split()  # Read the operation

    if operation[0] == "push":
        stack.push(int(operation[1]))  # Insert an element

    elif operation[0] == "pop":
        print(stack.pop())  # Remove and print the top element

    elif operation[0] == "top":
        print(stack.top())  # Print the top element

    elif operation[0] == "isEmpty":
        print(stack.isEmpty())  # Print whether the stack is empty

'''
The question asks you to implement a Stack data structure using a Linked List.
A Stack follows the LIFO principle:

LIFO  -  Last In, First Out

It means the element inserted last will be removed first.
For example:
- Push 10
- Push 20
- Push 30
- Pop
The element 30 will be removed because it was inserted last.

Stack representation -
Linked List Stack - HEAD points to the top of the stack
HEAD -> 30 -> 20 -> 10 -> None

Top → Bottom: 30 → 20 → 10

## Logic / Approach

1. Create a ListNode class containing val and next to store each element and its next node reference.

2. Initialize head = None because the stack is initially empty.

3. Push: Create a new node with the given value, connect it to the current head i.e with last element and last element store in head, and update head to the new node.

4. Pop: Check if the stack is empty. If not, store the head value, move head to the next node, and return the stored value.

5. Top: Check if the stack is empty. Otherwise, return head.val without removing the node.

6. isEmpty: Return True if head is None; otherwise return False.

7. In the driver code, read the number of operations and execute each operation based on its name.
'''


class ListNode:
    def __init__(self, val):
        self.val = val  # Store the actual value
        self.next = None  # Store the reference to the next node


class LinkedListQueue:
    def __init__(self):
        self.head = None  # Head represents the front of the queue
        self.rear = None  # Rear represents the last element of the queue

    def push(self, x):
        NewNode = ListNode(x)  # Create a new node containing x

        if self.head is None:  # Check whether the queue is empty
            self.head = NewNode  # First node becomes the front
            self.rear = NewNode  # First node also becomes the rear
        else:
            self.rear.next = NewNode  # Connect the current rear to the new node
            self.rear = NewNode  # Update rear to the newly inserted node

    def pop(self):
        if self.head is None:  # Check whether the queue is empty
            return -1  # Return -1 if there is nothing to remove

        val = self.head.val  # Store the front element
        self.head = self.head.next  # Move head to the next node

        if self.head is None:  # Check whether the queue became empty
            self.rear = None  # Reset rear because no elements remain

        return val  # Return the removed element

    def peek(self):
        if self.head is None:  # Check whether the queue is empty
            return -1

        return self.head.val  # Return the front element without removing it

    def isEmpty(self):
        return self.head is None  # Return True if queue is empty


n = int(input())  # Read the number of operations

queue = LinkedListQueue()  # Create a queue object

for _ in range(n):  # Execute each operation
    operation = input().split()  # Read the operation

    if operation[0] == "push":
        queue.push(int(operation[1]))  # Insert an element

    elif operation[0] == "pop":
        print(queue.pop())  # Remove and print the front element

    elif operation[0] == "peek":
        print(queue.peek())  # Print the front element without removing it

    elif operation[0] == "isEmpty":
        print(queue.isEmpty())  # Check whether the queue is empty


'''
The question asks you to implement a Queue using a Linked List.
A Queue follows the FIFO principle:

FIFO - First In, First Out
It means the element inserted first will be removed first.

For example:
- Push 10
- Push 20
- Push 30
- Pop

The element 10 will be removed because it was inserted first.

Queue using Linked List
HEAD -> 10 -> 20 -> 30 <- REAR
Front → 10 → 20 → 30 → Rear
Insertion happens at rear; deletion happens at head.

## Logic / Approach

1. Create a ListNode class containing val and next to store each element and its next node reference.

2. Initialize two pointers: head = None and rear = None.

3. Push: Create a new node with the given value.
4. If the queue is empty, make both head and rear point to the new node.
5. Otherwise, connect rear.next to the new node and update rear to the new node.

6. Pop: If the queue is empty, return -1. Otherwise, store the front value and move head to the next node.
7. If head becomes None after popping, reset rear to None because the queue is now empty.

8. Peek: Return head.val without removing the element.

9. isEmpty: Return True if head is None, otherwise return False.

'''


class MyStack(object):

    def __init__(self):
        from collections import deque

        # Create an empty queue using deque.
        # We rearrange elements so the newest element
        # always stays at the front.
        self.queue = deque()

    def push(self, x):
        """
        Push element x onto the stack.
        :type x: int
        :rtype: None
        """

        # Store the number of existing elements before inserting the new element.
        size = len(self.queue)

        # Insert the new element at the rear of the queue.
        self.queue.append(x)

        # Move all previous elements from front to rear.
        # Brings the newly inserted element to the front.  --> just simple do 1 right roatation , shifted element on zeroth position
        # Therefore, the queue follows LIFO behavior.
        for i in range(size):
            self.queue.append(self.queue.popleft())

    def pop(self):
        """
        Remove and return the top element.
        :rtype: int
        """

        # The newest element is already at the front.
        # Remove it to perform the stack's pop operation.
        return self.queue.popleft()

    def top(self):
        """
        Return the top element without removing it.
        :rtype: int
        """

        # Access the front element without removing it.
        return self.queue[0]

    def empty(self):
        """
        Return True if the stack is empty.
        :rtype: bool
        """

        # An empty queue evaluates to False.
        # 'not' converts this into True.
        return not self.queue


stack = MyStack()

n = int(input())

for i in range(n):
    operation = input().split()

    if operation[0] == "push":
        stack.push(int(operation[1]))

    elif operation[0] == "pop":
        print(stack.pop())

    elif operation[0] == "top":
        print(stack.top())

    elif operation[0] == "empty":
        print(stack.empty())

'''
Implement a Stack using a Queue.
- Stack follows LIFO (Last In, First Out).
- Queue follows FIFO (First In, First Out).
Your implementation must make the queue behave like a stack.

For example, after:
push(10)push(20)push(30)

The queue should look like:
Front → [30, 20, 10] ← Rear

Therefore, pop() removes 30, not 10.

## Logic / Approach

1. Initialize: Create an empty deque to store elements.
    - by doing import deque from collections
    
2. Push operation: Before inserting a new element, calculate the current queue size. This tells us how many old elements need to be moved.
3. Insert the new element at the rear using append(x).
4. Run a loop exactly size times. In every iteration:
    - Remove the front element using popleft().
    - Insert that removed element at the rear using append().
5. After moving all previous elements, the newly inserted element comes to the front. This makes the queue behave like a stack.

6. Pop operation: Remove and return the front element. Since the newest element is at the front, this follows LIFO.

7. Top operation: Return the front element using queue[0] without removing it.

8. Empty operation: Return True if the queue contains no elements; otherwise return False.
'''

#-------------------------Using Two Queues-------------------------------#

def push(self, x):

    # Insert the newest element first into the temporary queue.
    self.queue2.append(x)

    # Move all existing elements behind the new element.
    while self.queue1:
        self.queue2.append(self.queue1.popleft())

    # Swap the queues so queue1 becomes the main queue
    # containing elements in stack order.
    self.queue1, self.queue2 = self.queue2, self.queue1


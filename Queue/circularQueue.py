
class MyCircularQueue(object):

    def __init__(self, k):
        # Create a fixed-size array of length k.
        # Initially, all positions contain 0.
        self.queue = [0] * k

        # front points to the first valid element of the queue.
        # Initially, the queue is empty, so front starts at index 0.
        self.front = 0

        # rear points to the position of the last inserted element.
        # Since no element is inserted yet, initialize it to -1.
        self.rear = -1

        # Tracks how many elements are currently present.
        self.size = 0

        # Stores the maximum number of elements the queue can hold.
        self.capacity = k

    def enQueue(self, value):
        """
        :type value: int
        :rtype: bool
        """

        # If size equals capacity, there is no free position.
        # Do not modify rear or the array when the queue is full.
        if self.size == self.capacity:
            return False

        # Move rear to the next position.
        # Modulo brings rear back to index 0 after the last index.
        self.rear = (self.rear + 1) % self.capacity

        # Store the new value at the updated rear position.
        self.queue[self.rear] = value

        # One new element has been added to the queue.
        self.size += 1

        return True

    def deQueue(self):
        """
        :rtype: bool
        """

        # If size is 0, there is no element available to remove.
        if self.size == 0:
            return False

        # Move front to the next position.
        # This logically removes the previous front element.
        self.front = (self.front + 1) % self.capacity

        # One element has been removed from the queue.
        self.size -= 1

        return True

    def Front(self):
        """
        :rtype: int
        """

        # If the queue is empty, there is no front element.
        if self.size == 0:
            return -1

        # Return the element at the front index without removing it.
        return self.queue[self.front]

    def Rear(self):
        """
        :rtype: int
        """

        # If the queue is empty, there is no rear element.
        if self.size == 0:
            return -1

        # Return the element at the rear index without removing it.
        return self.queue[self.rear]

    def isEmpty(self):
        """
        :rtype: bool
        """

        # Queue is empty when it contains zero elements.
        return self.size == 0

    def isFull(self):
        """
        :rtype: bool
        """

        # Queue is full when current size reaches its capacity.
        return self.size == self.capacity


# Take queue capacity as input
k = int(input())

# Create circular queue
q = MyCircularQueue(k)

# Take number of operations
n = int(input())

# Process operations
for _ in range(n):
    operation = input().split()

    if operation[0] == "enQueue":
        print(q.enQueue(int(operation[1])))

    elif operation[0] == "deQueue":
        print(q.deQueue())

    elif operation[0] == "Front":
        print(q.Front())

    elif operation[0] == "Rear":
        print(q.Rear())

    elif operation[0] == "isEmpty":
        print(q.isEmpty())

    elif operation[0] == "isFull":
        print(q.isFull())


# operation = input().split()
# The split() function converts the input line into a list of strings.

# For example, suppose the input is:
# enQueue 10
# Then:
# operation = ["enQueue", "10"]

# So:
# - operation[0] → "enQueue" (operation name)
# - operation[1] → "10" (value)
# That's why we use:
# if operation[0] == "enQueue":
#     print(q.enQueue(int(operation[1])))

# elif operation[0] == "deQueue":
#     print(q.deQueue())

'''
They want you to implement a queue with a fixed capacity k that follows the FIFO (First In, First Out) principle.
And Queue must be circular
FIFO means the element inserted first must be removed first.

For example, if we insert:
10 → 20 → 30
The queue looks like:

10          20          30
Index 0     Index 1     Index 2
  |                       |
Front                   Rear

deQueue() removes 10, not 30.
The circular part means that when rear or front reaches the last index, it can wrap around to index 0.

4. Complete logic / approach

1. Initialization (__init__)
- Create an array of size k.
- Initialize front = 0 because the first element will be accessed from index 0.
- Initialize rear = -1 because no element has been inserted.
- Initialize size = 0 because the queue is initially empty.
- Store the maximum capacity in capacity.

2. Enqueue (enQueue)
- First check whether the queue is full.
- If size == capacity, return False because no more elements can be inserted.
- Otherwise, move rear to the next circular position.
- Insert the new value at the updated rear index.
- Increase size because one element has been added.
- Return True.

3. Dequeue (deQueue)
- First check whether the queue is empty.
- If size == 0, return False because there is nothing to remove.
- Otherwise, move front to the next circular position.
- Decrease size because one element has been removed.
- Return True.

4. Front (Front)
- Check whether the queue is empty.
- If empty, return -1.
- Otherwise, return the value stored at the front index.
- Do not remove the element.

5. Rear (Rear)
- Check whether the queue is empty.
- If empty, return -1.
- Otherwise, return the value stored at the rear index.
- Do not remove the element.

6. isEmpty (isEmpty)
- Check whether the current size is zero.
- If yes, return True; otherwise, return False.

7. isFull (isFull)
- Compare the current size with the maximum capacity.
- If both are equal, return True; otherwise, return False.

## Important code lines to remember
These are the most important lines in the circular queue implementation.

Circular movement of rear:
#! self.rear = (self.rear + 1) % self.capacity

Moves rear forward and wraps it back to index 0 when necessary.

Circular movement of front:
#! self.front = (self.front + 1) % self.capacity
Moves front forward when an element is dequeued.

Full condition:
#! self.size == self.capacity

Empty condition:
#! self.size == 0
'''

#-----------------------------Without Using Size------------------------------------------#

class MyCircularQueue:

    def __init__(self, k):
        # Allocate k + 1 positions.
        # One position will always remain unused to distinguish
        # between a full queue and an empty queue.
        self.queue = [0] * (k + 1)

        # Front points to the first valid element.
        self.front = 0

        # Rear points to the next empty position for insertion.
        self.rear = 0

        # Actual array capacity is k + 1.
        self.capacity = k + 1

    def enQueue(self, value):

        # If the next rear position reaches front,
        # the queue is full.
        if (self.rear + 1) % self.capacity == self.front:
            return False

        # Insert the value at the current rear position.
        self.queue[self.rear] = value

        # Move rear to the next circular position.
        self.rear = (self.rear + 1) % self.capacity

        return True

    def deQueue(self):

        # If front and rear are equal, the queue is empty.
        if self.front == self.rear:
            return False

        # Move front forward to logically remove
        # the first element from the queue.
        self.front = (self.front + 1) % self.capacity

        return True

    def Front(self):

        # No front element exists if the queue is empty.
        if self.front == self.rear:
            return -1

        # Return the first valid element without removing it.
        return self.queue[self.front]

    def Rear(self):

        # No rear element exists if the queue is empty.
        if self.front == self.rear:
            return -1

        # Rear points to the next empty position.
        # So the last element is one position behind rear.
        return self.queue[(self.rear - 1 + self.capacity) % self.capacity]

    def isEmpty(self):

        # Equal pointers mean that no elements are present.
        return self.front == self.rear

    def isFull(self):

        # If the next rear position reaches front, queue is full.
        return (self.rear + 1) % self.capacity == self.front


# ---------------- MAIN PROGRAM ----------------

# Take the maximum number of elements as input.
k = int(input())

# Create the circular queue.
q = MyCircularQueue(k)

# Take the total number of operations.
n = int(input())

# Execute each operation.
for _ in range(n):

    # Split the input into operation name and optional value.
    operation = input().split()

    if operation[0] == "enQueue":
        print(q.enQueue(int(operation[1])))

    elif operation[0] == "deQueue":
        print(q.deQueue())

    elif operation[0] == "Front":
        print(q.Front())

    elif operation[0] == "Rear":
        print(q.Rear())

    elif operation[0] == "isEmpty":
        print(q.isEmpty())

    elif operation[0] == "isFull":
        print(q.isFull())

# We use k + 1 positions instead of k to distinguish between a full queue and an empty queue without using a size variable.

# Example: k = 3
# We allocate 4 positions:
# self.queue = [0] * (k + 1)

# We can store only 3 elements. The fourth position is always kept unused.
# 10            20          30          40
# Index 0       Index 1     Index 2     Index 3

# One position reserved

# Two important conditions
# 1. Queue is empty:
# front == rear

# 2. Queue is full:
# (rear + 1) % capacity == front

# Why is this necessary?
# If we use only k positions, front == rear can indicate both full and empty.
# By keeping one position unused, we can distinguish these two conditions without maintaining size.
# Remember: For capacity k, allocate k + 1, but store a maximum of k elements.
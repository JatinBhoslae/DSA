
class MyCircularDeque(object):

    def __init__(self, k):
        """
        Initialize the circular deque with capacity k.
        """
        # Fixed-size array to store deque elements.
        self.queue = [0] * k

        # -1 means the deque is initially empty.
        self.front = -1
        self.rear = -1

        # Tracks the actual number of elements.
        self.size = 0

        # Maximum number of elements the deque can hold.
        self.capacity = k

    def insertFront(self, value):
        """
        Insert an element at the front.
        Return False if the deque is full.
        """

        # No empty position is available.
        if self.size == self.capacity:
            return False

        # Special case: inserting the first element.
        # It is both the first and the last element.
        if self.size == 0:
            self.front = 0
            self.rear = 0
        else:
            # Move front one position backwards.
            # Modulo makes the movement circular.
            self.front = (self.front - 1) % self.capacity

        # Store the new element at the updated front index.
        self.queue[self.front] = value

        # One new element has been inserted.
        self.size += 1

        return True

    def insertLast(self, value):
        """
        Insert an element at the rear.
        Return False if the deque is full.
        """

        # Cannot insert when all positions are occupied.
        if self.size == self.capacity:
            return False

        # Special case: first element.
        # Both front and rear point to the same position.
        if self.size == 0:
            self.front = 0
            self.rear = 0
        else:
            # Move rear one position forwards.
            self.rear = (self.rear + 1) % self.capacity

        # Store the new element at the updated rear index.
        self.queue[self.rear] = value

        # Increase the number of elements.
        self.size += 1

        return True

    def deleteFront(self):
        """
        Delete the element from the front.
        Return False if the deque is empty.
        """

        # Nothing can be deleted from an empty deque.
        if self.size == 0:
            return False

        # Special case: deleting the only remaining element.
        # The deque becomes empty, so reset both pointers.
        if self.size == 1:
            self.front = -1
            self.rear = -1
        else:
            # Move front forward because the next element becomes the new first element.
            self.front = (self.front + 1) % self.capacity

        # One element has been deleted.
        self.size -= 1

        return True

    def deleteLast(self):
        """
        Delete the element from the rear.
        Return False if the deque is empty.
        """

        # Cannot delete from an empty deque.
        if self.size == 0:
            return False

        # Special case: deleting the only remaining element.
        if self.size == 1:
            self.front = -1
            self.rear = -1
        else:
            # Move rear backwards because the previous element becomes the new last element.
            self.rear = (self.rear - 1) % self.capacity

        # Decrease the number of elements.
        self.size -= 1

        return True

    def getFront(self):
        """
        Return the front element.
        Return -1 if the deque is empty.
        """

        if self.size == 0:
            return -1

        return self.queue[self.front]

    def getRear(self):
        """
        Return the rear element.
        Return -1 if the deque is empty.
        """

        if self.size == 0:
            return -1

        return self.queue[self.rear]

    def isEmpty(self):
        """
        Check whether the deque is empty.
        """

        return self.size == 0

    def isFull(self):
        """
        Check whether the deque is full.
        """

        return self.size == self.capacity

# Read capacity.
k = int(input())

# Create deque.
q = MyCircularDeque(k)

# Read number of operations.
n = int(input())

# Execute operations one by one.
for _ in range(n):

    operation = input().split()

    if operation[0] == "insertFront":
        print(q.insertFront(int(operation[1])))

    elif operation[0] == "insertLast":
        print(q.insertLast(int(operation[1])))

    elif operation[0] == "deleteFront":
        print(q.deleteFront())

    elif operation[0] == "deleteLast":
        print(q.deleteLast())

    elif operation[0] == "getFront":
        print(q.getFront())

    elif operation[0] == "getRear":
        print(q.getRear())

    elif operation[0] == "isEmpty":
        print(q.isEmpty())

    elif operation[0] == "isFull":
        print(q.isFull())

'''
A Double Ended Queue (Deque) allows you to:
- Insert an element from the front.
- Insert an element from the rear.
- Delete an element from the front.
- Delete an element from the rear.
Unlike a normal queue, both ends support insertion and deletion.

## Logic / Approach – Design Circular Deque (LeetCode 641)

1. Create a fixed-size array of capacity k to store deque elements.
2. Initialize front and rear to -1 because the deque is initially empty.
3. Maintain a size variable to track the current number of elements and a capacity variable to store the maximum number of elements.

4. insertFront(value):
- First, check whether the deque is full. If full, return False.
- If the deque is empty, set both front and rear to 0 because the first element is both the front and rear element.
- Otherwise, move front one position backwards using (front - 1) % capacity.
- Insert the value at the updated front position.
- Increase size by 1 and return True.

5. insertLast(value):
- First, check whether the deque is full. If full, return False.
- If the deque is empty, set both front and rear to 0.
- Otherwise, move rear one position forward using (rear + 1) % capacity.
- Insert the value at the updated rear position.
- Increase size by 1 and return True.

6. deleteFront():
- Check whether the deque is empty. If empty, return False.
- If only one element exists, reset both front and rear to -1 because the deque will become empty.
- Otherwise, move front one position forward using (front + 1) % capacity.
- Decrease size by 1 and return True.

7. deleteLast():
- Check whether the deque is empty. If empty, return False.
- If only one element exists, reset both front and rear to -1.
- Otherwise, move rear one position backwards using (rear - 1) % capacity.
- Decrease size by 1 and return True.

8. getFront():
- If the deque is empty, return -1.
- Otherwise, return the element at the front index.
9. getRear():
- If the deque is empty, return -1.
- Otherwise, return the element at the rear index.

10. isEmpty(): Return True if size == 0, otherwise return False.
11. isFull(): Return True if size == capacity, otherwise return False.

'''

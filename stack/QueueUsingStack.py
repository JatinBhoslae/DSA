
class MyQueue(object):

    def __init__(self):
        # Stack that stores newly inserted elements.
        self.inputStack = []

        # Stack that provides elements in FIFO order.
        self.outputStack = []

    def push(self, x):
        """
        Insert element x at the back of the queue.
        :type x: int
        :rtype: None
        """

        # New elements always enter the input stack.
        self.inputStack.append(x)

    def pop(self):
        """
        Remove and return the front element.
        :rtype: int
        """

        # Transfer elements only when outputStack is empty.
        # This ensures older elements are removed first.
        if not self.outputStack:

            # Reverse the order by moving elements between stacks.
            while self.inputStack:
                self.outputStack.append(self.inputStack.pop())

        # Remove and return the oldest inserted element.
        return self.outputStack.pop()

    def peek(self):
        """
        Return the front element without removing it.
        :rtype: int
        """

        # Transfer elements only when outputStack is empty.
        if not self.outputStack:

            # Reverse insertion order to get FIFO behaviour.
            while self.inputStack:
                self.outputStack.append(self.inputStack.pop())

        # Return the top element without removing it.
        return self.outputStack[-1]

    def empty(self):
        """
        Check whether the queue is empty.
        :rtype: bool
        """

        # Queue is empty only when both stacks are empty.
        return not self.outputStack and not self.inputStack


# ---------------- INPUT / OUTPUT ----------------

# Main program
queue = MyQueue()

n = int(input())

for i in range(n):
    operation = input().split()

    if operation[0] == "push":
        queue.push(int(operation[1]))

    elif operation[0] == "pop":
        print(queue.pop())

    elif operation[0] == "peek":
        print(queue.peek())

    elif operation[0] == "empty":
        print(queue.empty())

'''
The question asks you to implement a Queue using only two stacks.

You need to implement four operations:
1. push(x) - Insert element x at the back of the queue.
2. pop() - Remove the element at the front of the queue.
3. peek() - Return the front element without removing it.
4. empty() - Return True if the queue has no elements; otherwise, return False.
Important constraints:
- You must use stack operations.
- You must achieve FIFO behaviour.
- You should make operations efficient.
- You cannot simply use a normal Python list as a queue.


## Logic / Approach (statement form)

1. Create two empty stacks: inputStack and outputStack.

2. Whenever push(x) is called, insert the new element into inputStack.

3. Whenever pop() or peek() is called, first check whether outputStack is empty.
4. If outputStack is empty, transfer all elements from inputStack into outputStack one by one.
5. During this transfer, the order of elements gets reversed, making the oldest inserted element available at the top of outputStack.
6. For pop(), remove and return the top element from outputStack.
7. For peek(), return the top element without removing it.

8. For empty(), check whether both stacks are empty.

Most important code lines to remember:
These three lines form the core of the entire solution:
# if not self.outputStack:    
#     while self.inputStack:        
#         self.outputStack.append(self.inputStack.pop())

This condition is what makes the solution efficient. Never transfer elements if outputStack already contains older elements.
'''
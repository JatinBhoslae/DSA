
class MinStack(object):

    def __init__(self):
        # Main stack stores all the elements.
        self.stack = []

        # minStack stores minimum values so we can
        # retrieve the current minimum in O(1) time.
        self.minStack = []

    def push(self, value):

        # Every new value must be added to the main stack.
        self.stack.append(value)

        # If minStack is empty, this is the first minimum.
        # Otherwise, add the value only if it is smaller than or equal to the current minimum.
        # <= is important because duplicate minimums must also be stored.
        if not self.minStack or value <= self.minStack[-1]:
            self.minStack.append(value)

    def pop(self):

        # Remove and store the poped element in top.
        top = self.stack.pop()

        # If the removed element is also the current minimum,
        # remove it from minStack to update the minimum.
        if top == self.minStack[-1]:
            self.minStack.pop()

    def top(self):

        # -1 gives the last element, which is the stack's top.
        return self.stack[-1]

    def getMin(self):

        # The top of minStack always stores the current minimum.
        return self.minStack[-1]

min_stack = MinStack()

n = int(input())

for i in range(n):
    operation = input().split()

    if operation[0] == "push":
        min_stack.push(int(operation[1]))

    elif operation[0] == "pop":
        min_stack.pop()

    elif operation[0] == "top":
        print(min_stack.top())

    elif operation[0] == "getMin":
        print(min_stack.getMin())

'''
You have to design a stack that supports four operations:
1. push(val): Insert an element into the stack.
2. pop(): Remove the top element from the stack.
3. top(): Return the top element without removing it.
4. getMin(): Return the minimum element currently present in the stack.
The important condition is:

All four operations must work in O(1) time.

For example, consider these operations:
Operation	Stack	        Minimum
push(5)	    [5]	            5
push(3)	    [5, 3]	        3
push(7)	    [5, 3, 7]	    3
push(2)	    [5, 3, 7, 2]	2
pop()	    [5, 3, 7]	    3

Notice that after removing 2, the minimum changes back to 3.
This is why we maintain a second stack.

## Logic / Approach

1: Create two stacks
- stack: Stores every element inserted by the user.
- minStack: Stores elements that become the current minimum.

2: Implement push()
Whenever a new value comes:
- First, insert it into the main stack.
- Check whether minStack is empty.
- If empty, insert the value into minStack.
- Otherwise, compare the new value with the current minimum.
#! if not self.minStack or value <= self.minStack[-1]

3: push(-3)
- Main stack gets -3.
- Compare -3 with -2.
- Since -3 is smaller, insert it into minStack too.

4: pop()
- Remove -3 from the main stack.
- Check whether -3 == minStack[-1].
- Yes, so remove -3 from minStack too.

5: top()
Return stack[-1].

6: getMin()
Return minStack[-1].

'''
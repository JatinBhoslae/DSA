from collections import deque

class RecentCounter(object):
    def __init__(self):
        # Create an empty queue to store request timestamps.
        self.queue = deque()

    def ping(self, t):
        # Add the current request timestamp at the rear.
        self.queue.append(t)

        # Valid timestamp range is [t - 3000, t].
        # Remove requests that are older than the valid range.
        while self.queue and self.queue[0] < t - 3000:
            self.queue.popleft()

        # Remaining timestamps represent valid recent requests.
        return len(self.queue)


# Read the number of ping operations.
n = int(input())

# Create the RecentCounter object.
obj = RecentCounter()

# Process each timestamp and print the number of recent requests.
for i in range(n):
    t = int(input())
    print(obj.ping(t))

'''
The question asks you to design a class called RecentCounter 
that counts how many requests have arrived in the last 3000 milliseconds, including the current request.
You have to implement:

ping(t):
- t represents the current request timestamp.
- Add the current timestamp.
- Remove timestamps that are outside the last 3000 milliseconds.
- Return the total number of remaining timestamps.
Example:

Suppose requests arrive at:
[1, 100, 3001, 3002]

When ping(3002) is called:  [3002-3000, 3002]
                            [2,3002]

So, timestamps 100, 3001, and 3002 are valid.
Timestamp 1 is invalid because it is smaller than 2.
Therefore, return 3. i.e length of the queue

## Logic / Approach

1. Create an empty queue using deque() to store the timestamps of incoming requests.

2. Whenever ping(t) is called, insert the current timestamp t at the rear of the queue using append().

3. Check whether the queue contains any elements and whether its front element is smaller than t - 3000.
4. If the front timestamp is smaller than t - 3000, it is outside the valid range, so remove it using popleft().
5. Continue removing timestamps until the front element is within the valid range or the queue becomes empty.

6. After removing all outdated timestamps, every remaining timestamp belongs to the valid range.
7. Return len(self.queue) because the question asks for the number of recent requests.
'''

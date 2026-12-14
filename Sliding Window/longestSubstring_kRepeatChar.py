
class Solution(object):
    def characterReplacement(self, s, k):
        left = 0           # Starting index of the sliding window
        max_count = 0      # Stores the maximum valid window length
        dict1 = {}         # Stores frequency of characters in current window

        # Traverse the string using i as the right pointer
        for i in range(len(s)):

            # Increase frequency if character already exists
            if s[i] in dict1:
                dict1[s[i]] += 1

            # Otherwise, add the character with frequency 1
            else:
                dict1[s[i]] = 1
            # dict1[s[i]] = dict1.get(s[i], 0) + 1
                        
            # Calculate minimum replacements required
            # Window length - highest character frequency
            # If replacements exceed k, shrink the window
            while (i - left + 1) - max(dict1.values()) > k:

                # Remove one occurrence of the leftmost character
                dict1[s[left]] -= 1
                # Move the left pointer forward
                left += 1

            # Calculate current valid window length
            right = i + 1

            # Update maximum window length
            max_count = max(max_count, right - left)

        # Return the longest valid substring length
        return max_count


# Input
s = input()
k = int(input())

# Execute
obj = Solution()
print(obj.characterReplacement(s, k))

'''
Given a string containing uppercase English letters and an integer k, 
find the longest continuous substring that can be converted into a string containing the same character using at most k replacements.

Example 1:
Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.

Example 2:
Input: s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
The substring "BBBB" has the longest repeating letters, which is 4.
There may exists other ways to achieve this answer too.


## Logic / Approach

1. Initialize left to track the starting index of the sliding window and max_count to count longest substring.
2. Create a dictionary to maintain the frequency of each character in the current window.

3. Traverse the string using i as the right pointer.
4. Increase the frequency of the current character in the dictionary and character not present in the deictonary then start with 1.

5. Calculate how many replacements are required:
    - Window length = current window size.
    - Maximum frequency = frequency of the most common character.
    - Replacements required = window length - maximum frequency.
    
6. If replacements exceed k, shrink the window:
    - Decrease the frequency of the leftmost character.
    - Move left forward.

7. Calculate the current window length and update max_count if the current window is larger.
8. Return the maximum length.
'''


class Solution(object):
    def characterReplacement(self, s, k):
        left = 0
        max_count = 0
        dict1 = {}

        max_freq = 0
        window = 0

        for i in range(len(s)):

            # Store the frequency of the current character.
            if s[i] in dict1:
                dict1[s[i]] += 1
            else:
                dict1[s[i]] = 1
            # dict1[s[i]] = dict1.get(s[i], 0) + 1

            # Track the highest frequency encountered so far.
            max_freq = max(max_freq, dict1[s[i]])

            # Expand the window by including the current character.
            window += 1

            # Shrink the window if replacements required exceed k.
            while window - max_freq > k:
                dict1[s[left]] -= 1

                # Remove the leftmost character from the window.
                left += 1
                window -= 1

            # Update the maximum valid window length.
            right = i + 1
            max_count = max(max_count, right - left)

        return max_count

'''
##Important concept: Why don't we decrease max_freq?
Suppose:
- max_freq = 3
- Current window has 3 A's and 2 B's.
- You shrink the window and remove one A.
Now the actual frequencies become:
{'A': 2, 'B': 2}

But max_freq remains 3.
Why?
Because max_freq stores the highest frequency encountered so far, not necessarily the actual highest frequency in the current window.
This is intentional. It allows us to avoid recalculating the maximum frequency every time we shrink the window.
Even though it may temporarily make the window appear valid using an older frequency, it does not cause an incorrect maximum length.
'''


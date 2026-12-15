class Solution(object):
    def numberOfSubstrings(self, s):
        left = 0
        count = 0

        # Store the frequency of each character in the current window.
        # Initially, the window does not contain any characters.
        mp = {'a': 0, 'b': 0, 'c': 0}

        # 'i' works as the right pointer.
        # It expands the window by including one character at a time.
        for i in range(len(s)):

            # Include the current character in our window increase its frequency.
            mp[s[i]] += 1

            # Check whether the current window contains at least one 'a', one 'b', and one 'c'.
            while mp['a'] > 0 and mp['b'] > 0 and mp['c'] > 0:

                # COUNT LOGIC:
                # The current window is valid, so it contain abc then adding any element still its valid subarray
                # So it give len(s) - i subarray 
                # len(s) - i gives the number of possible endings.
                # Therefore, we count all these valid substrings at once.
                count += len(s) - i

                # Remove the leftmost character from the current window.
                # Its frequency decreases by one.
                mp[s[left]] -= 1

                # Move the left pointer forward to shrink the window.
                left += 1

        # Return the total number of valid substrings.
        return count


# Input
s = input("Enter a string: ")

# Create an object of the Solution class.
obj = Solution()

# Call the function and print the total valid substrings.
print(obj.numberOfSubstrings(s))

'''
The question gives you a string containing only three characters: a, b, and c.

You need to count the total number of substrings that contain:
- At least one a.
- At least one b.
- At least one c.
A substring must contain continuous characters from the original string.

Example:
s = "abcabc"
Some valid substrings are:
abc, abca, abcab, abcabc, bca, bcab, bcabc, cab, cabc, abc
Total = 10 valid substrings.

Remember: A substring can contain repeated characters. It only needs at least one occurrence of all three characters.

#Logic / Approach (Step-by-step)

1. Initialize two pointers and a count variable.
- left = 0 represents the starting position of the current window.
- count = 0 stores the total number of valid substrings.

2. Create a frequency dictionary.
- Maintain the frequency of a, b, and c in the current window.
- Initially, all frequencies are zero.

3. Expand the window using the right pointer.
- Traverse the string using the for loop.
- Add the current character to the frequency dictionary.
    #! mp[s[i]] += 1

4. Check whether the current window contains all three characters.
- If the frequency of a, b, and c is greater than zero, the current window is valid.
- Otherwise, continue expanding the window.

5. Count all valid substrings (most important step).
- Once the current window is valid, we know that every substring starting at left and ending at i or any position after i will also be valid.
- Therefore, we calculate the number of possible ending positions using:
    #! count += len(s) - i
    
- For example, if s = "abcabc" and i = 2, then 6 - 2 = 4.
- The four valid substrings are "abc", "abca", "abcab", and "abcabc".
- We count all four at once instead of checking them individually.

6. Shrink the window from the left.
- After counting, remove the leftmost character from the frequency dictionary.
- Move left one position forward.
    #! mp[s[left]] -= 1
    #! left += 1

7. Repeat while the window remains valid.
- Keep shrinking and counting as long as all three characters are present.
- Once any character's frequency becomes zero, stop shrinking.

8. Continue until the string ends.
- Move the right pointer forward, include the next character, and repeat the same process.

9. Return the final count.
'''


class Solution(object):
    def numberOfSubstrings(self, s):
        # Store the last seen index of each character.
        # -1 means that the character has not appeared yet.
        last = {'a': -1, 'b': -1, 'c': -1}

        count = 0

        # Traverse the string from left to right.
        for i in range(len(s)):

            # Update the last seen index of the current character.
            last[s[i]] = i

            # Find the earliest last-seen position among a, b, and c.
            # If all three have appeared, this value will be >= 0.
            min_index = min(last['a'], last['b'], last['c'])

            # Count all valid substrings ending at index i.
            # Every starting index from 0 to min_index is valid.
            count += min_index + 1

        return count


# Input
s = input("Enter a string: ")

obj = Solution()
print(obj.numberOfSubstrings(s))

'''
Last Seen Index approach
Logic / Approach
1. Maintain three variables to store the last seen index of a, b, and c.
2. Initially, set all three to -1 because none of the characters has appeared.
3. Traverse the string using a single loop.
4. Whenever you encounter a character, update its last seen index.
5. Check the minimum of the three last seen indices.
6. If all three characters have appeared, every substring ending at the current index and starting from index 0 through that minimum index will contain all three characters.
7. Therefore, add min(last_a, last_b, last_c) + 1 to the answer.

'''
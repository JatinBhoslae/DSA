class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        freq = {}
        result = ""
        for char in s:
            freq[char] = freq.get(char, 0) + 1
        
        
        sorted_freq =sorted(freq, key = freq.get, reverse = True)

        for char in sorted_freq:
            result += char * freq[char]
        
        return result


class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        mp = {}                 # Stores each character and its frequency
        result = ""             # Stores the final result

        for char in s:          # Traverse through every character in the string
            if char in mp:      # Check whether the character already exists in the dictionary
                mp[char] += 1   # If it exists, increase its frequency by 1      
            else:
                mp[char] = 1    # If it does not exist, add it with an initial frequency of 1

        def get_frequency(item):# # This function returns the frequency of one dictionary item
            return item[1]

        # mp.items() returns key-value pairs:
        # ('a', 3), ('b', 1), ('c', 2)

        # key=get_frequency tells sorted() to sort according to
        # the value returned by get_frequency()

        # For each item:
        # item[0] → character
        # item[1] → frequency

        # reverse=True sorts from highest frequency to lowest frequency
        
        sorted_mp = sorted(mp.items(), key=get_frequency, reverse=True)

        for char, count in sorted_mp:       # Traverse through each (character, frequency) pair
            result += char * count          # Repeat the character according to its frequency
                                            # and add it to the final result
        return result

# The problem asks you to rearrange the characters of a string so that characters with higher frequencies appear first. 
# First, count how many times each character appears using a dictionary. 
# Then, sort the character-frequency pairs in descending order of frequency and build the result by repeating each character according to its count
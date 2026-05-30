class Solution:
    def isPalindrome(self, x) :
        if x < 0:
            return False
        
        original_num = str(x)
        rev_num = "".join(reversed(original_num)) 
        
        return original_num == rev_num
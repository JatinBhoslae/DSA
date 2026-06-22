class Solution(object):
    def findKthPositive(self, arr, k):
        """
        :type arr: List[int]
        :type k: int
        :rtype: int
        """
        j = 0
        missing = []
        for i in range(1,max(arr)):
            if i != arr[j]:
                missing.append(i)
            else:
                j += 1
                
        if len(missing) == 0:
            return max(arr) + k
        elif len(missing) >= k:
            return missing[k-1]
        else:
            return max(arr) + (k - len(missing))

s = Solution()
print(s.findKthPositive(arr = [2,3,4,7,11], k = 5))

class Solution(object):
    def findKthPositive(self, arr, k):
        j = 0
        count = 0
        for i in range(1,max(arr)+k+1):
            if j<len(arr) and i == arr[j]:
                j += 1
            else:
                count += 1
                if count == k:
                    return i

        return -1

class Solution(object):
    def findKthPositive(self, arr, k):
 
        low = 0
        high = len(arr)

        while low < high:
            mid = (low + high) // 2
            if arr[mid] - (mid + 1) < k:
                low = mid + 1
            else:
                high = mid
        return low + k
    
# Time Complexity of O(logn)


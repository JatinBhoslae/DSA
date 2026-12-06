class Solution(object):
    def merge(self, nums1, m, nums2, n):

        # Initialize three pointers
        i = m - 1
        j = n - 1
        k = n + m - 1

        # Compare elements from the end of both arrays
        while i >= 0 and j >= 0:

            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1

            else:
                nums1[k] = nums2[j]
                j -= 1

            k -= 1

        # Copy remaining elements from nums2
        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1

        return nums1


'''
You are given two sorted integer arrays, nums1 and nums2.
- nums1 has a size of m + n, where its first m elements are valid and the remaining n positions are empty (0).
- nums2 contains n sorted elements.
- Merge both arrays into nums1 in sorted ascending order.
- Modify nums1 in-place without using an extra array.


##Logic / Approach - Three Pointers

1. Initialize three pointers:
- i = m - 1: Points to the last valid element of nums1.
- j = n - 1: Points to the last element of nums2.
- k = m + n - 1: Points to the last available position in nums1.

2. Compare the elements at nums1[i] and nums2[j].

3. If nums1[i] is greater, place it at nums1[k] and decrement i.

4. Otherwise, place nums2[j] at nums1[k] and decrement j.

5. After placing an element, decrement k to move to the previous available position.

6. Continue until either i or j becomes negative.

7. If any elements of nums2 are still remaining, copy them into nums1 using another loop.

8. Return the modified nums1 (although the problem only requires in-place modification).


Example 1:
Input: nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
Output: [1,2,2,3,5,6]
Explanation: The arrays we are merging are [1,2,3] and [2,5,6].
The result of the merge is [1,2,2,3,5,6] with the underlined elements coming from nums1.

Example 2:
Input: nums1 = [1], m = 1, nums2 = [], n = 0
Output: [1]
Explanation: The arrays we are merging are [1] and [].
The result of the merge is [1].

Example 3:
Input: nums1 = [0], m = 0, nums2 = [1], n = 1
Output: [1]
Explanation: The arrays we are merging are [] and [1].
The result of the merge is [1].
Note that because m = 0, there are no elements in nums1. The 0 is only there to ensure the merge result can fit in nums1.
'''

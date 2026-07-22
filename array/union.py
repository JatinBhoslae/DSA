class Solution:
    def unionArray(self,nums1, nums2):
        # return (set(nums1) | set(nums2))    # {1, 2, 5, 7, 8}
        return list(set(nums1) | set(nums2))  # [1, 2, 5, 7, 8]

s = Solution()
print(s.unionArray([1,5,8],[2,5,7,8]))

# Union operates is allow only for set so that's why it first convert into list to set like this set(nums1)
# And now we have to retuen output again in list so again we cocnvert set into list


class Solution:
    def unionArray(self,nums1, nums2):
        return list(set(nums1 + nums2))

s = Solution()
print(s.unionArray([1,5,8],[2,5,7,8]))

class Solution:
    def unionArray(self,nums1, nums2):
        return list(set(nums1).union(set(nums2)))

s = Solution()
print(s.unionArray([1,5,8],[2,5,7,8]))

class Solution:
    def unionArray(self, nums1, nums2):
        output = []

        for num in nums1:
            if num not in output:
                output.append(num)

        for num in nums2:
            if num not in output:
                output.append(num)

        output.sort()
        return output

s = Solution()
print(s.unionArray([1,5,8],[2,5,7,8]))
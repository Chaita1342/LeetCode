
class Solution:
    def findMedianSortedArrays(self, nums1: List[int],
                               nums2: List[int]) -> float:

        # Always binary search on the smaller array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)

        low, high = 0, m

        while low <= high:

            # Partition positions
            i = (low + high) // 2
            j = (m + n + 1) // 2 - i

            # Boundary values
            left1 = float('-inf') if i == 0 else nums1[i-1]
            right1 = float('inf') if i == m else nums1[i]

            left2 = float('-inf') if j == 0 else nums2[j-1]
            right2 = float('inf') if j == n else nums2[j]

            # Check whether partition is valid
            if left1 <= right2 and left2 <= right1:

                # Odd number of elements
                if (m + n) % 2:
                    return float(max(left1, left2))

                # Even number of elements
                return (max(left1, left2) +
                        min(right1, right2)) / 2

            elif left1 > right2:
                high = i - 1

            else:
                low = i + 1

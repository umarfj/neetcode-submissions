class Solution:
    def findMin(self, nums: List[int]) -> int:

        left, right = 0 , len(nums)-1

        while left < right:
            middle = (left + right) // 2
            if nums[middle] < nums[right]:
                right = middle
            else:
                left += 1
        return nums[left]

        
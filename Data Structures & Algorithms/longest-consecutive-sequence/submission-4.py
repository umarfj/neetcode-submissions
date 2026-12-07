class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        hashset = set(nums)
        for i in range(len(nums)):
            if nums[i] - 1 not in hashset:
                current = nums[i]
                length = 1

                while current + 1 in hashset:
                    length += 1
                    current +=1
                longest = max(length,longest)
        return longest
        